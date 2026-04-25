import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = "AAFSqzOMFketTNHXrx5rvWGGgkG09a_Qqbc"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Главное меню
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💻 Услуги")],
        [KeyboardButton(text="📁 Портфолио")],
        [KeyboardButton(text="💰 Цены")],
        [KeyboardButton(text="📞 Заказать сайт")]
    ],
    resize_keyboard=True
)

@dp.message(F.text == "/start")
async def start(message: Message):
    await message.answer(
        "🚀 Добро пожаловать в VebProrab!\n\n"
        "Мы создаём современные сайты, которые приносят клиентов.\n"
        "Выберите раздел ниже 👇",
        reply_markup=menu
    )

@dp.message(F.text == "💻 Услуги")
async def services(message: Message):
    await message.answer(
        "💻 Наши услуги:\n\n"
        "• Лендинги (Landing Page)\n"
        "• Сайты для бизнеса\n"
        "• Telegram-боты\n"
        "• Интернет-магазины\n"
        "• Дизайн и UI/UX\n\n"
        "🔥 Всё под ключ!"
    )

@dp.message(F.text == "📁 Портфолио")
async def portfolio(message: Message):
    await message.answer(
        "📁 Примеры работ:\n\n"
        "• Сайт для бизнеса (конверсия +40%)\n"
        "• Интернет-магазин\n"
        "• Telegram бот для заявок\n\n"
        "👉 Хотите так же? Нажмите 'Заказать сайт'"
    )

@dp.message(F.text == "💰 Цены")
async def prices(message: Message):
    await message.answer(
        "💰 Примерные цены:\n\n"
        "• Лендинг — от 50€\n"
        "• Сайт — от 120€\n"
        "• Бот — от 40€\n\n"
        "Цена зависит от сложности проекта."
    )

@dp.message(F.text == "📞 Заказать сайт")
async def order(message: Message):
    await message.answer(
        "📞 Чтобы заказать сайт:\n\n"
        "Напишите:\n"
        "1. Тип сайта\n"
        "2. Пример\n"
        "3. Бюджет\n\n"
        "Мы ответим вам в ближайшее время 🚀"
    )

@dp.message()
async def fallback(message: Message):
    await message.answer("Используйте меню ниже 👇", reply_markup=menu)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())