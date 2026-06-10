from aiogram import Bot, Dispatcher, types
import asyncio

TOKEN = 7992619864:AAFlMduWe454pWKuXnNC_lO3-wgP8893CtE

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def start(message: types.Message):
    if message.text == "/start":
        await message.answer("Salom! Bot ishlayapti ✅")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
  aiogram
