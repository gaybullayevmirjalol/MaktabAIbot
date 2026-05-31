"""
╔══════════════════════════════════════════════════════════════════════════╗
║              MaktabAI Bot — cPanel Passenger WSGI Kirish Nuqtasi        ║
║  passenger_wsgi.py  |  cPanel  |  Phusion Passenger  |  WSGI Bridge     ║
╠══════════════════════════════════════════════════════════════════════════╣
║  cPanel da sozlash tartibi:                                              ║
║    1. Python App → "Create Application" bo'limiga kiring                ║
║    2. Application startup file: passenger_wsgi.py                       ║
║    3. Application Entry point: application                              ║
║    4. Python versiyasi: 3.10+ tanlang                                   ║
║    5. Virtual environment yaratiladi                                    ║
╚══════════════════════════════════════════════════════════════════════════╝

MUHIM IZOH:
  cPanel Passenger — WSGI protokoli bilan ishlaydi (sinxron).
  aiogram + aiohttp esa asinxron (ASGI) arxitekturasiga asoslangan.

  Shuning uchun ushbu fayl:
    1. aiohttp veb-ilovasini olib
    2. uni aiohttp-wsgi kutubxonasi yordamida
    3. WSGI interfeysiga o'giradi

  aiohttp-wsgi — aiohttp ilovalarni sinxron WSGI muhitlarida
  ishlata olish imkonini beradi.
"""

import asyncio
import logging
import sys
import os

# ──────────────────────────────────────────────────────────────────────
# Loyiha papkasini Python yo'liga qo'shish
# (cPanel ba'zan ish papkasini o'zgartirishi mumkin)
# ──────────────────────────────────────────────────────────────────────
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if _BASE_DIR not in sys.path:
    sys.path.insert(0, _BASE_DIR)

# ──────────────────────────────────────────────────────────────────────
# Loglash
# ──────────────────────────────────────────────────────────────────────
logging.basicConfig(
    level   = logging.INFO,
    format  = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(
            os.path.join(_BASE_DIR, "maktabai_wsgi.log"),
            encoding="utf-8"
        ),
    ],
)
log = logging.getLogger("passenger_wsgi")

# ──────────────────────────────────────────────────────────────────────
# aiohttp-wsgi integratsiyasi
# ──────────────────────────────────────────────────────────────────────
try:
    from aiohttp_wsgi import WSGIHandler
    log.info("✅ aiohttp-wsgi yuklab olingan.")
except ImportError as _err:
    log.critical(
        "❌ aiohttp-wsgi topilmadi: %s\n"
        "   Virtual muhitda o'rnating:\n"
        "   pip install aiohttp-wsgi",
        _err
    )
    raise

# ──────────────────────────────────────────────────────────────────────
# Asosiy aiohttp ilovasini import qilish
# ──────────────────────────────────────────────────────────────────────
try:
    from main import create_app
    log.info("✅ main.py muvaffaqiyatli import qilindi.")
except Exception as _import_err:
    log.critical("❌ main.py import xatoligi: %s", _import_err)
    raise

# ──────────────────────────────────────────────────────────────────────
# Event loop va aiohttp ilovasini tayyorlash
# ──────────────────────────────────────────────────────────────────────

def _build_wsgi_application():
    """
    aiohttp ilovasini WSGI ga moslaydi.

    Returns:
        WSGI callable — Passenger bu ob'yektni chaqiradi.
    """
    log.info("🔧 WSGI ilovasi qurilmoqda...")

    # Yangi event loop yaratish (Passenger har safar yangi process ochadi)
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    # aiohttp ilovasini yaratish
    aiohttp_app = create_app()

    # Startup hodisalarini ishga tushirish (webhook o'rnatish, DB ishga tushirish)
    loop.run_until_complete(aiohttp_app.startup())

    # WSGI handleri
    wsgi_handler = WSGIHandler(aiohttp_app)

    log.info("✅ WSGI ilovasi tayyor. Webhook va baza ishga tushirildi.")
    return wsgi_handler


# ──────────────────────────────────────────────────────────────────────
# WSGI KIRISH NUQTASI
# Passenger aynan 'application' nomli o'zgaruvchini izlaydi
# ──────────────────────────────────────────────────────────────────────
try:
    application = _build_wsgi_application()
    log.info("🚀 MaktabAI passenger_wsgi.py ishga tushdi!")
except Exception as startup_err:
    log.critical("💥 Ishga tushirishda xatolik: %s", startup_err, exc_info=True)

    # Xatolik bo'lsa ham Passenger e'tibor bermasin deb minimal WSGI qaytaramiz
    def application(environ, start_response):
        """Xatolik vaqtida minimal WSGI javobi."""
        body = b"MaktabAI: Ishga tushirishda xatolik. maktabai_wsgi.log faylini tekshiring."
        start_response(
            "500 Internal Server Error",
            [
                ("Content-Type", "text/plain; charset=utf-8"),
                ("Content-Length", str(len(body))),
            ],
        )
        return [body]
