\# Day 5 - Structured Output with Pydantic



\## What I Learned

\- Structured output helps LLMs return data in a predefined format.

\- Pydantic validates data using Python models.

\- Flashcards and quiz questions can be generated as structured objects.

\- Validation helps ensure quiz questions have exactly four options and a valid correct answer index.



\## What I Built

\- Created `studybuddy/schemas.py`

\- Defined FlashcardSet and QuizSet schemas.

\- Added `make\\\_flashcards(topic)` and `make\\\_quiz(topic)` in chains.py.

\- Built a terminal-based flashcard and quiz application.

\- Displayed quiz questions, checked answers, and calculated the final score.



\## Testing

\- Topic: Python basics

\- Flashcards generated: 5

\- Quiz questions: 3

\- Final score: 3/3



\## Model Mistake

The model generated multiple-choice questions, and I checked that the correct answer index matched the correct option.



\## Key Takeaway

Structured output makes LLM responses easier to validate, process, and use in real applications.

