# 🤖 TikTok DM Bot

Bot untuk mengirim Direct Message TikTok secara otomatis menggunakan browser automation. Cocok untuk keep-alive session atau streak API.

## ⚠️ Disclaimer

- Bot ini menggunakan browser automation, **bukan official API**
- TikTok DM hanya bisa dikirim ke user yang **saling follow**
- Gunakan dengan bijak untuk menghindari ban
- Cookies akan expire setelah ~2-4 minggu

---

## 📋 Daftar Isi

1. [Fitur](#-fitur)
2. [Requirements](#-requirements)
3. [Cara Ambil Cookies](#-cara-ambil-cookies)
4. [Setup Lokal](#-setup-lokal)
5. [Deploy ke Server dengan Docker](#-deploy-ke-server-dengan-docker)
6. [Konfigurasi](#%EF%B8%8F-konfigurasi)
7. [API Endpoints](#-api-endpoints)
8. [Troubleshooting](#-troubleshooting)

---

## ✨ Fitur

- ✅ Kirim DM otomatis ke user TikTok
- ✅ HTTP trigger untuk eksekusi manual
- ✅ Support Docker untuk deployment
- ✅ Headless browser (tidak butuh GUI)
- ✅ Scheduler untuk pengiriman terjadwal

---

## 📦 Requirements

### Lokal
- Python 3.10+
- pip
- Browser Chrome/Firefox (untuk ambil cookies)

### Server
- Docker
- Docker Compose
- Minimal RAM 1GB

---

## 🍪 Cara Ambil Cookies

Cookies diperlukan untuk autentikasi ke TikTok. Ikuti langkah berikut:

### Step 1: Login ke TikTok

Buka browser (Chrome/Firefox) dan login ke [tiktok.com](https://www.tiktok.com)

### Step 2: Install Dependencies

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/bot-tiktok.git
cd bot-tiktok

# Buat virtual environment
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# atau
.venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Jalankan Cookie Extractor

```bash
python cookie_extractor.py
```

Pilih metode ekstraksi:
1. **Chrome** - Otomatis ambil dari Chrome
2. **Firefox** - Otomatis ambil dari Firefox
3. **JSON File** - Dari file export manual
4. **Manual Paste** - Copy-paste dari DevTools

Cookies akan tersimpan ke `cookies.json`.

### ⚠️ Penting

- **JANGAN commit `cookies.json` ke GitHub!** (sudah ada di .gitignore)
- Cookies akan expire setelah ~2-4 minggu
- Jalankan ulang `cookie_extractor.py` untuk refresh

---

## 🖥️ Setup Lokal

### 1. Install Playwright Browser

```bash
playwright install chromium
```

### 2. Edit Konfigurasi

Edit file `config.py`:

```python
TARGET_USERNAME = "username_target"  # Tanpa @
DM_MESSAGE = "Pesan yang ingin dikirim"
```

### 3. Test Kirim DM

```bash
python main.py
```

Atau jalankan HTTP server:

```bash
python server.py
# Buka http://localhost:8080/send
```

---

## 🐳 Deploy ke Server dengan Docker

### Step 1: Siapkan File di Komputer Lokal

Pastikan Anda sudah punya:
- `cookies.json` (dari cookie_extractor.py)
- Semua file project

### Step 2: Upload ke Server

```bash
# Via SCP
scp -r bot-tiktok user@your-server:/home/user/

# Atau via Git
ssh user@your-server
git clone https://github.com/YOUR_USERNAME/bot-tiktok.git
cd bot-tiktok

# Copy cookies.json dari lokal ke server
scp cookies.json user@your-server:/home/user/bot-tiktok/
```

### Step 3: Install Docker di Server (jika belum)

```bash
# Ubuntu/Debian
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER

# Logout dan login kembali
exit
ssh user@your-server

# Verify
docker --version
docker compose version
```

### Step 4: Build dan Jalankan

```bash
cd /home/user/bot-tiktok

# Build dan jalankan
docker compose up --build -d

# Cek status
docker compose logs -f
```

### Step 5: Test Manual

```bash
curl http://localhost:8080/send
```

### Step 6: Setup Cron untuk Jadwal Harian

```bash
# Edit crontab
crontab -e

# Tambahkan baris ini untuk jam 7 pagi WIB (00:00 UTC)
0 0 * * * curl http://localhost:8080/send >> /home/user/bot-tiktok/cron.log 2>&1
```

---

## ⚙️ Konfigurasi

### Environment Variables

| Variable | Deskripsi | Default |
|----------|-----------|---------|
| `TIKTOK_TARGET_USERNAME` | Username target (tanpa @) | - |
| `TIKTOK_DM_MESSAGE` | Pesan yang dikirim | "Halo!" |
| `PORT` | Port HTTP server | 8080 |

### Edit docker-compose.yml

```yaml
environment:
  - TIKTOK_TARGET_USERNAME=username_target
  - TIKTOK_DM_MESSAGE=Pesan Anda disini
```

---

## 🌐 API Endpoints

| Endpoint | Method | Deskripsi |
|----------|--------|-----------|
| `/` | GET | Status bot |
| `/health` | GET | Health check |
| `/ping` | GET | Cek cookies |
| `/send` | GET | **Kirim DM** |

### Contoh Response

```json
{
  "success": true,
  "message": "DM sent successfully",
  "target": "username_target"
}
```

---

## 🔧 Troubleshooting

### "Could not find message button"

- Pastikan Anda dan target **saling follow**
- TikTok tidak mengizinkan DM ke non-mutual followers

### Session Expired

- Cookies TikTok expire setelah ~2-4 minggu
- Jalankan ulang `cookie_extractor.py` untuk refresh
- Upload ulang `cookies.json` ke server

### Docker Error

```bash
# Rebuild dari awal
docker compose down
docker compose build --no-cache
docker compose up -d

# Lihat logs
docker compose logs -f
```

### Port sudah digunakan

```bash
# Cek port yang digunakan
lsof -i :8080

# Ganti port di docker-compose.yml
ports:
  - "8081:8080"
```

---

## 📁 Struktur File

```
bot-tiktok/
├── browser_automation.py  # Playwright browser automation
├── config.py              # Konfigurasi
├── cookie_extractor.py    # Ekstrak cookies dari browser
├── main.py                # Entry point CLI
├── server.py              # HTTP server
├── tiktok_dm.py           # HTTP-based module
├── Dockerfile             # Docker image
├── docker-compose.yml     # Docker compose
├── requirements.txt       # Python dependencies
├── cookies.json           # Cookies (GITIGNORE!)
└── README.md              # Dokumentasi ini
```

---

## 📝 License

MIT License - Gunakan dengan risiko sendiri.

---

## 🤝 Contributing

Pull requests welcome! Untuk perubahan besar, buka issue terlebih dahulu.
