#!/usr/bin/env bash
# unsize/run.sh — Wrapper untuk menjalankan unsize.py dengan env dari .env
# Usage: bash unsize/run.sh --file-id <id> --out <path>
#        bash unsize/run.sh --link <url> --out <path>

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

# Load .env
if [ -f "$ROOT_DIR/.env" ]; then
  set -a
  source "$ROOT_DIR/.env"
  set +a
fi

# Pastikan telethon terinstall
python3 -c "import telethon" 2>/dev/null || {
  echo "[unsize] telethon belum terinstall, jalankan: bash $SCRIPT_DIR/install.sh"
  exit 1
}

exec python3 "$SCRIPT_DIR/unsize.py" "$@"
