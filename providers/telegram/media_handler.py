"""Telegram media download and routing.

Downloads files from Telegram and organizes them by MIME type
into dedicated directory buckets.
"""

import mimetypes
from pathlib import Path
from typing import Any

from telethon import TelegramClient
from telethon.tl.types import Message

from core.observability import get_logger

logger = get_logger("telegram_media")

MEDIA_DIRS = {
    "documents": {
        "application/pdf",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/vnd.ms-excel",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "text/plain",
        "application/zip",
        "application/x-rar-compressed",
        "application/x-tar",
        "application/gzip",
        "application/vnd.android.package-archive",
    },
    "images": {
        "image/jpeg",
        "image/png",
        "image/gif",
        "image/webp",
        "image/svg+xml",
        "image/bmp",
    },
    "videos": {
        "video/mp4",
        "video/x-matroska",
        "video/webm",
        "video/avi",
        "video/quicktime",
    },
    "audio": {
        "audio/mpeg",
        "audio/ogg",
        "audio/wav",
        "audio/flac",
        "audio/aac",
        "audio/opus",
        "audio/mp4",
    },
}


def _detect_media_category(mime_type: str) -> str:
    """Route a MIME type to a download directory bucket."""
    for category, types in MEDIA_DIRS.items():
        if mime_type in types:
            return category
    return "other"


class MediaHandler:
    """Downloads and organizes Telegram media attachments."""

    def __init__(self, download_dir: str = "providers/telegram/downloads") -> None:
        self.download_dir = Path(download_dir)

    async def download(
        self,
        client: TelegramClient,
        message: Message,
    ) -> dict[str, Any] | None:
        """Download media from a message and return metadata.

        Returns None if the message has no downloadable media.
        """
        if not message.media:
            return None

        mime_type = self._get_mime_type(message)
        extension = self._get_extension(message, mime_type)
        category = _detect_media_category(mime_type or "application/octet-stream")
        filename = self._generate_filename(message, extension)

        dest_dir = self.download_dir / category
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest_path = dest_dir / filename

        try:
            downloaded = await message.download_media(file=str(dest_path))
            if downloaded:
                logger.info("media_downloaded", filename=filename, category=category)
                return {
                    "type": category,
                    "mime_type": mime_type,
                    "filename": filename,
                    "local_path": str(dest_path),
                    "file_size": message.file.size if message.file else None,
                }
        except Exception as e:
            logger.error("media_download_failed", filename=filename, error=str(e))

        return None

    def _get_mime_type(self, message: Message) -> str | None:
        if message.file and message.file.mime_type:
            return message.file.mime_type  # type: ignore[no-any-return]
        if message.document and message.document.mime_type:
            return message.document.mime_type  # type: ignore[no-any-return]
        if message.photo:
            return "image/jpeg"
        if message.video:
            return "video/mp4"
        if message.audio:
            return "audio/mpeg"
        if message.voice:
            return "audio/ogg"
        return None

    def _get_extension(self, message: Message, mime_type: str | None) -> str:
        if message.file and message.file.name:
            _, ext = (
                str(message.file.name).rsplit(".", 1)
                if "." in str(message.file.name)
                else ("", "")
            )
            if ext:
                return f".{ext}"
        ext = mimetypes.guess_extension(mime_type or "") or ".bin"
        return ext

    def _generate_filename(self, message: Message, extension: str) -> str:
        if message.file and message.file.name:
            return str(message.file.name)
        return f"msg_{message.id}_{message.date.strftime('%Y%m%d_%H%M%S')}{extension}"
