
from studybuddy.kb import build_index, get_retriever

# Build or reuse the existing vector database
build_index()

# Five questions for semantic search
questions = [
    "How are large language models trained?",
    "What are embeddings and how do they work?",
    "What is the purpose of a vector database?",
    "How does semantic search find relevant information?",
    "What is the role of a retriever in a RAG system?"
]

# Create retriever
retriever = get_retriever(k=3)

# Test each question
for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = retriever.invoke(question)

    for i, doc in enumerate(results, start=1):
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")

        if page is not None:
            page = page + 1

        print(f"\nResult {i}")
        print("Source:", source)
        print("Page:", page if page is not None else "N/A")
        print("Content:", doc.page_content[:300])
