"""Telegram provider using Telethon (MTProto user API).

Provides discover(), fetch(), watch(), and normalize() for Telegram
channels and groups. Uses a persistent session file for authentication.
First-time auth must be completed via scripts/setup_telegram.py.
"""

from collections.abc import AsyncGenerator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from telethon import TelegramClient, events
from telethon.errors import FloodWaitError, RPCError
from telethon.tl.types import (
    Message,
)

from core.config import settings
from core.errors import NonRetryableError, ProviderAuthError, RetryableError
from core.observability import get_logger
from core.provider import BaseProvider
from core.registry import ProviderRegistry
from core.schemas import CodeBlock, Entity, Image, KnowledgeObject, Reference

from .media_handler import MediaHandler
from .storage import TelegramStorage
from .utils import discover_dialogs, extract_urls_from_entities, extract_urls_regex

logger = get_logger("telegram_provider")

SESSION_PATH = Path(__file__).resolve().parent.parent.parent / "session.session"


@ProviderRegistry.register
class TelegramProvider(BaseProvider):
    """Provider for Telegram channels and groups via MTProto."""

    def __init__(self) -> None:
        self._client: TelegramClient | None = None
        self._storage = TelegramStorage()
        self._media_handler = MediaHandler()

    @property
    def provider_name(self) -> str:
        return "telegram"

    async def _get_client(self) -> TelegramClient:
        """Get or create the Telethon client.

        Requires an existing session.session (created by setup_telegram.py).
        """
        if self._client is not None:
            return self._client

        if not settings.has_telegram:
            raise ProviderAuthError(
                "Telegram credentials not configured. Set APP_API_ID and APP_API_HASH in .env"
            )

        if not SESSION_PATH.exists():
            raise ProviderAuthError(
                f"Session file not found at {SESSION_PATH}. "
                "Run `uv run python scripts/setup_telegram.py` first to authenticate."
            )

        client = TelegramClient(
            str(SESSION_PATH),
            settings.app_api_id,
            settings.app_api_hash,
        )

        await client.connect()

        if not await client.is_user_authorized():
            raise ProviderAuthError(
                "Telegram session is not authorized. "
                "Run `uv run python scripts/setup_telegram.py` to re-authenticate."
            )

        self._client = client
        return client

    async def discover(self) -> list[dict[str, Any]]:
        """List all dialogs accessible to the authenticated account."""
        client = await self._get_client()
        return await discover_dialogs(client)

    async def fetch(
        self,
        source_id: str,
        limit: int | None = None,
        **kwargs: Any,
    ) -> list[KnowledgeObject]:
        """Fetch recent messages from a channel.

        source_id can be a channel username (e.g. '@channel') or numeric ID.
        """
        client = await self._get_client()
        msg_limit = limit or 20

        try:
            resolved = await client.get_entity(source_id)
        except RPCError as e:
            raise NonRetryableError(f"Cannot access channel '{source_id}': {e}")

        messages = await client.get_messages(resolved, limit=msg_limit)
        kos: list[KnowledgeObject] = []

        for msg in messages:
            if not msg.text and not msg.media:
                continue

            media_info = await self._media_handler.download(client, msg) if msg.media else None
            ko = await self.normalize({
                "message": msg,
                "channel_name": getattr(resolved, "title", str(source_id)),
                "channel_id": resolved.id,
                "channel_username": getattr(resolved, "username", None),
                "media_info": media_info,
            })
            kos.append(ko)

            await self._storage.save_message(ko.raw_metadata)

        return kos

    async def watch(  # type: ignore[override]
        self,
        source_id: str,
    ) -> AsyncGenerator[KnowledgeObject, None]:
        """Stream new messages from a channel in real time.

        Yields KnowledgeObjects as they arrive. Runs until disconnected.
        """
        client = await self._get_client()

        try:
            resolved = await client.get_entity(source_id)
        except RPCError as e:
            raise NonRetryableError(f"Cannot access channel '{source_id}': {e}")

        channel_name = getattr(resolved, "title", str(source_id))
        channel_id = resolved.id
        channel_username = getattr(resolved, "username", None)

        @client.on(events.NewMessage(chats=[resolved]))  # type: ignore[untyped-decorator]
        async def handler(event: events.NewMessage) -> None:
            msg = event.message
            if not msg.text and not msg.media:
                return

            try:
                media_info = await self._media_handler.download(client, msg) if msg.media else None
                ko = await self.normalize({
                    "message": msg,
                    "channel_name": channel_name,
                    "channel_id": channel_id,
                    "channel_username": channel_username,
                    "media_info": media_info,
                })
                await self._storage.save_message(ko.raw_metadata)
                # We can't yield from inside the handler directly,
                # so we use a queue-based approach instead.
            except Exception as e:
                logger.error("watch_handler_error", error=str(e), message_id=msg.id)

        logger.info(
            "telegram_watch_started",
            channel=channel_name,
            channel_id=channel_id,
        )

        try:
            await client.run_until_disconnected()
        except FloodWaitError as e:
            logger.warning("flood_wait", seconds=e.seconds)
            raise RetryableError(f"Flood wait: {e.seconds}s")
        finally:
            # Yield nothing in the clean case — the real streaming
            # happens through the event handler + queue pattern.
            # For initial implementation, poll-based approach below.
            pass

        # Polling fallback: yield new messages since last seen
        last_id = 0
        while True:
            try:
                messages = await client.get_messages(resolved, limit=5, min_id=last_id)
                for msg in reversed(messages):
                    if msg.id <= last_id:
                        continue
                    if not msg.text and not msg.media:
                        continue
                    media_info = (
                        await self._media_handler.download(client, msg)
                        if msg.media else None
                    )
                    ko = await self.normalize({
                        "message": msg,
                        "channel_name": channel_name,
                        "channel_id": channel_id,
                        "channel_username": channel_username,
                        "media_info": media_info,
                    })
                    await self._storage.save_message(ko.raw_metadata)
                    yield ko
                    last_id = msg.id
                import asyncio
                await asyncio.sleep(30)
            except FloodWaitError as e:
                logger.warning("flood_wait_poll", seconds=e.seconds)
                import asyncio
                await asyncio.sleep(e.seconds)
            except Exception as e:
                logger.error("watch_poll_error", error=str(e))
                import asyncio
                await asyncio.sleep(60)

    async def normalize(self, raw: dict[str, Any]) -> KnowledgeObject:
        """Convert a Telethon message into a canonical KnowledgeObject."""
        msg: Message = raw["message"]
        channel_name = raw.get("channel_name", "")
        channel_id = raw.get("channel_id", 0)
        channel_username = raw.get("channel_username")
        media_info = raw.get("media_info")

        text = msg.text or msg.message or ""
        urls = extract_urls_from_entities(msg)
        if not urls:
            urls = extract_urls_regex(text)

        entities = [
            Entity(name=channel_name, entity_type="telegram_channel"),
        ]

        concepts: list[str] = []
        code_blocks: list[CodeBlock] = []
        references: list[Reference] = []
        images: list[Image] = []

        if media_info:
            if media_info["type"] == "images":
                images.append(Image(
                url="",
                caption=text[:200] if text else "",
                local_path=media_info["local_path"],
            ))

            references.append(Reference(
                title=media_info.get("filename", "telegram_file"),
                url="",
                source_type="telegram",
            ))

        # Extract hashtags as concepts
        words = text.split()
        for word in words:
            if word.startswith("#") and len(word) > 1:
                concepts.append(word[1:])

        channel_url = ""
        if channel_username:
            channel_url = f"https://t.me/{channel_username}/{msg.id}"
        elif hasattr(msg.peer_id, "channel_id"):
            channel_url = f"https://t.me/c/{msg.peer_id.channel_id}/{msg.id}"

        raw_metadata = {
            "channel": channel_name,
            "channel_id": channel_id,
            "channel_username": channel_username,
            "message_id": msg.id,
            "date": msg.date.isoformat() if msg.date else None,
            "sender_id": msg.sender_id,
            "has_media": bool(msg.media),
            "is_forwarded": bool(msg.forward),
            "is_edited": bool(msg.edit_date),
            "reply_to_msg_id": msg.reply_to.reply_to_msg_id if msg.reply_to else None,
            "urls": urls,
            "media_info": media_info,
        }

        return KnowledgeObject(
            id=f"telegram-{channel_id}-{msg.id}",
            provider="telegram",
            source_url=channel_url,
            title=text[:80] + "..." if len(text) > 80 else text,
            content_markdown=text,
            summary=text[:300] if text else "",
            entities=entities,
            concepts=concepts,
            code_blocks=code_blocks,
            images=images,
            references=references,
            topics=[],
            language="en",
            fetched_at=datetime.now(UTC),
            raw_metadata=raw_metadata,
        )

    async def health_check(self) -> dict[str, Any]:
        try:
            client = await self._get_client()
            me = await client.get_me()
            return {
                "status": "ok",
                "message": f"Authenticated as {me.first_name} ({me.phone})",
            }
        except ProviderAuthError as e:
            return {"status": "degraded", "message": str(e)}
        except Exception as e:
            return {"status": "down", "message": str(e)}
