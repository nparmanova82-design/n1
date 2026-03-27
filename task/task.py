from aiogram import Router, F, types
from aiogram.filters import Command

router = Router()

@router.message(Command("tasks"))
async def show_tasks_command(message: types.Message):
    
    await message.answer(" Bugungi vazifalaringiz ro'yxati:")

@router.message(F.text == " Vazifa qo'shish")
async def add_task_handler(message: types.Message):
    
    await message.answer("Yangi vazifa nomini kiriting:")

@router.callback_query(F.data.startswith("task_done_"))
async def complete_task(callback: types.CallbackQuery):
    task_id = callback.data.split("_")[-1]
    await callback.message.edit_text(f" {task_id}-sonli vazifa bajarildi!")
    await callback.answer()