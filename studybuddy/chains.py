
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from studybuddy.schemas import FlashcardSet, QuizSet
from studybuddy.llm import get_llm


# Initialize the LLM and output parser
llm = get_llm()
parser = StrOutputParser()


# ----------------------------------
# STEP 1: Explain Prompt Template
# ----------------------------------

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert AI and computer science teacher. "
        "Explain topics to a {level} learner in under 120 words. "
        "Use simple language, accurate concepts, and examples. "
        "Focus on the requested subject and avoid unrelated meanings."
    ),
    (
        "human",
        "Explain the following AI or computer science topic: {topic}."
    ),
])


# ----------------------------------
# STEP 2: Explain Chain
# ----------------------------------

explain_chain = explain_prompt | llm | parser


# ----------------------------------
# STEP 3: Revision Prompt Template
# ----------------------------------

revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an AI study assistant. "
        "Create exactly 3 concise, accurate revision bullet points. "
        "Focus on important concepts, definitions, and key facts. "
        "Do not add information that is not supported by the explanation."
    ),
    (
        "human",
        "Create revision notes from this explanation:\n\n{text}"
    ),
])


# ----------------------------------
# STEP 4: Transform Explanation
# ----------------------------------

prepare_revision_input = RunnableLambda(
    lambda text: {"text": text}
)


# ----------------------------------
# STEP 5: Study Chain
# ----------------------------------

study_chain = (
    explain_chain
    | prepare_revision_input
    | revision_prompt
    | llm
    | parser
)


# ----------------------------------
# STEP 6: Test the Chains
# ----------------------------------

if __name__ == "__main__":

    # Test Explain Chain
    print("\n--- EXPLAIN CHAIN ---")

    explanation = explain_chain.invoke({
        "level": "college",
        "topic": "Embeddings in Large Language Models"
    })

    print(explanation)

    # Test Study Chain
    print("\n--- STUDY CHAIN ---")

    revision = study_chain.invoke({
        "level": "college",
        "topic": "Embeddings in Large Language Models"
    })

    print(revision)

    # Test Batch Processing
    print("\n--- BATCH EXECUTION ---")

    topics = [
        {
            "level": "college",
            "topic": "LLM Tokens and Tokenization"
        },
        {
            "level": "college",
            "topic": "LLM Temperature and Randomness"
        },
        {
            "level": "college",
            "topic": "LLM Context Window"
        },
    ]

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):
        print(f"\nTopic: {topic['topic']}")
        print(result)
        print("-" * 50)


# ----------------------------------
# STEP 7: Generate Flashcards
# ----------------------------------

def make_flashcards(topic: str):
    llm = get_llm()

    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Generate exactly 5 beginner flashcards about {topic}. "
        "Each flashcard must contain a question and a correct answer."
    )

    if len(result.cards) != 5:
        raise ValueError("Expected exactly 5 flashcards")

    return result


# ----------------------------------
# STEP 8: Generate Quiz
# ----------------------------------

def make_quiz(topic: str):
    llm = get_llm()

    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"Generate exactly 3 multiple-choice questions about {topic}. "
        "Each question must have exactly 4 options. "
        "correct_index must be between 0 and 3 and point to the "
        "correct answer."
    )

    if len(result.questions) != 3:
        raise ValueError("Expected exactly 3 quiz questions")

    for question in result.questions:
        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index")

    return result


# ----------------------------------
# DAY 8: DOCUMENT SUMMARISATION
# ----------------------------------

summarise_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an AI study assistant. "
        "Summarise the provided study material clearly and accurately. "
        "Use simple language suitable for college students. "
        "Include the main ideas, important concepts, and key facts. "
        "Use headings and bullet points where useful. "
        "Do not add information that is not present in the document."
    ),
    (
        "human",
        "Summarise the following study material:\n\n{text}"
    ),
])


# ----------------------------------
# STEP 9: Summarisation Chain
# Prompt -> LLM -> Plain Text
# ----------------------------------

summarise_chain = summarise_prompt | llm | parser
