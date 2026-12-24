\# Day 4 - Prompt Templates and Chains



\## Objective

Learn LangChain prompt templates and build reusable LLM chains using LCEL.



\## Concepts Learned

\- ChatPromptTemplate

\- LCEL pipe operator (|)

\- StrOutputParser

\- Prompt chaining

\- Workflow vs Agent

\- Batch execution using .batch()



\## Project: StudyBuddy



\### Explain Chain

Created an explain\_chain that explains AI and computer science topics based on the learner's level:

\- School

\- College

\- Professional



\### Study Chain

Created a study\_chain that:

1\. Explains a topic.

2\. Generates exactly 3 revision points.



\### Batch Experiment

Used .batch() to process multiple topics:

\- LLM Tokens and Tokenization

\- LLM Temperature and Randomness

\- LLM Context Window



\## Result

Successfully executed both chains using Groq and tested batch processing.



\## Key Takeaway

LangChain prompt templates and LCEL make it easier to build reusable and structured LLM workflows.



