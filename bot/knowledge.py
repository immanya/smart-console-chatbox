def get_knowledge_response(text):
    text = text.lower()

    if "python" in text:
        return "Python is a high-level programming language."

    elif "ai" in text:
        return "AI stands for Artificial Intelligence."

    elif "machine learning" in text:
        return "Machine Learning is a subset of AI."

    else:
        return "I have limited knowledge about that topic."