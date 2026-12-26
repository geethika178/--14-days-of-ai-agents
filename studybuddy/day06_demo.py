from studybuddy.chat import chat, SYSTEM_MESSAGE

def main():
    history = [SYSTEM_MESSAGE]

    print("StudyBuddy: Hi! I'm your friendly study assistant.")
    print("Type 'exit' to quit.\n")

    while True:
        user_text = input("You: ")

        if user_text.lower() in {"exit", "quit"}:
            print("StudyBuddy: Happy learning! See you next time.")
            break

        reply, history = chat(history, user_text)

        print(f"StudyBuddy: {reply}\n")


if __name__ == "__main__":
    main()