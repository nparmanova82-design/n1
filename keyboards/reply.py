from aiogram.types import ReplyKeyboardMarkup,KeyboardButton

def start():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                [KeyboardButton(text='Nma gap')],
            ]
        ],resize_keyboard=True
    )