
import streamlit as st

from studybuddy.llm import get_llm
from studybuddy.rag import ask_my_notes
from studybuddy.chains import explain_chain, summarise_chain


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="🎓",
    layout="wide",
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
    .main {
        background-color: #F7F9FC;
    }

    .stApp {
        background-color: #F7F9FC;
    }

    h1, h2, h3 {
        color: #123B5D;
    }

    .welcome-box {
        padding: 25px;
        border-radius: 15px;
        background: linear-gradient(120deg, #123B5D, #2A9D8F);
        color: white;
        margin-bottom: 20px;
    }

    .welcome-box h2 {
        color: white;
    }

    .welcome-box p {
        color: white;
    }

    .stButton button {
        border-radius: 10px;
        background-color: #2A9D8F;
        color: white;
        border: none;
    }

    .stButton button:hover {
        background-color: #21867A;
        color: white;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# LOAD LLM
# --------------------------------------------------

llm = get_llm()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🎓 StudyBuddy AI")

st.sidebar.write(
    "Your personal AI study assistant."
)

mode = st.sidebar.radio(
    "Choose a Mode",
    [
        "Chat",
        "Explain Topics",
        "Flashcards",
        "Summarise Notes",
        "Ask My Notes",
    ],
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    ### Features

    - AI Chat Assistant
    - Simple Topic Explanations
    - Flashcard Generation
    - Document Summarisation
    - RAG-Based Question Answering
    - Source Document References
    """
)

st.sidebar.divider()

if st.sidebar.button("Clear Chat History"):
    st.session_state.chat_history = []
    st.rerun()


# --------------------------------------------------
# WELCOME SCREEN
# --------------------------------------------------

st.markdown(
    """
    <div class="welcome-box">

    <h2>Welcome to StudyBuddy AI 🎓</h2>

    <p>
    Learn smarter with AI-powered explanations,
    summaries, flashcards, and answers from your own notes.
    </p>

    </div>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# CHAT MODE
# --------------------------------------------------

if mode == "Chat":

    st.header("💬 Chat with StudyBuddy")

    st.write(
        "Ask questions and learn new concepts."
    )

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask your question..."
    )

    if user_question:

        st.session_state.chat_history.append(
            {
                "role": "user",
                "content": user_question,
            }
        )

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = llm.invoke(user_question)

                answer = (
                    response.content
                    if hasattr(response, "content")
                    else str(response)
                )

                st.markdown(answer)

        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )


# --------------------------------------------------
# EXPLAIN TOPICS
# --------------------------------------------------

elif mode == "Explain Topics":

    st.header("📖 Explain a Topic")

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Transformers in NLP",
    )

    if st.button("Explain Topic"):

        if topic.strip():

            with st.spinner("Preparing explanation..."):

                answer = explain_chain.invoke(
                    {
                        "level": "college",
                        "topic": topic,
                    }
                )

            st.subheader("Simple Explanation")

            st.write(answer)

        else:

            st.warning("Please enter a topic.")


# --------------------------------------------------
# FLASHCARDS
# --------------------------------------------------

elif mode == "Flashcards":

    st.header("🧠 Generate Flashcards")

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Python Basics",
    )

    if st.button("Generate Flashcards"):

        if topic.strip():

            with st.spinner("Generating flashcards..."):

                response = llm.invoke(
                    f"""
                    Create 5 study flashcards about {topic}.

                    Format each flashcard as:

                    Question: ...
                    Answer: ...

                    Keep the questions useful for studying.
                    Keep answers short and easy to understand.
                    """
                )

                result = (
                    response.content
                    if hasattr(response, "content")
                    else str(response)
                )

            st.subheader("Your Flashcards")

            st.markdown(result)

        else:

            st.warning("Please enter a topic.")


# --------------------------------------------------
# SUMMARISE NOTES
# --------------------------------------------------

elif mode == "Summarise Notes":

    st.header("📝 Summarise Notes")

    notes = st.text_area(
        "Paste your notes here",
        height=250,
        placeholder="Paste your study notes...",
    )

    if st.button("Summarise Notes"):

        if notes.strip():

            with st.spinner("Summarising..."):

                summary = summarise_chain.invoke(
                    {"text": notes}
                )

            st.subheader("Summary")

            st.write(summary)

        else:

            st.warning("Please enter your notes.")


# --------------------------------------------------
# ASK MY NOTES (RAG)
# --------------------------------------------------

elif mode == "Ask My Notes":

    st.header("📚 Ask My Notes")

    st.write(
        "Ask questions about your uploaded documents. "
        "StudyBuddy retrieves relevant information and "
        "answers using your notes."
    )

    st.info(
        "Answers are generated from retrieved documents. "
        "Always verify important information against the source."
    )

    st.markdown("### Suggested Questions")

    suggestions = [
        "What is LangChain?",
        "What does RAG combine?",
        "How does RAG help a language model?",
        "Why should AI-generated answers be verified?",
    ]

    selected_question = st.selectbox(
        "Choose a sample question",
        ["Select a question..."] + suggestions,
    )

    question = st.text_input(
        "Or enter your own question",
        placeholder="Ask something from your notes...",
    )

    if st.button("🔍 Search My Notes"):

        final_question = (
            question.strip()
            if question.strip()
            else selected_question
        )

        if final_question == "Select a question...":

            st.warning("Please select or enter a question.")

        else:

            with st.spinner("Searching your notes..."):

                answer, sources = ask_my_notes(
                    final_question
                )

            st.subheader("🤖 StudyBuddy Answer")

            st.markdown(answer)

            st.divider()

            st.subheader("📖 Retrieved Sources")

            if sources:

                with st.expander(
                    f"View {len(sources)} source chunks"
                ):

                    for index, source in enumerate(
                        sources,
                        start=1,
                    ):

                        st.markdown(
                            f"### Source {index}"
                        )

                        st.markdown(
                            f"**File:** `{source['file']}`"
                        )

                        st.markdown(
                            f"**Page:** {source['page']}"
                        )

                        st.text(
                            source["content"]
                        )

                        st.divider()

            else:

                st.warning(
                    "No source documents were retrieved."
                )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "StudyBuddy AI | Study smarter with your own notes 📚"
)
