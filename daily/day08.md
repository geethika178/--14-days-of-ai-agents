# Day 8 – Document Loading and Summarisation

## 🎯 Objective
Learn how to load documents such as PDF and TXT files and summarise their content using LangChain.

## 📚 Concepts Learned
- LangChain Documents and metadata
- PDF and text document loaders
- Stuff summarisation
- Map-Reduce summarisation
- Context window and token limits
- LLM-based document summarisation

## 🛠️ Hands-on Challenge
- Loaded a research paper PDF using PyPDFLoader.
- Loaded a TXT file using TextLoader.
- Loaded a Wikipedia page using WebBaseLoader.
- Printed document counts and metadata.
- Summarised web content using Stuff summarisation.
- Summarised PDF pages using Map-Reduce.

## 🚀 StudyBuddy Project
- Created `studybuddy/loaders.py` to load PDF and TXT files from the data folder.
- Added `summarise_chain` to `studybuddy/chains.py`.
- Created document loading and summarisation test files.
- Integrated a Summarise Notes feature into the Streamlit app.
- Preserved existing Chat, Explain and Flashcards features.

## 🧠 Key Learning
Stuff summarisation combines document content into one prompt, while Map-Reduce summarises smaller sections first and combines their summaries. Map-Reduce is useful for larger documents that exceed an LLM's context or token limits.

## 📂 Files Added or Updated
- `studybuddy/loaders.py`
- `studybuddy/chains.py`
- `app.py`
- `day08_challenge.py`
- `day08_map_reduce.py`
- `test_loaders.py`
- `test_summarise.py`
- `data/ai_notes.txt`
- `data/llm_notes.pdf`

## ✅ Outcome
StudyBuddy can now load notes and research documents and generate AI-powered summaries, making learning and revision easier.
