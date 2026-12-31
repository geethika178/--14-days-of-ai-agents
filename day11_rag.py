
from studybuddy.rag import ask_my_notes


questions = [
    "What is LangChain?",
    "What does RAG combine?",
    "How does RAG help a language model?",
    "What information does a RAG system retrieve?",
    "Why should AI-generated answers be verified?",
    "Who invented Python?",
    "What is the population of Mars?"
]


for question in questions:

    print("\n" + "=" * 60)

    print("QUESTION:", question)

    answer, sources = ask_my_notes(question)

    print("\nANSWER:")
    print(answer)

    print("\nSOURCES:")

    for source in sources:

        print(
            f"File: {source['file']} | "
            f"Page: {source['page']}"
        )
