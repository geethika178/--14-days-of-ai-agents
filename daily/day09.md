# Day 9 – Text Splitting and Embeddings

**Date:** 29 December 2026  
**Challenge:** 14 Days of AI Agents

## What I Learned
- Why large documents are split into smaller chunks for retrieval.
- How `RecursiveCharacterTextSplitter` splits text into manageable sections.
- How chunk overlap helps preserve context between chunks.
- How embeddings convert text into numerical vectors.
- How cosine similarity measures semantic similarity.
- How Hugging Face embedding models can run locally.

## Chunk Size Experiment

| Chunk Size | Overlap | Number of Chunks |
|---|---:|---:|
| 300 | 50 | 870 |
| 1000 | 200 | 120 |
| 2000 | 200 | 60 |

**Chosen configuration:** 1000 characters with 200 overlap.

**Reason:** It balances context preservation, chunk size, and retrieval efficiency.

## Embedding Experiment

**Model:** `sentence-transformers/all-MiniLM-L6-v2`  
**Embedding dimensions:** 384

| Sentence Pair | Cosine Similarity |
|---|---:|
| AI and Machine Learning | 0.6057 |
| AI and Deep Learning | 0.5199 |
| Machine Learning and Deep Learning | 0.4509 |
| AI and Cricket | 0.0735 |
| AI and Weather | -0.0275 |
| Deep Learning and Weather | -0.0438 |

## Key Observation

Related AI concepts produced higher cosine similarity scores than unrelated sentences. This shows how embeddings can help a retrieval system find information based on meaning instead of exact keyword matches.

## Project Progress
Created `studybuddy/kb.py` containing:
- `split_docs(docs)`
- `get_embeddings()`

These functions will support StudyBuddy's document retrieval and knowledge base.

## Tools Used
Python, LangChain, Hugging Face Sentence Transformers, NumPy
