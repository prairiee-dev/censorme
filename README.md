# CensorMe!

Bot Telegram yang otomatis mengirim ulang foto, GIF/animation, dan video menggunakan **native Telegram Spoiler**. Media akan tampil tertutup oleh efek spoiler Telegram dan penerima perlu mengetuknya untuk melihat.

> CensorMe bukan pendeteksi konten, bukan AI moderation, dan tidak memburamkan atau mengedit file media. Bot hanya memakai parameter `has_spoiler=True` dari Telegram Bot API.

## Yang didukung
- Foto (`sendPhoto` dengan `has_spoiler=True`)
- GIF/animation (`sendAnimation` dengan `has_spoiler=True`)
- Video (`sendVideo` dengan `has_spoiler=True`)
- MP4/GIF yang dikirim sebagai dokumen: dicoba dikirim ulang sebagai video/animation agar dapat memakai spoiler native.
- Caption dan caption entities diteruskan saat mengirim ulang.

**Batasan Telegram:** tidak semua jenis dokumen mendukung native spoiler. File gambar/video yang dikirim sebagai dokumen umum mungkin tidak bisa diberi spoiler. Untuk hasil terbaik, kirim media sebagai foto, GIF/animation, atau video biasa, bukan sebagai file/document.

## Cara kerja
1. Pengguna mengirim media ke chat tempat bot berada.
2. Bot mengirim ulang media yang sama dengan `has_spoiler=True`.
3. Pesan asli tetap ada secara default.
4. Opsional: atur `DELETE_ORIGINAL=true` agar bot mencoba menghapus pesan asli setelah salinan spoiler berhasil dikirim. Untuk grup, bot memerlukan izin admin yang sesuai. Gunakan dengan hati-hati.

Bot tidak dapat mengubah pesan asli secara retroaktif menjadi spoiler. Telegram Bot API tidak menyediakan cara bagi bot untuk mengedit pesan pengguna lain. Karena itu, bot membuat pesan baru berisi media yang sama dengan spoiler aktif.

## Instalasi lokal
Butuh Python 3.10+.

1. Buat bot lewat [@BotFather](https://t.me/BotFather) dan salin token.
2. Salin `.env.example` menjadi `.env`.
3. Masukkan token bot ke `.env`.
4. Jalankan:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python bot.py
```

Buka bot di Telegram, tekan Start, lalu kirim foto/GIF/video.

## Docker
```bash
cp .env.example .env
# Isi TELEGRAM_BOT_TOKEN di .env
docker build -t censorme .
docker run --env-file .env censorme
```

## Penggunaan di grup
- Tambahkan bot ke grup.
- Berikan izin mengirim media.
- Jika ingin bot membaca semua media grup, periksa Group Privacy Mode melalui BotFather dan konfigurasi hak akses yang diperlukan.
- Jika `DELETE_ORIGINAL=true`, jadikan bot admin dengan izin menghapus pesan. Jika tidak, pesan asli akan tetap ada.
- Bot hanya dapat memproses pesan yang diterima Telegram sesuai privacy mode dan hak aksesnya.

## Struktur
```text
CensorMe/
├── bot.py
├── requirements.txt
├── .env.example
├── Dockerfile
├── .gitignore
├── README.md
└── LICENSE
```

## Keamanan
Jangan pernah commit `.env` atau membagikan token bot ke GitHub. Jika token terlanjur terpublikasi, reset melalui BotFather.

## Lisensi
MIT.
