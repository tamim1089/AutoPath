"""Local storage for Telegram messages.

Supports dual storage: JSONL (append-only, easy for downstream) and
SQLite (queryable, avoids duplicates).
"""

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from core.observability import get_logger

logger = get_logger("telegram_storage")


class TelegramStorage:
    """Persists Telegram messages to JSONL + SQLite."""

    def __init__(self, data_dir: str = "providers/telegram/data") -> None:
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)

        self.jsonl_path = self.data_dir / "messages.jsonl"
        self.db_path = self.data_dir / "telethon.db"

        self._init_sqlite()

    def _init_sqlite(self) -> None:
        with sqlite3.connect(str(self.db_path)) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    channel_id INTEGER,
                    message_id INTEGER,
                    channel_name TEXT,
                    date TEXT,
                    text TEXT,
                    sender_id INTEGER,
                    media_type TEXT,
                    filename TEXT,
                    local_path TEXT,
                    raw_json TEXT,
                    fetched_at TEXT,
                    PRIMARY KEY (channel_id, message_id)
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_messages_date
                ON messages(date)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_messages_channel
                ON messages(channel_id)
            """)
            conn.commit()

    async def save_message(self, msg: dict[str, Any]) -> bool:
        """Save a message to both JSONL and SQLite.

        Returns True if saved, False if duplicate.
        """
        # JSONL (append)
        with open(self.jsonl_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(msg, ensure_ascii=False, default=str) + "\n")

        # SQLite (upsert to avoid duplicates)
        channel_id = msg.get("channel_id")
        message_id = msg.get("message_id")
        if channel_id is not None and message_id is not None:
            try:
                with sqlite3.connect(str(self.db_path)) as conn:
                    conn.execute("""
                        INSERT OR IGNORE INTO messages
                        (channel_id, message_id, channel_name, date, text,
                         sender_id, media_type, filename, local_path,
                         raw_json, fetched_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        channel_id,
                        message_id,
                        msg.get("channel_name", ""),
                        msg.get("date", ""),
                        msg.get("text", ""),
                        msg.get("sender_id"),
                        msg.get("media_type"),
                        msg.get("filename"),
                        msg.get("local_path"),
                        json.dumps(msg, ensure_ascii=False, default=str),
                        datetime.now(timezone.utc).isoformat(),
                    ))
                    conn.commit()
                    return True
            except sqlite3.IntegrityError:
                return False
        return True

    async def get_messages(
        self,
        channel_id: int | None = None,
        limit: int = 100,
        offset: int = 0,
    ) -> list[dict[str, Any]]:
        """Retrieve messages from SQLite with optional channel filter."""
        with sqlite3.connect(str(self.db_path)) as conn:
            conn.row_factory = sqlite3.Row
            if channel_id:
                rows = conn.execute(
                    "SELECT * FROM messages WHERE channel_id = ?"
                    " ORDER BY date DESC LIMIT ? OFFSET ?",
                    (channel_id, limit, offset),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM messages ORDER BY date DESC LIMIT ? OFFSET ?",
                    (limit, offset),
                ).fetchall()
        return [dict(r) for r in rows]

    async def count_messages(self, channel_id: int | None = None) -> int:
        """Count stored messages."""
        with sqlite3.connect(str(self.db_path)) as conn:
            if channel_id:
                row = conn.execute(
                    "SELECT COUNT(*) as cnt FROM messages WHERE channel_id = ?",
                    (channel_id,),
                ).fetchone()
            else:
                row = conn.execute("SELECT COUNT(*) as cnt FROM messages").fetchone()
            return row[0] if row else 0

    async def get_stats(self) -> dict[str, Any]:
        """Get storage statistics."""
        with sqlite3.connect(str(self.db_path)) as conn:
            channels = conn.execute(
                "SELECT COUNT(DISTINCT channel_id) FROM messages"
            ).fetchone()[0]
            total = conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]
            with_media = conn.execute(
                "SELECT COUNT(*) FROM messages WHERE media_type IS NOT NULL"
            ).fetchone()[0]
            return {
                "total_messages": total,
                "channels_monitored": channels,
                "messages_with_media": with_media,
            }
