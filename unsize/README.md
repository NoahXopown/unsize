# unsize — Telegram Large File Downloader (2GB+)

Bypass limit cloud Bot API (20MB) menggunakan MTProto (Telethon).
Memungkinkan bot mendownload file hingga 2GB+ tanpa local Bot API server.

## Struktur

```
unsize/
├── install.sh    # installer dependensi (telethon)
├── unsize.py     # downloader MTProto
└── README.md     # dokumentasi
```

## Setup

1. **Dapatkan API ID & API Hash:**
   - Buka https://my.telegram.org
   - Login dengan nomor telepon
   - Klik "API development tools"
   - Catat `api_id` dan `api_hash`

2. **Install dependensi:**
   ```bash
   cd /path/to/project
   bash unsize/install.sh
   ```

3. **Set env vars di `.env`:**
   ```
   TELEGRAM_API_ID=12345678
   TELEGRAM_API_HASH=abcdef1234567890abcdef1234567890
   TELEGRAM_PHONE=+628123456789
   TELEGRAM_SESSION=unsize.session
   ```

4. **Pertama kali jalankan** (akan minta kode verifikasi):
   ```bash
   python3 unsize/unsize.py --link https://t.me/... --out /tmp/test.bin
   ```

## Cara kerja di bot

Ketika user kirim file >20MB:
1. Bot coba download via cloud API (gagal, limit 20MB).
2. Bot panggil `unsize.py` dengan `--file-id` atau `--link`.
3. `unsize.py` connect via MTProto (akun user) dan download file hingga 2GB+.
4. File disimpan ke disk, bot baca isinya.

## GitHub Raw

Upload folder `unsize/` ke GitHub, lalu bot bisa fetch:
```
https://raw.githubusercontent.com/<user>/<repo>/main/unsize/unsize.py
https://raw.githubusercontent.com/<user>/<repo>/main/unsize/install.sh
```

Bot akan auto-download script jika belum ada di disk (fallback).
