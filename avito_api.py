import os
import requests

AVITO_TOKEN = os.environ.get("AVITO_ACCESS_TOKEN")

def get_new_messages():
    """
    Получает новые сообщения с Авито.
    Нужно указать правильный URL API Avito.
    """
    url = "https://api.avito.ru/messages/v1"  # Проверь URL в документации Avito
    headers = {"Authorization": f"Bearer {AVITO_TOKEN}"}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json().get("messages", [])
        else:
            print("Failed to get messages:", response.status_code, response.text)
            return []
    except Exception as e:
        print("Error fetching messages:", e)
        return []

def send_message(chat_id, text):
    """
    Отправка сообщения через Avito API.
    """
    url = f"https://api.avito.ru/messages/v1/{chat_id}/send"  # Пример URL
    headers = {"Authorization": f"Bearer {AVITO_TOKEN}"}
    payload = {"text": text}
    try:
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            print(f"Sent message to {chat_id}")
        else:
            print(f"Failed to send message to {chat_id}: {response.status_code}")
    except Exception as e:
        print(f"Error sending message to {chat_id}: {e}")
