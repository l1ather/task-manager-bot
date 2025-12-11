from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from .states import TaskForm
from .database import add_task, get_tasks, update_task_status, delete_task
from .keyboards import CATEGORY_KB, tasks_list_kb, task_actions_kb

router = Router()

@router.message(Command("start"))
async def start_cmd(message: Message):
    await message.answer("Привет! Я модульный бот-задачник.\n /add — добавить задачу, /list — показать список.")


@router.message(Command("add"))
async def add_cmd(message: Message, state: FSMContext):
    await message.answer("Введите название задачи:")
    await state.set_state(TaskForm.waiting_title)


@router.message(TaskForm.waiting_title)
async def set_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await message.answer("Выберите категорию:", reply_markup=CATEGORY_KB)
    await state.set_state(TaskForm.waiting_category)


@router.callback_query(F.data.startswith("cat_"))
async def set_category(cb: CallbackQuery, state: FSMContext):
    category = cb.data.replace("cat_", "")
    await state.update_data(category=category)
    await cb.message.answer("Введите дедлайн (в формате YYYY-MM-DD или '-' если нет):")
    await state.set_state(TaskForm.waiting_deadline)
    await cb.answer()


@router.message(TaskForm.waiting_deadline)
async def set_deadline(message: Message, state: FSMContext):
    await state.update_data(deadline=message.text)
    await message.answer("Введите время напоминания (например 18:00 или '-' если не нужно):")
    await state.set_state(TaskForm.waiting_reminder)


@router.message(TaskForm.waiting_reminder)
async def finish_task(message: Message, state: FSMContext):
    data = await state.get_data()
    reminder = message.text

    add_task(
        user_id=message.from_user.id,
        title=data["title"],
        category=data["category"],
        deadline=data["deadline"],
        reminder=reminder
    )
    await state.clear()
    await message.answer("Задача успешно создана!")


@router.message(Command("list"))
async def list_cmd(message: Message):
    tasks = get_tasks(message.from_user.id)
    if not tasks:
        await message.answer("У вас нет задач.")
        return
    await message.answer("Ваши задачи:", reply_markup=tasks_list_kb(tasks))


@router.callback_query(F.data.startswith("task_"))
async def task_menu(cb: CallbackQuery):
    task_id = int(cb.data.split("_")[1])
    await cb.message.answer("Что сделать с задачей?", reply_markup=task_actions_kb(task_id))
    await cb.answer()


@router.callback_query(F.data.startswith("done_"))
async def done_task(cb: CallbackQuery):
    task_id = int(cb.data.split("_")[1])
    update_task_status(task_id, "done")
    await cb.message.answer("Задача отмечена выполненной!")
    await cb.answer()


@router.callback_query(F.data.startswith("del_"))
async def delete_task_cb(cb: CallbackQuery):
    task_id = int(cb.data.split("_")[1])
    delete_task(task_id)
    await cb.message.answer("Задача удалена.")
    await cb.answer()
