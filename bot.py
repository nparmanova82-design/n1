import asyncio
from aiogram import Bot, Dispatcher

TOKEN = "8589464128:AAF-2avhKm8o6s-rlBIvp3nS95oiv_cWeLw"

async def main():
    bot = Bot(token=TOKEN)      
    dp = Dispatcher()

    print("Bot is starting...")
    await dp.start_polling(bot)  

if __name__ == "__main__":
    asyncio.run(main())