from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

from keyboards import main_menu

router = Router()

WELCOME_TEXT = (
    "👋 <b>План питания</b>\n\n"
    "Выбери раздел:"
)


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(WELCOME_TEXT, reply_markup=main_menu(), parse_mode="HTML")


@router.callback_query(lambda c: c.data == "main_menu")
async def back_to_main(callback: CallbackQuery) -> None:
    await callback.message.edit_text(WELCOME_TEXT, reply_markup=main_menu(), parse_mode="HTML")
    await callback.answer()
