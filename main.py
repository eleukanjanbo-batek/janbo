import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
import os
from dotenv import load_dotenv
load_dotenv()

b = os.getenv("TOKEN")
bot = Bot(token=b)
dp = Dispatcher()

# Oddiy menyu (Reply Keyboard)
menyu = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text="Kurslar dizimi📚"), KeyboardButton(text="Kurslarga jaziliw📝")],
        [KeyboardButton(text="Sabaqlardi korsetiw🎥"), KeyboardButton(text="Admin menen baylanisiw📩")]
    ],
    resize_keyboard=True
)

menyu2 = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text="Python"), KeyboardButton(text="SMM")],
        [KeyboardButton(text="Rus tili"), KeyboardButton(text="Ingilis tili")]
    ],
    resize_keyboard=True
)

# Inline menyu (Xatolik shu yerda edi)
# keyboard_inline = InlineKeyboardMarkup(
#     inline_keyboard=[
#         # Inline tugmada callback_data bo'lishi shart!
#         [InlineKeyboardButton(text="Python", callback_data="course_python")],
#         [InlineKeyboardButton(text="SMM", callback_data="course_smm")],
#         [InlineKeyboardButton(text="Dizayner", callback_data="course_design")]
#     ]
# )

@dp.message(CommandStart())
async def start(a: Message):
    await a.answer(f"Assalawma aleykum {a.from_user.first_name}", reply_markup=menyu)

@dp.message()
async def m(a: Message):
    if a.text == "Kurslar dizimi📚":
        await a.answer("Bizdin kurslar dizimi:\n"
        "1.Python\n2.SMM\n3.Rus tili\n4.Inglis tili")
    elif a.text == "Kurslarga jaziliw📝":
        await a.answer("Kurslarga jaziliw ushin:", reply_markup=menyu2)

async def main():
    await dp.start_polling(bot)

if __name__ == "main":
    asyncio.run(main())