# 🎓 MaktabAI — Telegram Guruhlari uchun AI O'quv Yordamchisi

> **@maktabsibot** — Guruhlar uchun AI muloqot, test o'tkazish va reyting tizimi.

---

## 📁 Loyiha Tuzilmasi

```
maktabai/
├── config.py           → Barcha sozlamalar va muhit o'zgaruvchilari
├── database.py         → SQLite baza, jadvallar, CRUD, reyting mantiqi
├── main.py             → Bot asosiy mantig'i, FSM, Gemini, Webhook
├── passenger_wsgi.py   → cPanel Passenger WSGI kirish nuqtasi
├── requirements.txt    → Kerakli kutubxonalar
├── .env.example        → Sozlamalar namunasi (.env ga nusxalang)
├── maktabai.db         → SQLite bazasi (bot yaratadi)
└── maktabai.log        → Log fayllar (bot yaratadi)
```

---

## ⚙️ O'rnatish Qo'llanmasi

### 1. cPanel ga fayllarni yuklash

cPanel **File Manager** yoki FTP orqali barcha fayllarni,
masalan, `~/maktabai/` papkasiga yuklang.

### 2. Virtual muhit yaratish

cPanel → **Setup Python App** bo'limiga kiring:

| Maydon | Qiymat |
|---|---|
| Python versiyasi | 3.10 yoki undan yuqori |
| Application root | `/home/username/maktabai` |
| Application startup file | `passenger_wsgi.py` |
| Application Entry point | `application` |

"Create" tugmasini bosing. cPanel avtomatik virtual muhit yaratadi.

### 3. Kutubxonalarni o'rnatish

cPanel terminal yoki SSH orqali:

```bash
cd ~/maktabai
source /home/username/virtualenv/maktabai/3.10/bin/activate
pip install -r requirements.txt
```

### 4. `.env` faylini sozlash

```bash
cp .env.example .env
nano .env   # Yoki cPanel File Manager orqali tahrirlang
```

To'ldirish kerak bo'lgan muhim maydonlar:

```dotenv
BOT_TOKEN=your_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
WEBHOOK_HOST=https://yourdomain.com
ADMIN_IDS=your_telegram_id
```

### 5. Webhook SSL sertifikati

Webhook ishlashi uchun domeningizda **HTTPS (SSL)** faollashtirilgan bo'lishi shart.
cPanel → **SSL/TLS** → "AutoSSL" orqali bepul sertifikat olish mumkin.

### 6. Ilovani qayta ishga tushirish

cPanel → **Setup Python App** → Ilovangiz yonidagi **Restart** tugmasini bosing.

---

## 🤖 Bot Buyruqlari

| Buyruq | Tavsif |
|---|---|
| `/start` | Botni ishga tushirish |
| `/test` | Yangi quiz boshlash |
| `/reyting` | Guruh reytingini ko'rish |
| `/yordam` | Yordam va buyruqlar |
| `/admin` | Admin paneli (faqat adminlar) |
| `/bekor` | Joriy amalni bekor qilish |

**AI muloqot:**
- `@maktabsibot [savol]` — Botni mention qiling
- Bot xabariga reply qiling

---

## 🗄️ Ma'lumotlar Bazasi Sxemasi

```
users          → Foydalanuvchilar (user_id, full_name, ...)
groups         → Guruhlar (group_id, title, is_active, ...)
quizzes        → Testlar (quiz_id, topic, difficulty, ...)
quiz_results   → Natijalar (user_id, correct, score, ...)
announcements  → E'lonlar tarixi
```

**Ball hisoblash formulasi:**
```
score = (correct_answers / total_questions) × 100
```

---

## 📊 Reyting Davrlari

| Davr | Tavsif |
|---|---|
| 📅 Kunlik | Bugungi natijalar |
| 📆 Haftalik | Oxirgi 7 kun |
| 🗓 Oylik | Oxirgi 30 kun |
| 🏆 Umumiy | Barcha vaqt |

> Har bir guruh o'zining alohida reytingiga ega!

---

## 🔑 API Kalitlarini Olish

**Telegram Bot Token:**
1. [@BotFather](https://t.me/BotFather) ga yozing
2. `/newbot` → Bot nomi va username kiriting
3. Token nusxalab `.env` ga joylashtiring

**Google Gemini API:**
1. [Google AI Studio](https://aistudio.google.com/) ga kiring
2. "Create API Key" tugmasini bosing
3. Kalitni `.env` ga joylashtiring

---

## 🛠️ Texnologiyalar

- **aiogram 3.x** — Telegram bot freymvorki
- **aiohttp** — Asinxron veb-server (webhook)
- **aiohttp-wsgi** — WSGI ko'prik (cPanel uchun)
- **Google Gemini** — AI savol/javob generatsiyasi
- **SQLite** — Yengil va tez ma'lumotlar bazasi
- **python-dotenv** — Muhit o'zgaruvchilari

---

## 📜 Litsenziya

Ushbu loyiha ochiq maqsadlar uchun professional portfolio
doirasida yaratilgan. Barcha huquqlar himoyalangan.