# from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
 

# def main_menu():
#     keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
#     btn1 = KeyboardButton(config.BTN_CART)
#     btn2 = KeyboardButton(config.BTN_TASKS)
#     btn3 = KeyboardButton(config.BTN_ADD)
#     keyboard.add(btn1, btn2).add(btn3)
#     return keyboard

# # Пример инлайн-кнопок (под 
# def item_control_kb(item_id):
#     keyboard = InlineKeyboardMarkup()
#     btn_done = InlineKeyboardButton("✅ Куплено", callback_data=f"buy_{item_id}")
#     keyboard.add(btn_done)
#     return keyboard