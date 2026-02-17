import requests
import os

def send_message(chat_id: str, text: str):
    token = os.getenv("AVITO_ACCESS_TOKEN")

    url = f"https://api.avito.ru/messenger/v1/accounts/self/chats/{chat_id}/messages"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    requests.post(url, headers=headers, json={
        "type": "text",
        "text": text
    })
