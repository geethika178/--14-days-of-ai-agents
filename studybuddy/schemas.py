
from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(
        description="A short study question"
    )
    answer: str = Field(
        description="A correct one-line answer"
    )


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str = Field(
        description="A multiple-choice question"
    )
    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four answer options"
    )
    correct_index: int = Field(
        ge=0,
        le=3,
        description="Index of correct answer from 0 to 3"
    )


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]
