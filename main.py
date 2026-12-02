import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardRemove,
)

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

CAKES = ["Shokoladli", "Medovik", "Mevali", "Napoleon"]


class Order(StatesGroup):
    cake = State()
    people = State()
    date = State()
    name = State()
    phone = State()


def cakes_keyboard():
    rows = [
        [KeyboardButton(text=CAKES[0]), KeyboardButton(text=CAKES[1])],
        [KeyboardButton(text=CAKES[2]), KeyboardButton(text=CAKES[3])],
    ]
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)


def phone_keyboard():
    rows = [[KeyboardButton(text="📞 Raqamni yuborish", request_contact=True)]]
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Assalomu alaykum! 🎂 Tort buyurtma qilish uchun tort turini tanlang:",
        reply_markup=cakes_keyboard(),
    )
    await state.set_state(Order.cake)


@dp.message(Order.cake)
async def get_cake(message: Message, state: FSMContext):
    if message.text not in CAKES:
        await message.answer("Iltimos, tugmalardan birini tanlang.")
        return
    await state.update_data(cake=message.text)
    await message.answer(
        "Necha kishilik tort kerak?", reply_markup=ReplyKeyboardRemove()
    )
    await state.set_state(Order.people)


@dp.message(Order.people)
async def get_people(message: Message, state: FSMContext):
    await state.update_data(people=message.text)
    await message.answer("Qaysi kunga kerak?
