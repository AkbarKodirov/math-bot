from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from sqlalchemy import select
from .states import Register
from .keyboards import phone_keyboard, main_menu
from .db import User, AsyncSessionLocal

import random
from .db import Test
from .config import ADMIN_IDS

router = Router()

async def generate_unique_test_id(session):
    while True:
        test_id = str(random.randint(100000, 999999))
        from sqlalchemy import select
        result = await session.execute(
            select(Test).where(Test.test_id == test_id)
        )
        existing = result.scalar_one_or_none()
        if not existing:
            return test_id
        
@router.message(F.text == "/createtest")
async def create_test(message: Message):
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("❌ You are not authorized.")
        return

    async with AsyncSessionLocal() as session:
        test_id = await generate_unique_test_id(session)

        new_test = Test(test_id=test_id)
        session.add(new_test)
        await session.commit()

    await message.answer(f"✅ Test created successfully!\n\nTest ID: {test_id}")

@router.message(F.text == "/start")
async def start(message: Message, state: FSMContext):
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == message.from_user.id)
        )
        user = result.scalar_one_or_none()

        if user:
            await message.answer(
                f"Welcome back, {user.full_name} ✅",
                reply_markup=main_menu()
            )
            return

    await message.answer("Enter your full name:")
    await state.set_state(Register.full_name)


@router.message(Register.full_name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(full_name=message.text)
    await message.answer(
        "Now share your phone number 👇",
        reply_markup=phone_keyboard()
    )
    await state.set_state(Register.phone)


@router.message(Register.phone, F.contact)
async def get_phone(message: Message, state: FSMContext):
    data = await state.get_data()

    async with AsyncSessionLocal() as session:
        user = User(
            telegram_id=message.from_user.id,
            full_name=data["full_name"],
            phone=message.contact.phone_number
        )
        session.add(user)
        await session.commit()

    await message.answer(
        "Registration successful ✅",
        reply_markup=main_menu()
    )
    await state.clear()


@router.message(Register.phone)
async def invalid_phone(message: Message):
    await message.answer("Please use the contact button.")