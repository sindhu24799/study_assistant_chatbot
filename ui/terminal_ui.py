from chatbot.logic import study_bot

def start_chat():
    print("📚 Study Assistant Chatbot (type 'exit' to stop)")

    while True:
        user = input("You: ")
        if user.lower() == "exit":
            print("👋 Goodbye!")
            break
        print("Bot:", study_bot(user))
