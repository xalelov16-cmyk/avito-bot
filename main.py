import time
from avito_api import get_new_messages, send_message
from dialog import generate_reply

print("Bot started, listening for new messages...")

while True:
    try:
        messages = get_new_messages()
        for msg in messages:
            reply = generate_reply(msg)
            send_message(msg['chat_id'], reply)
    except Exception as e:
        print("Error:", e)
    time.sleep(15)  # проверяем каждые 15 секунд

