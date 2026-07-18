# ☕ Кофейня "Аромат" — Система бронирования столиков

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.2-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Современное веб-приложение для кофейни с функцией онлайн-бронирования столиков. Клиенты могут оставить заявку, а менеджеры получают мгновенные уведомления в Telegram. Проект разработан с учетом работы в условиях ограниченного доступа к Telegram API (РФ).

## 📋 Оглавление

- [Ключевые возможности](#-ключевые-возможности)
- [Технологии](#-технологии)
- [Структура проекта](#-структура-проекта)
- [Требования](#-требования)
- [Быстрый старт](#-быстрый-старт)
- [Настройка Telegram](#-настройка-telegram)
- [Использование](#-использование)
- [API Эндпоинты](#-api-эндпоинты)
- [Устранение неполадок](#-устранение-неполадок)
- [Лицензия](#-лицензия)

## ✨ Ключевые возможности

- **Онлайн-бронирование**: Форма с валидацией и AJAX-отправкой без перезагрузки страницы.
- **Мгновенные уведомления**: Менеджер получает сообщение в Telegram о каждой новой заявке.
- **Панель администратора**: Удобное управление заявками с фильтрацией по дате и статусу.
- **Защита от дублей**: Исключает повторную отправку одной заявки в течение 5 минут.
- **REST API**: Полноценный API эндпоинт для интеграции с внешними системами.
- **Адаптивный дизайн**: Корректно отображается на любых устройствах.

## 🛠 Технологии

**Бэкенд:**
- [Django 4.2](https://www.djangoproject.com/) — основной фреймворк
- [Django REST Framework](https://www.django-rest-framework.org/) — создание API
- [SQLite](https://www.sqlite.org/) — встроенная БД (по умолчанию)
- [aiogram 3.x](https://docs.aiogram.dev/) — отправка уведомлений в Telegram

**Фронтенд:**
- [Bootstrap 5](https://getbootstrap.com/) — адаптивная верстка
- Vanilla JavaScript — работа с формой и модальными окнами

**Инфраструктура:**
- [python-dotenv](https://github.com/theskumar/python-dotenv) — управление переменными окружения
- [aiohttp-socks](https://github.com/romasku/aiohttp-socks) — поддержка SOCKS5 прокси

## 📁 Структура проекта
coffee_shop/
├── backend/ # Django проект
│ ├── coffee_shop/ # Настройки проекта
│ │ ├── settings.py
│ │ └── urls.py
│ ├── orders/ # Приложение "Заявки"
│ │ ├── models.py
│ │ ├── views.py
│ │ ├── admin.py
│ │ ├── serializers.py
│ │ └── urls.py
│ ├── templates/
│ │ └── index.html # Главная страница
│ ├── manage.py
│ └── requirements.txt # Зависимости
├── .env.example # Шаблон переменных окружения
└── README.md


## 📋 Требования

- Python 3.11 или выше
- pip (менеджер пакетов Python)
- Git (для клонирования репозитория)
- Telegram аккаунт (для настройки бота)

## 🚀 Быстрый старт

### Шаг 1: Клонируйте репозиторий

```bash
git clone https://github.com/ваш_username/coffee_shop.git
cd coffee_shop

# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

cd backend
pip install -r requirements.txt

cp .env.example .env

DJANGO_SECRET_KEY=django-insecure-key-for-dev-only
TG_BOT_TOKEN=ваш_токен_от_BotFather
TG_CHAT_ID=ваш_telegram_id
python manage.py runserver

Теперь приложение доступно по адресу: http://127.0.0.1:8000

Или одной командой (после настройки .env):

bash
cd backend && pip install -r requirements.txt && python manage.py migrate && python manage.py runserver
📱 Настройка Telegram
Шаг 1: Создайте бота
Откройте Telegram и найдите @BotFather

Отправьте команду /newbot

Придумайте имя и username бота (username должен заканчиваться на _bot)

Скопируйте полученный токен (например: 1234567890:ABCdefGHIjklMNOpqrsTUVwxyz)

Шаг 2: Получите ваш Telegram ID
Найдите @userinfobot

Отправьте ему любое сообщение

Бот вернет ваш ID (число)

Шаг 3: Вставьте данные в .env
Откройте файл .env и добавьте:

env
TG_BOT_TOKEN=ваш_токен
TG_CHAT_ID=ваш_id
Шаг 4: Настройка прокси (для РФ)
В файле orders/views.py найдите функцию send_telegram_notification и замените в ней настройки прокси.

Используйте публичный SOCKS5 прокси из списка tgproxy.me:

python
proxy_url = "socks5://telegram:telegram@sqxqp.tgproxy.me:1080"
🧑‍💻 Использование
Как клиент
Откройте главную страницу

Заполните форму бронирования

Нажмите "Отправить заявку"

Увидите модальное окно с подтверждением "Спасибо! Мы перезвоним вам в течение 15 минут"

Как менеджер
Зайдите в админку: /admin

Вы увидите список заявок в формате: "Заявка №1 | Иван | 2026-07-18"

Используйте фильтры по дате и статусу

Отмечайте заявки галочкой "Выполнено"

Новые заявки приходят в Telegram с текстом:

text
🆕 НОВАЯ ЗАЯВКА!
👤 Имя: Иван
📱 Телефон: +7 912 286 84 08
📅 Дата события: 2026-07-23
👥 Количество персон: 3
📝 Пожелания: Угловой столик
🕐 Создано: 2026-07-18 20:44:40
🌐 API Эндпоинты
Метод	URL	Описание
GET	/api/orders/	Получить список всех заявок
POST	/api/orders/	Создать новую заявку
Пример POST запроса:

json
{
  "name": "Иван",
  "phone": "+7 912 286 84 08",
  "event_date": "2026-07-23",
  "persons": 3,
  "comment": "Угловой столик"
}
Пример ответа:

json
{
  "id": 1,
  "name": "Иван",
  "phone": "+7 912 286 84 08",
  "event_date": "2026-07-23",
  "persons": 3,
  "comment": "Угловой столик",
  "completed": false,
  "created_at": "2026-07-18T20:44:40.838574+03:00"
}
🔧 Устранение неполадок
Ошибка: "no such table: orders_order"
bash
python manage.py makemigrations
python manage.py migrate
Не приходят уведомления в Telegram
Проверьте .env — правильные ли токен и ID

Проверьте прокси — обновите адрес в views.py

Проверьте логи — ошибки выводятся в консоль

Ошибка "Connection to api.telegram.org timed out"
Используйте SOCKS5 прокси (инструкция выше). Актуальные адреса: tgproxy.me

📄 Лицензия
MIT License. Свободно используйте, модифицируйте и распространяйте.

🙏 Благодарности
BotFather — за создание ботов

Bootstrap — за отличный CSS-фреймворк

tgproxy.me — за публичные прокси для Telegram
