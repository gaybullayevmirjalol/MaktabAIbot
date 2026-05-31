"""
╔══════════════════════════════════════════════════════════════╗
║           MaktabAI Bot — Asosiy Sozlamalar Fayli             ║
║        config.py  |  Barcha muhit o'zgaruvchilari            ║
╚══════════════════════════════════════════════════════════════╝
"""
import os
import warnings
from dotenv import load_dotenv

# .env fayldan sozlamalarni yuklash
load_dotenv()

# ─────────────────────────────────────────────────────────────
# BOT SOZLAMALARI
# ─────────────────────────────────────────────────────────────
BOT_TOKEN: str    = os.getenv("BOT_TOKEN", "")
BOT_USERNAME: str = os.getenv("BOT_USERNAME", "maktabsibot")

# ─────────────────────────────────────────────────────────────
# GOOGLE GEMINI API
# ─────────────────────────────────────────────────────────────
GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL: str   = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

# ─────────────────────────────────────────────────────────────
# WEBHOOK SOZLAMALARI (cPanel Hosting)
# ─────────────────────────────────────────────────────────────
WEBHOOK_HOST: str = os.getenv("WEBHOOK_HOST", "https://yourdomain.com")
WEBHOOK_PATH: str = os.getenv("WEBHOOK_PATH", "/webhook")
WEBHOOK_URL: str  = f"{WEBHOOK_HOST.rstrip('/')}{WEBHOOK_PATH}"

# ─────────────────────────────────────────────────────────────
# ADMIN FOYDALANUVCHILAR  (vergul bilan ajratilgan Telegram ID lar)
# Misol: ADMIN_IDS=123456789,987654321
# ─────────────────────────────────────────────────────────────
_raw_admins: str  = os.getenv("ADMIN_IDS", "")
ADMIN_IDS: list[int] = [
    int(x.strip()) for x in _raw_admins.split(",")
    if x.strip().isdigit()
]

# ─────────────────────────────────────────────────────────────
# MA'LUMOTLAR BAZASI
# ─────────────────────────────────────────────────────────────
DATABASE_PATH: str = os.getenv("DATABASE_PATH", "maktabai.db")

# ─────────────────────────────────────────────────────────────
# QUIZ SOZLAMALARI
# ─────────────────────────────────────────────────────────────
QUIZ_OPEN_PERIOD: int = int(os.getenv("QUIZ_OPEN_PERIOD", "60"))   # Har savol uchun vaqt (soniya)
MAX_QUESTIONS:    int = int(os.getenv("MAX_QUESTIONS", "20"))       # Maksimal savol soni
MIN_QUESTIONS:    int = int(os.getenv("MIN_QUESTIONS", "3"))        # Minimal savol soni

# ─────────────────────────────────────────────────────────────
# AI SOVUTISH VAQTI (bir guruh uchun, soniyalarda)
# ─────────────────────────────────────────────────────────────
AI_COOLDOWN: int = int(os.getenv("AI_COOLDOWN", "3"))

# ─────────────────────────────────────────────────────────────
# MUHIT VALIDATSIYASI
# ─────────────────────────────────────────────────────────────
if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN .env faylda belgilanmagan!")

if not GEMINI_API_KEY:
    raise ValueError("❌ GEMINI_API_KEY .env faylda belgilanmagan!")

if WEBHOOK_HOST == "https://yourdomain.com":
    warnings.warn(
        "⚠️  WEBHOOK_HOST hali sozlanmagan. "
        ".env faylda to'g'ri domenni kiriting!",
        stacklevel=1
    )
