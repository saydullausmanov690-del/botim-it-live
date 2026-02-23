from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Asosiy menyu
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="It Live haqida")],
        [KeyboardButton(text="📚 Kurslar"), KeyboardButton(text="📝 Ro‘yxatdan o‘tish")],
        [KeyboardButton(text="📌 Bog‘lanish"), KeyboardButton(text="💡 Foydali ma’lumotlar")],
        [KeyboardButton(text="📍 Lokatsiya")]
    ],
    resize_keyboard=True
)

# Raqam yuborish tugmasi
phone_button = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📞 Telefon raqamni yuborish", request_contact=True)]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)