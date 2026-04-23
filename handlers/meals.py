import random
from aiogram import Router
from aiogram.types import CallbackQuery

from data import BREAKFAST, SNACK1, LUNCH, SNACK2, DINNER
from keyboards import meal_menu, back_menu

router = Router()

SECTIONS = {
    "breakfast": ("Завтрак", BREAKFAST),
    "snack1":    ("Перекус 1", SNACK1),
    "lunch":     ("Обед", LUNCH),
    "snack2":    ("Перекус 2", SNACK2),
    "dinner":    ("Ужин", DINNER),
}


def _format_option(letter: str, desc: str, kcal: int, p: int, f: int, c: int) -> str:
    return (
        f"<b>Вариант {letter}:</b>\n{desc}\n"
        f"<i>~{kcal} ккал · Б {p}г · Ж {f}г · У {c}г</i>"
    )


def _format_all(title: str, options: list) -> str:
    lines = [f"<b>{title} — все варианты:</b>\n"]
    for letter, desc, kcal, p, f, c in options:
        lines.append(_format_option(letter, desc, kcal, p, f, c))
    return "\n\n".join(lines)


def _format_random(title: str, options: list) -> str:
    letter, desc, kcal, p, f, c = random.choice(options)
    return f"<b>{title} — случайный вариант:</b>\n\n" + _format_option(letter, desc, kcal, p, f, c)


@router.callback_query(lambda c: c.data in SECTIONS)
async def section_menu(callback: CallbackQuery) -> None:
    section = callback.data
    title, _ = SECTIONS[section]
    await callback.message.edit_text(
        f"<b>{title}</b>\n\nВыбери действие:",
        reply_markup=meal_menu(section),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(lambda c: ":" in (c.data or "") and c.data.split(":")[0] in SECTIONS)
async def section_action(callback: CallbackQuery) -> None:
    section, action = callback.data.split(":", 1)
    title, options = SECTIONS[section]

    if action == "random":
        text = _format_random(title, options)
    else:
        text = _format_all(title, options)

    await callback.message.edit_text(text, reply_markup=back_menu(), parse_mode="HTML")
    await callback.answer()
