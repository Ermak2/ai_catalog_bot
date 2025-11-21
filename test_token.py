from dotenv import load_dotenv
import os
from aiogram import Bot

# Загружаем токен
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    print("Ошибка: токен не найден в .env")
else:
    print("Токен найден!")

# Попытка создать объект бота
try:
    bot = Bot(token=TOKEN)
    print("Объект бота создан успешно. Токен действителен.")
except Exception as e:
    print("Ошибка при создании бота:", e)