from aiogram.fsm.state import StatesGroup, State

class TaskForm(StatesGroup):
    waiting_title = State()
    waiting_category = State()
    waiting_deadline = State()
    waiting_reminder = State()
