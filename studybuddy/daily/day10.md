
# Day 10 – Vector Stores and Retrievers

## What I Learned

- Vector stores store document chunks and their embeddings.
- Chroma is a local vector database.
- Semantic search finds information based on meaning rather than exact keywords.
- Retrievers return relevant chunks for a given question.
- The k parameter controls the number of retrieved chunks.
- MMR (Maximum Marginal Relevance) aims to improve diversity while maintaining relevance.

## Implementation

- Used Hugging Face sentence-transformer embeddings.
- Created a Chroma vector database.
- Implemented build_index() to avoid duplicate indexing.
- Implemented get_retriever() for semantic search.
- Tested five questions and retrieved document sources and page numbers.

## Experiment

Question: What is Retrieval-Augmented Generation (RAG)?

### Similarity Search k=2
Retrieved the RAG explanation from data/ai_notes.txt and an unrelated chunk from llm_notes.pdf.

### Similarity Search k=6
Retrieved the RAG explanation and five additional chunks. Some were unrelated to the question.

### MMR k=4
Retrieved the RAG explanation and more varied chunks, but some results were unrelated.

## Conclusion

Increasing k provides more context but may introduce irrelevant information. MMR tries to reduce repetitive results and improve diversity.

Today I built a local semantic search system using Chroma and LangChain for StudyBuddy.
