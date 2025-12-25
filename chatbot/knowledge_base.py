import json

def load_study_data():
    with open("data/study_data.json", "r") as f:
        return json.load(f)

def load_quiz_data():
    with open("data/quiz_data.json", "r") as f:
        return json.load(f)
