"""Utility functions for the Telegram provider."""

import re
from typing import Any

from telethon import TelegramClient
from telethon.tl.types import Message, MessageEntityTextUrl, MessageEntityUrl

from core.observability import get_logger

logger = get_logger("telegram_utils")

URL_PATTERN = re.compile(r"https?://[^\s<>\"']+|www\.[^\s<>\"']+")


def extract_urls_from_entities(message: Message) -> list[str]:
    """Extract URLs from Telegram message entities.

    Uses Telethon's entity system first, falls back to regex.
    """
    urls: list[str] = []
    if not message.entities:
        return urls

    for entity in message.entities:
        if isinstance(entity, (MessageEntityUrl, MessageEntityTextUrl)):
            url = (
                entity.url if hasattr(entity, "url")
                else message.text[entity.offset:entity.offset + entity.length]
            )
            if url and url.startswith("http"):
                urls.append(url)

    return urls


def extract_urls_regex(text: str) -> list[str]:
    """Fallback URL extraction via regex."""
    return URL_PATTERN.findall(text)


async def discover_dialogs(client: TelegramClient) -> list[dict[str, Any]]:
    """List all dialogs/channels accessible to the authenticated account.

    Returns a list of dicts with name, id, is_channel, username, participants.
    """
    dialogs: list[dict[str, Any]] = []
    async for dialog in client.iter_dialogs():
        dialogs.append({
            "name": dialog.name,
            "id": dialog.id,
            "is_channel": dialog.is_channel,
            "is_group": dialog.is_group,
            "is_user": dialog.is_user,
            "username": dialog.entity.username if hasattr(dialog.entity, "username") else None,
            "participants": getattr(dialog.entity, "participants_count", None),
        })
    return dialogs


async def fetch_recent_messages(
    client: TelegramClient,
    channel: str,
    limit: int = 20,
) -> list[dict[str, Any]]:
    """Fetch recent message history from a channel.

    Returns list of normalized message dicts (text, metadata, links, media).
    """
    messages = await client.get_messages(channel, limit=limit)
    result: list[dict[str, Any]] = []
    for msg in messages:
        urls = extract_urls_from_entities(msg)
        if not urls:
            urls = extract_urls_regex(msg.text or "")

        entry: dict[str, Any] = {
            "id": msg.id,
            "date": msg.date.isoformat() if msg.date else None,
            "text": msg.text or msg.message or "",
            "sender_id": msg.sender_id,
            "urls": urls,
            "has_media": bool(msg.media),
            "is_forwarded": bool(msg.forward),
            "is_edited": bool(msg.edit_date),
        }

        if msg.media and hasattr(msg.media, "photo") and msg.media.photo:
            entry["media_type"] = "photo"
        elif msg.file:
            entry["media_type"] = "file"
            entry["filename"] = msg.file.name
            entry["file_size"] = msg.file.size
            entry["mime_type"] = msg.file.mime_type

        result.append(entry)

    return result
