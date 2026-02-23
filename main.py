import os
import asyncio
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import FSInputFile


load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")

bot = Bot(token=TOKEN)
dp = Dispatcher()


from buttons import main_menu, phone_button


class Registration(StatesGroup):
    name = State()
    phone = State()


@dp.message(Command("start"))
async def start(message: types.Message):

    user_name = message.from_user.first_name

    await message.answer(
        f"Assalomu alaykum, **{user_name}**! 😊\n"
        f"IT LIVE botiga xush kelibsiz. Quyidagi tugmalardan birini tanlang:",
        reply_markup=main_menu,
        parse_mode="Markdown"
    )



@dp.message(F.text == "It Live haqida")
async def itlive_info(message: types.Message):
    text = (
        "🎓 **IT LIVE ACADEMY**\n\n"
        "Bizning akademiyamiz axborot texnologiyalarining zamonaviy tendensiyalari bilan yaqindan tanishtiradi.\n"
        "Shinam o‘quv binosi va zamonaviy texnologiyalar bilan IT karyerangizni boshlang! 🚀"
    )

    video_path = os.path.join(os.path.dirname(__file__), "video", "it live lokatsiya boti uchun video lavha.mp4")

    if os.path.exists(video_path):
        video = FSInputFile(video_path)
        await message.answer_video(video, caption=text, parse_mode="Markdown")
    else:
        await message.answer(text, parse_mode="Markdown")
        await message.answer("Video fayli topilmadi 😔")



@dp.message(F.text == "📍 Lokatsiya")
async def send_location(message: types.Message):
    lat = 40.497429413635295
    lon = 68.76732674698373
    await message.answer("📍 Bizning manzil: Guliston shahri, IT LIVE markazi")
    await bot.send_location(chat_id=message.chat.id, latitude=lat, longitude=lon)



@dp.message(F.text == "📝 Ro‘yxatdan o‘tish")
async def royxatdan_otish(message: types.Message, state: FSMContext):
    await message.answer("Iltimos, ismingizni kiriting:")
    await state.set_state(Registration.name)


@dp.message(Registration.name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(ism=message.text)
    await message.answer(
        f"Rahmat {message.text}. Endi pastdagi tugmani bosib telefon raqamingizni yuboring:",
        reply_markup=phone_button
    )
    await state.set_state(Registration.phone)


@dp.message(Registration.phone, F.contact)
async def get_phone(message: types.Message, state: FSMContext):
    data = await state.get_data()
    ism = data.get("ism")
    phone = message.contact.phone_number

    await message.answer(
        "Rahmat! Siz muvaffaqiyatli ro‘yxatdan o‘tdingiz ✅\n"
        "Adminlarimiz tez orada siz bilan bog‘lanishadi.",
        reply_markup=main_menu
    )

    if ADMIN_ID:
        admin_text = (
            "🔔 **Yangi o‘quvchi qo‘shildi!**\n\n"
            f"👤 Ismi: {ism}\n"
            f"📞 Tel: +{phone}"
        )
        await bot.send_message(ADMIN_ID, admin_text, parse_mode="Markdown")

    await state.clear()



@dp.message(F.text == "📚 Kurslar")
async def kurslar(message: types.Message):
    await message.answer("📚 Bizning kurslarimiz: Python, Frontend, Grafik Dizayn.")


@dp.message(F.text == "💡 Foydali ma’lumotlar")
async def foydali(message: types.Message):
    await message.answer("Har kuni kamida 1 soat kod yozishni odat qiling! 💻")


@dp.message(F.text == "📌 Bog‘lanish")
async def boglanish(message: types.Message):
    await message.answer("Admin bilan bog'lanish: @Islombek_GIG")


async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())