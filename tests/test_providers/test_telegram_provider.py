"""Tests for the Telegram provider.

These tests mock Telethon to avoid requiring a live connection.
They validate message normalization, storage, and URL extraction.
"""

from datetime import datetime, timezone
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from core.schemas import KnowledgeObject
from providers.telegram.provider import TelegramProvider
from providers.telegram.utils import extract_urls_from_entities, extract_urls_regex


class TestURLUtils:
    def test_extract_urls_regex_basic(self):
        text = "Check out https://example.com and http://test.org/page"
        urls = extract_urls_regex(text)
        assert len(urls) == 2
        assert "https://example.com" in urls
        assert "http://test.org/page" in urls

    def test_extract_urls_regex_none(self):
        assert extract_urls_regex("no urls here") == []

    def test_extract_urls_regex_with_angle_brackets(self):
        text = "See <https://example.com> for details"
        urls = extract_urls_regex(text)
        assert len(urls) == 1
        assert "https://example.com" in urls


class TestTelegramProviderNormalize:
    """Test the normalize() method with mocked Telethon messages."""

    @pytest.fixture
    def provider(self):
        p = TelegramProvider()
        p._client = MagicMock()
        return p

    def _make_mock_message(self, **kwargs):
        """Create a mock Telethon message with configurable attributes."""
        msg = MagicMock()
        msg.id = kwargs.get("id", 1)
        msg.text = kwargs.get("text", "Hello world")
        msg.message = msg.text
        msg.date = kwargs.get("date", datetime.now(timezone.utc))
        msg.sender_id = kwargs.get("sender_id", 12345)
        msg.media = kwargs.get("media", None)
        msg.forward = kwargs.get("forward", None)
        msg.edit_date = kwargs.get("edit_date", None)
        msg.reply_to = kwargs.get("reply_to", None)
        msg.entities = kwargs.get("entities", [])
        msg.peer_id = MagicMock()
        msg.peer_id.channel_id = kwargs.get("channel_id_num", 98765)
        msg.file = kwargs.get("file", None)
        return msg

    @pytest.mark.asyncio
    async def test_normalize_text_message(self, provider):
        msg = self._make_mock_message(
            text="Learning about transformers in #deeplearning",
        )
        raw = {
            "message": msg,
            "channel_name": "AI Research",
            "channel_id": 123,
            "channel_username": "airesearch",
            "media_info": None,
        }

        ko = await provider.normalize(raw)
        assert isinstance(ko, KnowledgeObject)
        assert ko.provider == "telegram"
        assert "transformers" in ko.content_markdown
        assert "deeplearning" in ko.concepts

    @pytest.mark.asyncio
    async def test_normalize_with_hashtags(self, provider):
        msg = self._make_mock_message(
            text="New paper! #llm #security #ai",
        )
        raw = {
            "message": msg,
            "channel_name": "AI Papers",
            "channel_id": 456,
            "channel_username": None,
            "media_info": None,
        }

        ko = await provider.normalize(raw)
        assert "llm" in ko.concepts
        assert "security" in ko.concepts
        assert "ai" in ko.concepts
        assert len(ko.concepts) == 3

    @pytest.mark.asyncio
    async def test_normalize_empty_text_with_media(self, provider):
        msg = self._make_mock_message(
            text="",
            media=MagicMock(),
        )
        raw = {
            "message": msg,
            "channel_name": "Test Channel",
            "channel_id": 789,
            "channel_username": "testchan",
            "media_info": {
                "type": "images",
                "filename": "photo.jpg",
                "local_path": "/tmp/photo.jpg",
            },
        }

        ko = await provider.normalize(raw)
        assert ko.provider == "telegram"
        assert len(ko.images) == 1

    @pytest.mark.asyncio
    async def test_normalize_generates_source_url(self, provider):
        msg = self._make_mock_message(id=42)
        raw = {
            "message": msg,
            "channel_name": "Channel",
            "channel_id": 111,
            "channel_username": "mychan",
            "media_info": None,
        }

        ko = await provider.normalize(raw)
        assert "https://t.me/mychan/42" in ko.source_url

    @pytest.mark.asyncio
    async def test_normalize_populates_raw_metadata(self, provider):
        msg = self._make_mock_message(
            id=99,
            sender_id=777,
            text="Test",
        )
        raw = {
            "message": msg,
            "channel_name": "Meta",
            "channel_id": 222,
            "channel_username": None,
            "media_info": None,
        }

        ko = await provider.normalize(raw)
        assert ko.raw_metadata["message_id"] == 99
        assert ko.raw_metadata["sender_id"] == 777
        assert ko.raw_metadata["channel"] == "Meta"


class TestTelegramStorage:
    @pytest.mark.asyncio
    async def test_storage_initialization(self, tmp_path):
        from providers.telegram.storage import TelegramStorage

        data_dir = str(tmp_path / "telegram_data")
        storage = TelegramStorage(data_dir=data_dir)

        stats = await storage.get_stats()
        assert stats["total_messages"] == 0
        assert stats["channels_monitored"] == 0

    @pytest.mark.asyncio
    async def test_save_and_count_messages(self, tmp_path):
        from providers.telegram.storage import TelegramStorage

        data_dir = str(tmp_path / "telegram_data")
        storage = TelegramStorage(data_dir=data_dir)

        msg = {
            "channel_id": 123,
            "message_id": 1,
            "channel_name": "Test",
            "text": "Hello",
        }

        result = await storage.save_message(msg)
        assert result is True

        count = await storage.count_messages()
        assert count == 1

        count_channel = await storage.count_messages(channel_id=123)
        assert count_channel == 1

        count_other = await storage.count_messages(channel_id=999)
        assert count_other == 0

    @pytest.mark.asyncio
    async def test_retrieve_messages(self, tmp_path):
        from providers.telegram.storage import TelegramStorage

        data_dir = str(tmp_path / "telegram_data")
        storage = TelegramStorage(data_dir=data_dir)

        for i in range(5):
            await storage.save_message({
                "channel_id": 100,
                "message_id": i,
                "channel_name": "Test",
                "text": f"Message {i}",
            })

        messages = await storage.get_messages(limit=3)
        assert len(messages) == 3

        channel_msgs = await storage.get_messages(channel_id=100, limit=10)
        assert len(channel_msgs) == 5

    @pytest.mark.asyncio
    async def test_get_stats(self, tmp_path):
        from providers.telegram.storage import TelegramStorage

        data_dir = str(tmp_path / "telegram_data")
        storage = TelegramStorage(data_dir=data_dir)

        await storage.save_message({
            "channel_id": 1,
            "message_id": 1,
            "channel_name": "A",
            "text": "Msg 1",
            "media_type": "document",
        })
        await storage.save_message({
            "channel_id": 1,
            "message_id": 2,
            "channel_name": "A",
            "text": "Msg 2",
        })
        await storage.save_message({
            "channel_id": 2,
            "message_id": 1,
            "channel_name": "B",
            "text": "Msg 3",
        })

        stats = await storage.get_stats()
        assert stats["total_messages"] == 3
        assert stats["channels_monitored"] == 2
        assert stats["messages_with_media"] == 1
