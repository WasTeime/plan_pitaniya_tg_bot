from aiogram import Router
from aiogram.types import CallbackQuery

from data import NO_TIME, COOKING
from keyboards import back_menu, shopping_keyboard

router = Router()

# user_id -> set of checked item indices (сбрасывается при входе в раздел)
_shopping_state: dict[int, set] = {}

SHOPPING_HEADER = "🛒 <b>Список покупок на 6 дней</b>\n\nОтмечай что уже купил:"


@router.callback_query(lambda c: c.data == "noop")
async def noop(callback: CallbackQuery) -> None:
    await callback.answer()


@router.callback_query(lambda c: c.data == "notime")
async def no_time(callback: CallbackQuery) -> None:
    await callback.message.edit_text(NO_TIME, reply_markup=back_menu(), parse_mode="HTML")
    await callback.answer()


@router.callback_query(lambda c: c.data == "shopping")
async def shopping(callback: CallbackQuery) -> None:
    _shopping_state[callback.from_user.id] = set()
    await callback.message.edit_text(
        SHOPPING_HEADER,
        reply_markup=shopping_keyboard(set()),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(lambda c: c.data and c.data.startswith("shop:"))
async def toggle_item(callback: CallbackQuery) -> None:
    user_id = callback.from_user.id
    idx = int(callback.data.split(":")[1])

    state = _shopping_state.setdefault(user_id, set())
    state.discard(idx) if idx in state else state.add(idx)

    await callback.message.edit_reply_markup(reply_markup=shopping_keyboard(state))
    await callback.answer()


@router.callback_query(lambda c: c.data == "cooking")
async def cooking(callback: CallbackQuery) -> None:
    await callback.message.edit_text(COOKING, reply_markup=back_menu(), parse_mode="HTML")
    await callback.answer()
