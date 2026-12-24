

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm


# Initialize the LLM and output parser
llm = get_llm()
parser = StrOutputParser()


# STEP 1: Explain Prompt Template
# Explains AI and computer science topics based on learner level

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


# STEP 2: Explain Chain
# Prompt -> LLM -> Plain Text

explain_chain = explain_prompt | llm | parser


# STEP 3: Revision Prompt Template
# Converts the explanation into exactly 3 revision points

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


# STEP 4: Transform Explanation
# Converts the output string into a dictionary for the next prompt

prepare_revision_input = RunnableLambda(
    lambda text: {"text": text}
)


# STEP 5: Study Chain
# Explain Chain -> Input Transformation -> Revision Prompt -> LLM -> Parser

study_chain = (
    explain_chain
    | prepare_revision_input
    | revision_prompt
    | llm
    | parser
)


# STEP 6: Test the Chains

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
