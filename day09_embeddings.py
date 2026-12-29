
import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings

# Load local embedding model
print("Loading Hugging Face embedding model...")

emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Six sentences: three related to AI and three unrelated
sentences = [
    "Artificial intelligence helps computers learn from data.",
    "Machine learning allows systems to improve through experience.",
    "Deep learning uses neural networks to solve complex problems.",
    "I love playing cricket on weekends.",
    "The weather is sunny and warm today.",
    "Cooking pasta is easy and enjoyable."
]

# Generate embeddings
vectors = emb.embed_documents(sentences)

print("\nEmbedding generated!")
print("Number of sentences:", len(vectors))
print("Embedding dimensions:", len(vectors[0]))

# Calculate cosine similarity
def cosine(x, y):
    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )

# Compare every unique pair
print("\nCosine Similarity Results\n")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        score = cosine(vectors[i], vectors[j])

        print(f"Sentence {i + 1} vs Sentence {j + 1}: {score:.4f}")
        print(f"  A: {sentences[i]}")
        print(f"  B: {sentences[j]}")
        print()
