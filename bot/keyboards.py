from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def phone_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📱 Share Contact", request_contact=True)]
        ],
        resize_keyboard=True
    )


def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📄 Mock Check")],
            [KeyboardButton(text="📊 My Results")],
            [KeyboardButton(text="ℹ️ How to Send Answers")]
        ],
        resize_keyboard=True
    )