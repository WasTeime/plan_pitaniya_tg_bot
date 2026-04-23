from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from data import SHOPPING_ITEMS


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Завтрак", callback_data="breakfast"),
            InlineKeyboardButton(text="Перекус 1", callback_data="snack1"),
        ],
        [
            InlineKeyboardButton(text="🍱 Обед", callback_data="lunch"),
            InlineKeyboardButton(text="Перекус 2", callback_data="snack2"),
        ],
        [
            InlineKeyboardButton(text="🍝 Ужин", callback_data="dinner"),
            InlineKeyboardButton(text="⚡ Нет времени", callback_data="notime"),
        ],
        [
            InlineKeyboardButton(text="🛒 Покупки", callback_data="shopping"),
            InlineKeyboardButton(text="Готовка", callback_data="cooking"),
        ],
    ])


def meal_menu(section: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎲 Случайный вариант", callback_data=f"{section}:random"),
            InlineKeyboardButton(text="📋 Все варианты", callback_data=f"{section}:all"),
        ],
        [
            InlineKeyboardButton(text="Назад", callback_data="main_menu"),
        ],
    ])


def shopping_keyboard(checked: set) -> InlineKeyboardMarkup:
    rows = []
    for i, (is_section, text) in enumerate(SHOPPING_ITEMS):
        if is_section:
            rows.append([InlineKeyboardButton(text=text, callback_data="noop")])
        else:
            mark = "✅" if i in checked else "⬜"
            rows.append([InlineKeyboardButton(text=f"{mark} {text}", callback_data=f"shop:{i}")])
    rows.append([InlineKeyboardButton(text="⬅️ Назад", callback_data="main_menu")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def back_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Назад", callback_data="main_menu")],
    ])
