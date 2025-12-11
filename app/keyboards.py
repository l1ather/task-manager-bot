from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

CATEGORY_KB = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Работа", callback_data="cat_work")],
        [InlineKeyboardButton(text="Учёба", callback_data="cat_study")],
        [InlineKeyboardButton(text="Дом", callback_data="cat_home")],
    ]
)


def task_actions_kb(task_id: int):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Сделано", callback_data=f"done_{task_id}")],
            [InlineKeyboardButton(text="Удалить", callback_data=f"del_{task_id}")],
        ]
    )


def tasks_list_kb(tasks):
    kb = InlineKeyboardMarkup(inline_keyboard=[])
    for task_id, title, cat, d, r, status in tasks:
        kb.inline_keyboard.append([
            InlineKeyboardButton(
                text=f"{title} ({cat}) [{status}]",
                callback_data=f"task_{task_id}"
            )
        ])
    return kb
