import random
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

TOKEN = "8508765813:AAHd2zHyAw-RNqaFy13wBP8hkArbetUkeKU"

bot = Bot(TOKEN)
dp = Dispatcher()
games = {}

@dp.message(Command("start"))
async def start(m: Message):
    await m.answer("Привет! Это игра Больше-Меньше 🎯\nНапиши /new чтобы начать")

@dp.message(Command("new"))
async def new_game(m: Message):
    games[m.from_user.id] = random.randint(1, 100)
    await m.answer("Я загадал число от 1 до 100. Угадай!")

@dp.message()
async def guess(m: Message):
    uid = m.from_user.id
    if uid not in games:
        await m.answer("Сначала напиши /new")
        return
    try:
        x = int(m.text)
    except:
        await m.answer("Нужно написать число")
        return

    secret = games[uid]
    if x == secret:
        games.pop(uid)
        await m.answer("🎉 Угадал! Напиши /new чтобы сыграть ещё")
    elif x < secret:
        await m.answer("Больше 🔼")
    else:
        await m.answer("Меньше 🔽")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
