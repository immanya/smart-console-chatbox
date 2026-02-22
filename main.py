from bot.engine import ChatEngine

def main():
    bot = ChatEngine()
    print("🤖 Smart Console Bot Started!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Bot: Goodbye 👋")
            break

        response = bot.get_response(user_input)
        print("Bot:", response)

if __name__ == "__main__":
    main()