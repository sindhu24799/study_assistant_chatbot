def save_note(note):
    with open("data/user_notes.txt", "a") as f:
        f.write(note + "\n")
    return "📝 Note saved successfully!"
