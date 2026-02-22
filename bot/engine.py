from .intents import detect_intent
from .knowledge import get_knowledge_response
from .logger import log_conversation
from .stats import update_stats

class ChatEngine:

    def get_response(self, user_input):
        intent = detect_intent(user_input)

        if intent == "knowledge":
            response = get_knowledge_response(user_input)
        elif intent == "greeting":
            response = "Hello! How can I help you?"
        elif intent == "help":
            response = "You can ask me about Python, AI, or basic questions."
        else:
            response = "Sorry, I didn't understand that."

        log_conversation(user_input, response)
        update_stats(intent)

        return response