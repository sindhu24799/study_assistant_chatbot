from chatbot.knowledge_base import load_quiz_data

def start_quiz(subject):
    quiz_data = load_quiz_data()

    if subject not in quiz_data:
        return "❌ No quiz available for this subject."

    score = 0
    for q in quiz_data[subject]:
        ans = input(q["question"] + " ").lower()
        if q["answer"] in ans:
            print("✅ Correct")
            score += 1
        else:
            print("❌ Wrong. Answer:", q["answer"])

    print("🎯 Your Score:", score)
