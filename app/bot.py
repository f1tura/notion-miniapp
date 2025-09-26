import os, asyncio
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message, InlineKeyboardButton, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder

load_dotenv()

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
WEBAPP_URL = os.environ.get("WEBAPP_URL", "").strip()  # ДОЛЖЕН быть HTTPS (cloudflared/домен)
DEV_USE_POLLING = os.environ.get("DEV_USE_POLLING", "1") in ("1","true","True")

bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()

@dp.message(F.text == "/start")
async def on_start(msg: Message):
    if not WEBAPP_URL or not WEBAPP_URL.startswith("https://"):
        await msg.answer("WEBAPP_URL не задан или без HTTPS. Укажи HTTPS-адрес в .env")
        return
    kb = InlineKeyboardBuilder()
    kb.add(InlineKeyboardButton(text="Открыть файл", web_app=WebAppInfo(url=WEBAPP_URL)))
    await msg.answer("Открываю мини-приложение:", reply_markup=kb.as_markup())

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    if DEV_USE_POLLING:
        asyncio.run(main())
