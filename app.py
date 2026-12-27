
import streamlit as st
from studybuddy.llm import get_llm


# ----------------------------------
# 1. Page configuration
# ----------------------------------

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)


# ----------------------------------
# 2. StudyBuddy persona
# ----------------------------------

SYSTEM = {
    "role": "system",
    "content": """
    You are StudyBuddy, a friendly AI study assistant.

    Your responsibilities:
    - Explain concepts in simple language.
    - Give real-world examples.
    - Help students understand difficult topics.
    - Answer clearly and accurately.
    - Use headings and bullet points when helpful.
    """
}


# ----------------------------------
# 3. Main UI
# ----------------------------------

st.title("📚 StudyBuddy")
st.subheader("Your Personal AI Study Assistant")

st.markdown(
    "Learn concepts, ask questions, and create flashcards with AI."
)

st.sidebar.title("🎯 Study Modes")

mode = st.sidebar.radio(
    "Choose a mode",
    ["Chat", "Explain", "Flashcards"]
)

st.sidebar.markdown("---")
st.sidebar.info(
    "StudyBuddy helps you learn using AI. "
    "Ask questions and explore topics."
)


# ----------------------------------
# 4. Initialize chat history
# ----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ----------------------------------
# 5. Chat Mode
# ----------------------------------

if mode == "Chat":

    st.header("💬 Chat with StudyBuddy")

    st.write("Ask any question about your studies.")

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask your question here..."):

        # Display user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate AI response
        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                try:
                    response = get_llm().invoke(
                        [SYSTEM] + st.session_state.messages
                    )

                    reply = response.content

                    st.markdown(reply)

                    # Save assistant response
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": reply
                        }
                    )

                except Exception as e:
                    st.error(f"Something went wrong: {e}")


# ----------------------------------
# 6. Explain Mode
# ----------------------------------

elif mode == "Explain":

    st.header("📖 Explain a Topic")

    st.write(
        "Enter any topic and StudyBuddy will explain it "
        "in simple language."
    )

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Python loops"
    )

    if st.button("Explain", type="primary"):

        if topic.strip():

            prompt = f"""
            You are StudyBuddy, a friendly AI teacher.

            Explain the following topic to a student
            using simple language.

            Include:

            1. Definition
            2. Simple explanation
            3. Real-world example
            4. Important points
            5. Short conclusion

            Topic: {topic}
            """

            with st.spinner("Preparing explanation..."):

                try:
                    response = get_llm().invoke(prompt)

                    st.markdown("## 📘 Explanation")

                    st.markdown(response.content)

                except Exception as e:
                    st.error(f"Error generating explanation: {e}")

        else:
            st.warning("Please enter a topic first.")


# ----------------------------------
# 7. Flashcards Mode
# ----------------------------------

elif mode == "Flashcards":

    st.header("🧠 AI Flashcard Generator")

    st.write(
        "Generate question-and-answer flashcards "
        "to practice and revise a topic."
    )

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Python basics"
    )

    number = st.slider(
        "Number of flashcards",
        min_value=3,
        max_value=10,
        value=5
    )

    if st.button("Generate Flashcards", type="primary"):

        if topic.strip():

            prompt = f"""
            You are StudyBuddy, an expert study assistant.

            Generate exactly {number} flashcards
            about the topic: {topic}

            Use this format for every card:

            CARD 1
            QUESTION: Write a clear question
            ANSWER: Write a short and accurate answer

            CARD 2
            QUESTION: Write a clear question
            ANSWER: Write a short and accurate answer

            Continue until all {number} cards are generated.

            Questions should test important concepts.
            Answers should be easy for students to understand.
            """

            with st.spinner("Generating flashcards..."):

                try:
                    response = get_llm().invoke(prompt)

                    st.markdown("## Your Flashcards")

                    # Display generated cards
                    cards = response.content.split("CARD")

                    displayed = 0

                    for card in cards:

                        card = card.strip()

                        if "QUESTION:" in card and "ANSWER:" in card:

                            parts = card.split("ANSWER:", 1)

                            question = parts[0].replace(
                                "QUESTION:", ""
                            ).strip()

                            answer = parts[1].strip()

                            displayed += 1

                            with st.expander(
                                f"📝 Flashcard {displayed}: {question}"
                            ):
                                st.markdown("**Answer:**")
                                st.write(answer)

                    if displayed == 0:
                        with st.expander("View generated flashcards"):
                            st.markdown(response.content)

                except Exception as e:
                    st.error(f"Error generating flashcards: {e}")

        else:
            st.warning("Please enter a topic first.")


# ----------------------------------
# 8. Footer
# ----------------------------------

st.markdown("---")

st.caption(
    "StudyBuddy v0.1 | Built with Python, LangChain, "
    "LLM and Streamlit"
)
