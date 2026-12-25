
from studybuddy.chains import make_flashcards, make_quiz


def main():
    topic = input("Enter a topic to study: ")

    # Generate flashcards
    print("\n===== FLASHCARDS =====")

    cards = make_flashcards(topic)

    for i, card in enumerate(cards.cards, start=1):
        print(f"\nCard {i}")
        print("Q:", card.question)
        print("A:", card.answer)

    # Generate quiz
    print("\n===== QUIZ =====")

    quiz = make_quiz(topic)
    score = 0

    for i, question in enumerate(quiz.questions, start=1):
        print(f"\nQ{i}: {question.question}")

        for index, option in enumerate(question.options):
            print(f"{index + 1}. {option}")

        answer = input("Choose option (1-4): ")

        if answer not in ["1", "2", "3", "4"]:
            print("Invalid input!")
            continue

        selected = int(answer) - 1

        if selected == question.correct_index:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")
            print(
                "Correct answer:",
                question.options[question.correct_index]
            )

    print("\n===== RESULT =====")
    print(f"Your score: {score}/{len(quiz.questions)}")


if __name__ == "__main__":
    main()
