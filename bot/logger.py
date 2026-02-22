def log_conversation(user_input, response):
    with open("chat_log.txt", "a") as file:
        file.write(f"You: {user_input}\n")
        file.write(f"Bot: {response}\n")
        file.write("-" * 30 + "\n")