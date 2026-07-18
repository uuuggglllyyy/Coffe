import asyncio
import os
import requests
from datetime import datetime, timedelta
from telegram import Bot, Update
from telegram.ext import Application, CommandHandler, ContextTypes
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv('TG_BOT_TOKEN')
CHAT_ID = os.getenv('TG_CHAT_ID')
BACKEND_URL = 'http://backend:8000/api/orders/'

# Храним время последней проверки
last_check_time = datetime.now() - timedelta(hours=1)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        '☕ Привет! Я бот для уведомлений о новых заявках в кофейне "Аромат".\n\n'
        'Я автоматически оповещаю менеджеров о новых заявках. Пока просто работаю в фоне. 😊'
    )


async def check_new_orders():
    """Проверка новых заявок (запускается раз в минуту)"""
    global last_check_time

    try:
        response = requests.get(BACKEND_URL, timeout=10)
        if response.status_code == 200:
            orders = response.json()
            new_orders = [o for o in orders if o.get('created_at')]

            # Фильтруем заявки после последней проверки
            for order in new_orders:
                created_at = datetime.fromisoformat(order['created_at'].replace('Z', '+00:00'))
                if created_at > last_check_time and not order.get('completed', False):
                    await send_order_notification(order)

            last_check_time = datetime.now()
    except Exception as e:
        print(f"Error checking orders: {e}")


async def send_order_notification(order):
    """Отправка уведомления о новой заявке"""
    try:
        bot = Bot(token=BOT_TOKEN)
        message = (
            f"🆕 НОВАЯ ЗАЯВКА!\n\n"
            f"👤 Имя: {order['name']}\n"
            f"📱 Телефон: {order['phone']}\n"
            f"📅 Дата события: {order['event_date']}\n"
            f"👥 Количество персон: {order['persons']}\n"
            f"📝 Пожелания: {order.get('comment', 'Нет')}\n"
            f"🕐 Создано: {order['created_at']}"
        )

        await bot.send_message(chat_id=CHAT_ID, text=message)
        print(f"✅ Notification sent for order #{order['id']}")
    except Exception as e:
        print(f"Error sending Telegram message: {e}")


async def check_loop():
    """Цикл проверки новых заявок"""
    while True:
        await check_new_orders()
        await asyncio.sleep(30)  # Проверка каждые 30 секунд


def main():
    """Запуск бота"""
    application = Application.builder().token(BOT_TOKEN).build()

    # Команды
    application.add_handler(CommandHandler("start", start))

    # Запускаем фоновую проверку
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    # Запускаем проверку в фоне
    asyncio.create_task(check_loop())

    print("🤖 Telegram bot started!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()