from aiogram import F, Dispatcher 
from aiogram.types import Message 
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio


from handlers.start import router as start_router



async def main():
    TOKEN="8589464128:AAF-2avhKm8o6s-rlBIvp3nS95oiv_cWeLw"
    bot=Bot(token=TOKEN)
    dp=Dispatcher(storage=MemoryStorage())

    dp.include_router(start_router)


    print("Bot is starting...")
    await dp.start_polling(Bot)
    

if __name__=="__main__":
    asyncio.run(main())