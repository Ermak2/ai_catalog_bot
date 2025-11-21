import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

# Загрузка токена
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    print("Ошибка: токен не найден")
    exit(1)

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Главное меню
keyboard_main = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Профессии")],
        [KeyboardButton(text="Нейросети")],
        [KeyboardButton(text="Российские нейросети")]
    ],
    resize_keyboard=True
)

# Профессии
professions = {
    "Маркетолог": {
        "description": "Маркетолог анализирует аудиторию и создаёт рекламные кампании.",
        "ai_tools": [
            {"name": "ChatGPT", "url": "https://chat.openai.com"},
            {"name": "GigaChat", "url": "https://gigachat.ru"}
        ],
        "how_help": [
            "Пишет рекламные тексты",
            "Анализирует конкурентов",
            "Создает контент-планы",
            "Генерирует идеи для постов",
            "Проводит быстрые исследования"
        ]
    },
    "Дизайнер": {
        "description": "Дизайнер создает визуальные концепции и графику для продукта.",
        "ai_tools": [
            {"name": "Midjourney", "url": "https://www.midjourney.com"},
            {"name": "Kandinsky", "url": "https://fusionbrain.ai"}
        ],
        "how_help": [
            "Генерирует концептуальные картинки",
            "Создает логотипы и баннеры",
            "Делает визуализацию идей",
            "Автоматизирует повторяющиеся элементы"
        ]
    },
    "Программист": {
        "description": "Программист пишет код и создает программы и приложения.",
        "ai_tools": [
            {"name": "ChatGPT", "url": "https://chat.openai.com"},
            {"name": "YandexGPT", "url": "https://yandex.ru/"}
        ],
        "how_help": [
            "Генерирует примеры кода",
            "Объясняет ошибки",
            "Создает алгоритмы",
            "Помогает с документацией"
        ]
    },
    "Аналитик данных": {
        "description": "Аналитик данных собирает, обрабатывает и анализирует данные для принятия решений.",
        "ai_tools": [
            {"name": "ChatGPT", "url": "https://chat.openai.com"},
            {"name": "Sputnik AI", "url": "https://sputnik.ru"}
        ],
        "how_help": [
            "Обрабатывает большие данные",
            "Создает визуализации",
            "Находит закономерности",
            "Пишет отчёты и рекомендации"
        ]
    },
    "SMM-специалист": {
        "description": "SMM-специалист продвигает бренды в социальных сетях.",
        "ai_tools": [
            {"name": "ChatGPT", "url": "https://chat.openai.com"},
            {"name": "GigaChat", "url": "https://gigachat.ru"}
        ],
        "how_help": [
            "Создает посты и сценарии контента",
            "Подбирает хэштеги и тексты",
            "Анализирует эффективность публикаций",
            "Генерирует идеи для кампаний"
        ]
    }
}

# Зарубежные нейросети
foreign_ai = {
    "ChatGPT": {
        "description": "Мощная нейросеть для генерации текста, кода и ответов на вопросы. Подходит для работы с информацией и автоматизации рутинных задач.",
        "url": "https://chat.openai.com",
        "tasks": ["Пишет тексты", "Генерирует код", "Отвечает на вопросы", "Помогает в обучении"]
    },
    "Midjourney": {
        "description": "Создает изображения на основе текстовых описаний. Отлично подходит для визуализации идей и концепт-арта.",
        "url": "https://www.midjourney.com",
        "tasks": ["Генерация картинок", "Концепт-арт", "Иллюстрации", "Дизайн"]
    },
    "Claude AI": {
        "description": "Продвинутая нейросеть для анализа текста и генерации ответов. Хорошо справляется с длинными инструкциями и сложными запросами.",
        "url": "https://www.anthropic.com/claude",
        "tasks": ["Чат-бот", "Анализ текста", "Создание идей", "Обработка информации"]
    },
    "Bard AI": {
        "description": "ИИ от Google для генерации текстов, идей и креативного контента. Отлично подходит для креативных задач.",
        "url": "https://bard.google.com",
        "tasks": ["Генерация текстов", "Создание идей", "Помощь в обучении", "Писательские задачи"]
    }
}

# Российские нейросети
russian_ai = {
    "YandexGPT": {
        "description": "Нейросеть Яндекса для диалогов и генерации текстов на русском языке. Хорошо справляется с локальными запросами и интеграцией в сервисы Яндекса.",
        "url": "https://yandex.ru",
        "tasks": ["Чат-бот", "Анализ текста", "Создание контента", "Автоматизация работы"]
    },
    "Sputnik AI": {
        "description": "Нейросеть для обработки данных и аналитики. Помогает строить визуализации и отчеты.",
        "url": "https://sputnik.ru",
        "tasks": ["Обработка данных", "Визуализация", "Отчёты", "Анализ больших данных"]
    },
    "GigaChat": {
        "description": "Российская альтернатива ChatGPT. Используется для диалогов, генерации текстов и помощи в обучении.",
        "url": "https://gigachat.ru",
        "tasks": ["Чат-бот", "Создание текстов", "Обучение", "Подготовка контента"]
    },
    "SberGPT": {
        "description": "Чат-бот от Сбера для генерации текстов и бизнес-задач. Подходит для корпоративного использования и обучения.",
        "url": "https://sber.ai",
        "tasks": ["Чат-бот", "Генерация текстов", "Анализ данных", "Создание контента"]
    },
    "Tinkoff AI": {
        "description": "Нейросеть от Тинькофф для финансового анализа и работы с данными. Используется для отчетов и прогнозов.",
        "url": "https://tinkoff.ru",
        "tasks": ["Анализ финансов", "Отчёты", "Прогнозы", "Помощь в принятии решений"]
    }
}

# Клавиатуры
keyboard_prof = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text=p)] for p in professions.keys()] +
             [[KeyboardButton(text="🏠 Главное меню")]],
    resize_keyboard=True
)
keyboard_back = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="⬅️ Назад к профессиям")],
              [KeyboardButton(text="🏠 Главное меню")]],
    resize_keyboard=True
)
keyboard_foreign_ai = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text=name)] for name in foreign_ai.keys()] +
             [[KeyboardButton(text="🏠 Главное меню")]],
    resize_keyboard=True
)
keyboard_russian_ai = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text=name)] for name in russian_ai.keys()] +
             [[KeyboardButton(text="🏠 Главное меню")]],
    resize_keyboard=True
)

# Обработчик сообщений
@dp.message()
async def all_messages(message: types.Message):
    text = message.text

    # Главное меню
    if text == "/start" or text == "🏠 Главное меню":
        await message.answer("Привет! Выбери раздел:", reply_markup=keyboard_main)

    # Профессии
    elif text == "Профессии":
        await message.answer("Выберите профессию:", reply_markup=keyboard_prof)
    elif text in professions:
        prof = professions[text]
        msg = f"**{text}**\n\n{prof['description']}\n\n**Полезные нейросети:**\n"
        for tool in prof["ai_tools"]:
            msg += f"- [{tool['name']}]({tool['url']})\n"
        msg += "\n**Как помогают:**\n"
        for h in prof["how_help"]:
            msg += f"- {h}\n"
        await message.answer(msg, parse_mode="Markdown", reply_markup=keyboard_back)
    elif text == "⬅️ Назад к профессиям":
        await message.answer("Выберите профессию:", reply_markup=keyboard_prof)

    # Зарубежные нейросети
    elif text == "Нейросети":
        await message.answer("Выберите зарубежную нейросеть:", reply_markup=keyboard_foreign_ai)
    elif text in foreign_ai:
        ai = foreign_ai[text]
        msg = f"**{text}**\n\n{ai['description']}\n\n**Задачи:**\n"
        for t in ai["tasks"]:
            msg += f"- {t}\n"
        msg += f"\nСсылка: [Перейти]({ai['url']})"
        await message.answer(msg, parse_mode="Markdown", reply_markup=keyboard_foreign_ai)

    # Российские нейросети
    elif text == "Российские нейросети":
        await message.answer("Выберите российскую нейросеть:", reply_markup=keyboard_russian_ai)
    elif text in russian_ai:
        ai = russian_ai[text]
        msg = f"**{text}**\n\n{ai['description']}\n\n**Задачи:**\n"
        for t in ai["tasks"]:
            msg += f"- {t}\n"
        msg += f"\nСсылка: [Перейти]({ai['url']})"
        await message.answer(msg, parse_mode="Markdown", reply_markup=keyboard_russian_ai)

    else:
        await message.answer("Выбери раздел из меню.", reply_markup=keyboard_main)

# Запуск бота
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())