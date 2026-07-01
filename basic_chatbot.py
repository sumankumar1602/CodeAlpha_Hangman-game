"""
Basic Chatbot
A simple rule-based chatbot that responds to predefined user inputs
using if-elif logic.

Key Concepts Used: if-elif, functions, loops, input/output.
"""

# Predefined responses mapped to keywords/phrases the bot understands
RESPONSES = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! Nice to see you.",
    "hey": "Hey! What's up?",
    "how are you": "I'm fine, thanks! How about you?",
    "what is your name": "I'm a simple rule-based chatbot!",
    "who made you": "I was built as a Python task automation project.",
    "help": "You can say things like: hello, how are you, your name, or bye.",
    "thank you": "You're welcome!",
    "thanks": "You're welcome!",
}

EXIT_COMMANDS = ["bye", "exit", "quit", "goodbye"]


def get_response(user_input):
    """
    Determine the chatbot's response based on the user's input.
    Uses if-elif checks against known keywords/phrases.
    Returns a string reply.
    """
    text = user_input.lower().strip()

    # Remove simple trailing punctuation so "hello!" still matches "hello"
    text = text.rstrip("!?.")

    if text == "":
        return "Please say something so I can respond!"
    elif text in EXIT_COMMANDS:
        return "Goodbye! Have a great day."
    elif text in RESPONSES:
        return RESPONSES[text]
    elif "how are you" in text:
        return RESPONSES["how are you"]
    elif "name" in text:
        return RESPONSES["what is your name"]
    elif "hello" in text or "hi" in text or "hey" in text:
        return RESPONSES["hello"]
    else:
        return "Sorry, I don't understand that yet. Type 'help' to see what I can respond to."


def chat():
    """Main loop that runs the chatbot conversation."""
    print("Chatbot: Hello! I'm a basic rule-based chatbot.")
    print("Chatbot: Type 'bye' anytime to end our chat.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(f"Chatbot: {response}")

        if user_input.lower().strip().rstrip("!?.") in EXIT_COMMANDS:
            break


if __name__ == "__main__":
    chat()
