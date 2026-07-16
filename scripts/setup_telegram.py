#!/usr/bin/env python3
"""One-time Telegram MTProto authentication setup.

Prompts for phone number, verification code, and 2FA password if enabled.
Generates session.session in the project root.

Usage:
    uv run python scripts/setup_telegram.py

The session file is loaded by the Telegram provider on subsequent runs.
If the session does not exist or is expired, the provider will fail
with a clear error message rather than attempting interactive auth.
"""

import asyncio
import sys
from pathlib import Path

from telethon import TelegramClient
from telethon.errors import SessionPasswordNeededError

# Add parent to path for importing core
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.config import settings
from core.observability import get_logger

logger = get_logger("setup_telegram")

SESSION_PATH = Path(__file__).resolve().parent.parent / "session.session"


async def main() -> None:
    print("=" * 60)
    print("  AutoPath — Telegram Authentication Setup")
    print("=" * 60)
    print()

    if not settings.has_telegram:
        print("Error: Telegram credentials not configured.")
        print()
        print("  Set APP_API_ID and APP_API_HASH in your .env file.")
        print("  Get these at https://my.telegram.org → API Development Tools")
        print()
        sys.exit(1)

    if SESSION_PATH.exists():
        print(f"Session file already exists at {SESSION_PATH}")
        response = input("Overwrite? (y/N): ").strip().lower()
        if response != "y":
            print("Aborted.")
            return

    phone = settings.telegram_phone
    if not phone:
        phone = input("Enter your Telegram phone number (+1234567890): ").strip()

    print(f"\nConnecting to Telegram as {phone}...")

    client = TelegramClient(
        str(SESSION_PATH),
        settings.app_api_id,
        settings.app_api_hash,
    )

    try:
        await client.connect()

        if await client.is_user_authorized():
            me = await client.get_me()
            print(f"\n✓ Already authenticated as {me.first_name} ({me.phone})")
            print(f"  Session saved to {SESSION_PATH}")
            return

        # Send the code request
        print("\nSending verification code...")
        await client.send_code_request(phone)
        code = input("Enter the code sent to your Telegram: ").strip()

        try:
            await client.sign_in(phone, code)
        except SessionPasswordNeededError:
            print("\nTwo-factor authentication is enabled.")
            password = input("Enter your 2FA password: ").strip()
            await client.sign_in(password=password)

        me = await client.get_me()
        print("\n✓ Authentication successful!")
        print(f"  Name: {me.first_name} {me.last_name or ''}")
        print(f"  Phone: {me.phone}")
        print(f"  Session: {SESSION_PATH}")

    except Exception as e:
        print(f"\n✗ Authentication failed: {e}")
        if SESSION_PATH.exists():
            SESSION_PATH.unlink()
        sys.exit(1)
    finally:
        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
