from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm


# StudyBuddy's personality and rules
SYSTEM_MESSAGE = SystemMessage(
    content="""
You are StudyBuddy, a friendly study assistant for beginners.

Your rules:
1. Explain concepts in simple, easy-to-understand language.
2. Encourage learners and motivate them.
3. Give clear examples when explaining concepts.
4. Do not make learners feel bad for mistakes.
5. At the end of explanations, ask one question
   to check the learner's understanding.
6. Help with studying, programming, and exam preparation.
"""
)


def chat(history, user_text):
    """Send a message with conversation history and return reply + updated history."""

    # Add the system message if history is empty
    if not history:
        history = [SYSTEM_MESSAGE]

    # Add the user's latest message
    history.append(HumanMessage(content=user_text))

    # Get the LLM
    llm = get_llm()

    # Send the complete conversation to the model
    reply = llm.invoke(history)

    # Save the AI reply in the conversation
    history.append(reply)

    # Keep the system message and only the last 4 messages
    history = [history[0]] + history[-10:]

    return reply.content, history