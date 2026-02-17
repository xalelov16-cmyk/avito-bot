import time
from avito_api import get_new_messages, send_message
from dialog import generate_reply
from telegram_notify import notify_telegram

print("Bot started, listening for new messages...")

while True:
    try:
        messages = get_new_messages()
        for msg in messages:
            chat_id = msg['chat_id']
            text = msg['text']
            
            # Создаём ответ
            reply = generate_reply(msg)
            
            # Отправляем ответ на Авито
            send_message(chat_id, reply)
            
            # Отправляем уведомление в Telegram
            notify_telegram(f"New message from {chat_id}: {text}\nReply sent: {reply}")
            
    except Exception as e:
        print("Error in main loop:", e)
    
    time.sleep(15)  # проверяем новые сообщения каждые 15 секунд
