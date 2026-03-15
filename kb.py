from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# Главное меню
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛠 Услуги"), KeyboardButton(text="📂 Проекты")],
        [KeyboardButton(text="📞 Контакты")]
    ],
    resize_keyboard=True
)

# Выбор направления
category_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🤖 Telegram Bot", callback_data="cat_tg")],
    [InlineKeyboardButton(text="🌐 Web (Сайты)", callback_data="cat_web")]
])

# Услуги
def get_services_kb(prefix):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Разработка", callback_data=f"{prefix}_dev")],
        [InlineKeyboardButton(text="🔧 Доработка", callback_data=f"{prefix}_fix")],
        [InlineKeyboardButton(text="🧠 Внедрение ИИ", callback_data=f"{prefix}_ai")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="back_to_main")]
    ])

# Проекты
projects_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🐙 Мой GitHub", url="https://github.com/Nurgeldi-KK")]
])

# Контакты
contact_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="💬 WhatsApp", url="https://wa.me/996706572023")],
    [InlineKeyboardButton(text="✈️ Telegram Личка", url="https://t.me/ZONIXKG")]
])

# Админка
admin_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📊 Статистика")],
        [KeyboardButton(text="📩 Сделать рассылку")],
        [KeyboardButton(text="🏠 На главную")]
    ],
    resize_keyboard=True)

# Главное меню
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛠 Услуги"), KeyboardButton(text="📂 Проекты")],
        [KeyboardButton(text="📞 Контакты")]
    ],
    resize_keyboard=True
)

# Выбор направления
category_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🤖 Telegram Bot", callback_data="cat_tg")],
    [InlineKeyboardButton(text="🌐 Web (Сайты)", callback_data="cat_web")]
])

# Услуги
def get_services_kb(prefix):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Разработка", callback_data=f"{prefix}_dev")],
        [InlineKeyboardButton(text="🔧 Доработка", callback_data=f"{prefix}_fix")],
        [InlineKeyboardButton(text="🧠 Внедрение ИИ", callback_data=f"{prefix}_ai")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="back_to_main")]
    ])

# Проекты
projects_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🐙 Мой GitHub", url="https://github.com/Nurgeldi-KK")]
])

# Контакты
contact_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="💬 WhatsApp", url="https://wa.me/996706572023")],
    [InlineKeyboardButton(text="✈️ Telegram Личка", url="https://t.me/ZONIXKG")]
])

# Админка
admin_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📊 Статистика")],
        [KeyboardButton(text="📩 Сделать рассылку")],
        [KeyboardButton(text="🏠 На главную")]
    ],
    resize_keyboard=True
)