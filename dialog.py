def generate_reply(message):
    text = message['text'].lower()
    
    if "посмотреть" in text:
        return "Посмотреть можно по договоренности."
    elif "животные" in text or "дети" in text:
        return "Вопрос индивидуальный, обсудим дополнительно."
    elif "реально" in text or "квартира" in text:
        return "Да, квартира реальная."
    else:
        return "Спасибо за сообщение! Я уточню детали и свяжусь с вами."
