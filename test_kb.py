from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

docs = load_all("data")

chunks = split_docs(docs)

embeddings = get_embeddings()

vector = embeddings.embed_query(
    "What is artificial intelligence?"
)

print("\nKnowledge base test successful!")
print("Embedding dimensions:", len(vector))

print("\nFirst chunk preview:")
print(chunks[0].page_content[:300])