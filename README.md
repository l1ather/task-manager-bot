# Task Manager Telegram Bot

[![Python](https://img.shields.io/badge/python-3.11-blue)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/aiogram-3.3.1-green)](https://docs.aiogram.dev/en/latest/)

Task Manager Telegram Bot — это бот для управления задачами с категориями, дедлайнами и напоминаниями. Проект демонстрирует навыки работы с Telegram Bot API, асинхронным Python и базой данных SQLite.

---

## 📌 Функционал

- Создание, редактирование и удаление задач  
- Категории задач  
- Дедлайны и напоминания  
- Inline‑меню и кнопки для удобного взаимодействия  
- Многоступенчатые диалоги с использованием FSM (Finite State Machine)  

---

## 🛠 Технологии

- Python 3.11  
- [aiogram 3](https://docs.aiogram.dev/en/latest/) — Telegram Bot API  
- SQLite — простая база данных для хранения задач  
- python-dotenv — безопасная работа с токенами и конфигурацией  

---

## 🚀 Установка и запуск

1. Клонируйте репозиторий

```bash
git clone https://github.com/l1ather/task-manager-bot.git
cd "task-manager-bot"

2. Создайте виртуальное окружение и активируйте его

Windows PowerShell:

python -m venv .venv
.\.venv\Scripts\Activate.ps1

Linux/macOS:

python -m venv .venv
source .venv/bin/activate

3. Установите зависимости

pip install -r requirements.txt

4. Создайте файл .env в корне проекта и добавьте токен вашего бота:

BOT_TOKEN=ВАШ_ТОКЕН

Токен получаем у BotFather (https://t.me/BotFather) в Telegram.

5. Запустите бота

python bot.py

📂 Структура проекта

TaskManager Bot/
│   bot.py          # Основной файл запуска бота
│   .env            # Файл с токеном (не добавляется в Git)
│   .gitignore      # Игнорируем лишние файлы
│   requirements.txt
└── app/
     init.py
     config.py     # Конфигурации
     database.py   # Работа с SQLite
     handlers.py   # Хендлеры для команд
     states.py     # Состояния FSM
     keyboards.py  # Inline клавиатуры

🧪 Тестирование (опционально)

Если добавишь тесты в будущем:

pip install pytest
pytest


⚠️ Важно
 • .env и .venv не загружаются в репозиторий
 • Не выкладывайте токен в публичный доступ

⸻

📈 План на будущее
 • Добавить тесты для хендлеров и базы данных
 • Docker-контейнер для удобного запуска
 • Возможность многопользовательской работы
 • Автоматические напоминания через scheduler

⸻

📞 Контакты
 • GitHub: https://github.com/l1ather
 • Telegram: @justmacrox