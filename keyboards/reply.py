from aiogram.types import ReplyKeyboardMarkup,KeyboardButton

def start():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                [KeyboardButton(text='Kley')],
            ]
        ],resize_keyboard=True
    )