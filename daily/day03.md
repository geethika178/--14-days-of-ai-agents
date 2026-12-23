# Day 3 – Open and Closed Models

**Date:** 23 December 2026

## 1. What I Learned
- Difference between open-weight and closed models.
- Local inference using Ollama.
- Cloud inference using Groq.
- Model switching using LangChain.
- Importance of comparing quality, speed, cost, and context window.

## 2. Models Compared

| Model | Provider | Type |
|---|---|---|
| GPT-OSS 120B | Groq | Cloud |
| GPT-OSS 20B | Groq | Cloud |
| Llama 3.2 | Ollama | Local |

## 3. Performance Comparison

| Model | Prompt | Response Time | Quality (1–5) |
|---|---|---|---|
| Groq Large | Generative AI | | |
| Groq Small | Generative AI | | |
| Ollama | Generative AI | | |
| Groq Large | Python loops | | |
| Groq Small | Python loops | | |
| Ollama | Python loops | | |
| Groq Large | AI agent | | |
| Groq Small | AI agent | | |
| Ollama | AI agent | | |

## 4. StudyBuddy Model Selection

Selected model:

Reason:

## 5. Project Implementation

Implemented `get_llm()` to switch between Groq and Ollama using the `LLM_PROVIDER` environment variable.

## 6. Conclusion

Today I learned how to run local and cloud LLMs, compare their performance, and integrate multiple providers into a LangChain application.
