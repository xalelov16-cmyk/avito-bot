import re

PHONE_REGEX = r"(\+7|8)[0-9]{10}"

def extract_phone(text: str):
    match = re.search(PHONE_REGEX, text)
    return match.group(0) if match else None


def generate_reply(user_text: str):
    text = user_text.lower()

    if "реальная" in text:
        return "Да, квартира реальная 😊 Объявление актуальное, фотографии соответствуют."

    if "посмотреть" in text:
        return "Посмотреть квартиру можно по предварительной договоренности 😊 Подскажите, когда вам удобно?"

    if "животн" in text or "дет" in text:
        return "Этот вопрос обсуждается индивидуально 🙂 Уточните, пожалуйста, кто будет проживать?"

    return "Спасибо за сообщение 😊 Подскажите, пожалуйста, на какой срок рассматриваете аренду?"
