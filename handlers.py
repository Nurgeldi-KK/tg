import asyncio
from aiogram import Router, F, types, Bot
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import kb, database as db
from config import ADMIN_ID

router = Router()

class BroadCast(StatesGroup):
    text = State()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await db.add_user(message.from_user.id)
    await message.answer("Привет! Я бот-визитка IT-специалиста @ZONIXKG. Выбери пункт меню:", reply_markup=kb.main_menu)

@router.message(F.text == "🛠 Услуги")
async def services(message: types.Message):
    await message.answer("Пожалуйста, выберите направление:", reply_markup=kb.category_kb)

@router.message(F.text == "📂 Проекты")
async def projects(message: types.Message):
    await message.answer("У меня есть боты пэт-проекты. Подробности в ЛС, код на GitHub:", reply_markup=kb.projects_kb)

@router.message(F.text == "📞 Контакты")
async def contacts(message: types.Message):
    await message.answer("Напишите куда вам удобно:", reply_markup=kb.contact_kb)

@router.message(F.text == "🏠 На главную")
async def to_main(message: types.Message):
    await message.answer("Главное меню:", reply_markup=kb.main_menu)

# --- CALLBACKS (ЧИСТЫЙ ИНТЕРФЕЙС) ---
@router.callback_query(F.data == "cat_tg")
async def tg_cat(call: types.CallbackQuery):
    await call.message.edit_text("Выберите категорию услуг для Telegram Bot:", reply_markup=kb.get_services_kb("tg"))

@router.callback_query(F.data == "cat_web")
async def web_cat(call: types.CallbackQuery):
    await call.message.edit_text("Выберите категорию услуг для Web (Сайты):", reply_markup=kb.get_services_kb("web"))

@router.callback_query(F.data.endswith("_dev"))
async def s_dev(call: types.CallbackQuery):
    text = "🚀 **Разработка**\n\n!!! ВАЖНО Я ИСПОЛЬЗУЮ ТОЛЬКО СТЭК: Aiogram, telebot, SQLite !!!\nСроки: от 3ч до 2 дней. Цена инд."
    await call.message.edit_text(text, reply_markup=kb.get_services_kb(call.data.split('_')[0]))

@router.callback_query(F.data.endswith("_fix"))
async def s_fix(call: types.CallbackQuery):
    text = "🔧 **Доработка**\n\n!!! ВАЖНО Я ИСПОЛЬЗУЮ ТОЛЬКО СТЭК: Aiogram, telebot, SQLite !!!\nЦена зависит от сложности."
    await call.message.edit_text(text, reply_markup=kb.get_services_kb(call.data.split('_')[0]))

@router.callback_query(F.data.endswith("_ai"))
async def s_ai(call: types.CallbackQuery):
    text = "🧠 **Внедрение ИИ**\n\n!!! ВАЖНО Я ИСПОЛЬЗУЮ ТОЛЬКО СТЭК: Aiogram, telebot, SQLite !!!\nИнтеграция ChatGPT и нейросетей."
    await call.message.edit_text(text, reply_markup=kb.get_services_kb(call.data.split('_')[0]))

@router.callback_query(F.data == "back_to_main")
async def back(call: types.CallbackQuery):
    await call.message.edit_text("Пожалуйста, выберите направление:", reply_markup=kb.category_kb)

# --- АДМИНКА ---
@router.message(Command("admin"))
async def admin_cmd(message: types.Message):
    if message.from_user.id == ADMIN_ID:
        await message.answer("Админ-панель:", reply_markup=kb.admin_menu)

@router.message(F.text == "📊 Статистика")
async def stats(message: types.Message):
    if message.from_user.id == ADMIN_ID:
        count = await db.get_count()
        await message.answer(f"Бот активирован {count} раз(а).")

@router.message(F.text == "📩 Сделать рассылку")
async def br_start(message: types.Message, state: FSMContext):
    if message.from_user.id == ADMIN_ID:
        await message.answer("Введите сообщение для рассылки:")
        await state.set_state(BroadCast.text)

@router.message(BroadCast.text)
async def br_do(message: types.Message, state: FSMContext, bot: Bot):
    if message.text == "🏠 На главную":
        await state.clear()
        return await message.answer("Отменено", reply_markup=kb.admin_menu)
    users = await db.get_all_users()
    count = 0
    for u_id in users:
        try:
            await bot.send_message(u_id, message.text)
            count += 1
            await asyncio.sleep(0.05)
        except: pass
    await message.answer(f"Рассылка окончена. Получили {count} чел.", reply_markup=kb.admin_menu)
    await state.clear()