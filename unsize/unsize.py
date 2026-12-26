#!/usr/bin/env python3
"""
unsize.py — Download file Telegram hingga 2GB+ menggunakan MTProto (Telethon).

Bypass limit cloud Bot API (20MB) dengan akun user (MTProto).
File besar bisa didownload langsung tanpa local Bot API server.

Usage:
  python3 unsize.py --file-id <FILE_ID> --out <output_path>
  python3 unsize.py --link <t.me link> --out <output_path>

Env vars:
  TELEGRAM_API_ID     (dari https://my.telegram.org)
  TELEGRAM_API_HASH   (dari https://my.telegram.org)
  TELEGRAM_PHONE      (nomor telepon akun Telegram, format +62xxx)
  TELEGRAM_SESSION    (path session file, default: unsize.session)
"""

import argparse
import asyncio
import os
import sys
from pathlib import Path

try:
    from telethon import TelegramClient
    from telethon.tl.types import DocumentAttributeFilename
except ImportError:
    print("ERROR: telethon belum terinstall. Jalankan: bash install.sh", file=sys.stderr)
    sys.exit(1)


API_ID = int(os.environ.get("TELEGRAM_API_ID", "0"))
API_HASH = os.environ.get("TELEGRAM_API_HASH", "")
PHONE = os.environ.get("TELEGRAM_PHONE", "")
SESSION = os.environ.get("TELEGRAM_SESSION", "unsize.session")


async def download_by_file_id(file_id: str, out_path: str) -> str:
    """Download file dari Telegram berdasarkan file_id (MTProto)."""
    if not API_ID or not API_HASH:
        raise SystemExit("ERROR: TELEGRAM_API_ID dan TELEGRAM_API_HASH harus di-set di env.")

    client = TelegramClient(SESSION, API_ID, API_HASH)
    await client.start(phone=PHONE)

    # Resolve file_id → message/media
    # file_id di MTProto berbeda format dengan Bot API; gunakan input file handle.
    from telethon.tl.functions.messages import GetMessagesRequest
    from telethon.tl.types import InputMessageID

    # Cara paling reliable: forward file ke Saved Messages lalu download.
    # Untuk kesederhanaan, gunakan client.download_media dengan file reference.
    print(f"[unsize] Menghubungkan ke Telegram MTProto...", file=sys.stderr)

    # Download langsung dari file_id (base64 url-safe) via client
    try:
        result = await client.download_media(file_id, file=out_path)
    except Exception as e:
        # Fallback: coba parse sebagai bot file_id → kirim ke Saved Messages
        print(f"[unsize] download_media gagal: {e}", file=sys.stderr)
        raise

    await client.disconnect()
    return result or out_path


async def download_by_link(link: str, out_path: str) -> str:
    """Download file dari link t.me/... atau https://t.me/..."""
    if not API_ID or not API_HASH:
        raise SystemExit("ERROR: TELEGRAM_API_ID dan TELEGRAM_API_HASH harus di-set di env.")

    client = TelegramClient(SESSION, API_ID, API_HASH)
    await client.start(phone=PHONE)

    print(f"[unsize] Mengambil pesan dari {link}...", file=sys.stderr)
    msg = await client.get_messages(link)
    if not msg or not msg.media:
        raise SystemExit("ERROR: Pesan tidak ditemukan atau tidak ada media.")

    path = await client.download_media(msg, file=out_path)
    await client.disconnect()
    return path


def main():
    parser = argparse.ArgumentParser(description="Download file Telegram >20MB via MTProto")
    parser.add_argument("--file-id", help="Telegram file_id (bot API format)")
    parser.add_argument("--link", help="Link t.me/... ke pesan yang berisi file")
    parser.add_argument("--out", required=True, help="Path output file")
    args = parser.parse_args()

    if not args.file_id and not args.link:
        parser.error("Harus isi --file-id atau --link")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    if args.link:
        result = asyncio.run(download_by_link(args.link, str(out)))
    else:
        result = asyncio.run(download_by_file_id(args.file_id, str(out)))

    print(result)
    print(f"[unsize] Selesai: {result}", file=sys.stderr)


if __name__ == "__main__":
    main()
