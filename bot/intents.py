def detect_intent(text):
    text = text.lower()

    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"

    elif any(word in text for word in ["help", "support"]):
        return "help"

    elif any(word in text for word in ["python", "ai", "machine learning"]):
        return "knowledge"

    else:
        return "unknown"