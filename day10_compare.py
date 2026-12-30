
from studybuddy.kb import build_index, get_retriever

# Build or reuse the existing vector database
build_index()

question = "What is Retrieval-Augmented Generation (RAG)?"

# Compare k=2
print("\n========== SIMILARITY SEARCH k=2 ==========")

retriever_2 = get_retriever(k=2, search_type="similarity")
results_2 = retriever_2.invoke(question)

for i, doc in enumerate(results_2, start=1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page", "N/A"))
    print("Content:", doc.page_content[:250])


# Compare k=6
print("\n========== SIMILARITY SEARCH k=6 ==========")

retriever_6 = get_retriever(k=6, search_type="similarity")
results_6 = retriever_6.invoke(question)

for i, doc in enumerate(results_6, start=1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page", "N/A"))
    print("Content:", doc.page_content[:250])


# Compare MMR
print("\n========== MMR SEARCH k=4 ==========")

retriever_mmr = get_retriever(k=4, search_type="mmr")
results_mmr = retriever_mmr.invoke(question)

for i, doc in enumerate(results_mmr, start=1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page", "N/A"))
    print("Content:", doc.page_content[:250])
