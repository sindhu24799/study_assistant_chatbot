from chatbot.knowledge_base import load_study_data
from chatbot.quiz import start_quiz
from chatbot.notes import save_note

study_data = load_study_data()

def study_bot(user_input):
    user_input = user_input.lower()

    if "save note" in user_input:
        note = user_input.replace("save note", "")
        return save_note(note)

    if "quiz" in user_input:
        subject = input("Enter subject (python/java/nodejs): ").lower()
        start_quiz(subject)
        return "📘 Quiz finished."

    for subject in study_data:
        if subject in user_input:
            if "definition" in user_input:
                return study_data[subject]["definition"]
            elif "feature" in user_input:
                return ", ".join(study_data[subject]["features"])
            elif "use" in user_input:
                return ", ".join(study_data[subject]["uses"])
            elif "example" in user_input:
                return study_data[subject]["example"]
            else:
                return "What do you want about? (definition / features / uses / example)"

    if "study tip" in user_input:
        return "📌 Study 45 minutes, break 10 minutes."

    return "🤔 I am still learning. Try asking differently."
