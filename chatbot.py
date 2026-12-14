def get_response(user_input):
    text = user_input.lower().strip()

    if text in {"bye","exit", "quit"} or text.startswith("bye"):
        return "goodbye!", True

    if "hello" in text or text== "hi" or text.startswith("hi"):
        return "Hello! How can I help you ?",False

    if "how are you" in text:
        return "I am fine . How can I help you ?", False

    if "what is your name" in text or "your name" in text:
        return "I am a simple chatbot. ", False

    return "Sorry, I do not understand. ", False

print("Simple AI Chatbot (type 'bye' to exit).")

while True:

    user_input = input("You: ")
    response, should_exist = get_response(user_input)
    print("Bot:", response)
    if should_exist:
        break
