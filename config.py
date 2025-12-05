"""
TikTok DM Bot - Configuration

Edit file ini untuk mengatur target dan pesan.
Atau gunakan environment variables.
"""
import os


# =============================================================================
# TARGET CONFIGURATION
# =============================================================================

# Username TikTok target untuk kirim DM (tanpa @)
# Kosongkan jika hanya ingin ping session (keep-alive)
TARGET_USERNAME = os.getenv("TIKTOK_TARGET_USERNAME", "sulisstiawatiii_")

# Pesan yang akan dikirim
DM_MESSAGE = os.getenv("TIKTOK_DM_MESSAGE", "Halo! 👋 Ini pesan otomatis harian untuk menjaga streak kita tetap aktif. happy nice day! 🌟")


# =============================================================================
# COOKIES CONFIGURATION
# =============================================================================

# Path file cookies (untuk local testing)
COOKIES_FILE = "cookies.json"

# Cookies dari environment variable (untuk Cloud/Docker)
# Format: JSON string dari cookies array
TIKTOK_COOKIES = os.getenv("TIKTOK_COOKIES", "")


# =============================================================================
# TIKTOK URLs (jangan diubah kecuali TikTok update)
# =============================================================================

TIKTOK_BASE_URL = "https://www.tiktok.com"
TIKTOK_API_URL = "https://www.tiktok.com/api"
