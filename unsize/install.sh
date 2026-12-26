#!/usr/bin/env bash
# unsize/install.sh — Instal dependensi untuk download file Telegram >20MB
# Jalankan sekali: bash install.sh

set -e

echo "=== unsize installer ==="

# Tentukan python yang benar (termux)
if [ -x /data/data/com.termux/files/usr/bin/python3 ]; then
  PYTHON=/data/data/com.termux/files/usr/bin/python3
elif command -v python3 >/dev/null 2>&1; then
  PYTHON=$(command -v python3)
else
  echo "ERROR: python3 tidak ditemukan. Install: pkg install python"
  exit 1
fi

echo "python: $PYTHON ($($PYTHON --version))"

# Install telethon ke python yang benar
$PYTHON -m pip install --upgrade telethon 2>&1 | tail -5

# Verifikasi
$PYTHON -c "import telethon; print('telethon OK:', telethon.__version__)"

echo ""
echo "=== Instalasi selesai ==="
echo "Set env vars di .env:"
echo "  TELEGRAM_API_ID=<api_id dari my.telegram.org>"
echo "  TELEGRAM_API_HASH=<api_hash dari my.telegram.org>"
echo "  TELEGRAM_PHONE=<nomor telepon akun Telegram>"
echo ""
echo "Jalankan: $PYTHON unsize/unsize.py --help"
