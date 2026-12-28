
import streamlit as st
import time

from studybuddy.llm import get_llm
from studybuddy.loaders import load_all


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
# 3. Document summarisation helpers
# ----------------------------------

def summarise_text(text, instruction):

    prompt = f"""
    You are StudyBuddy, an AI study assistant.

    {instruction}

    Rules:
    - Use simple language suitable for college students.
    - Be accurate and preserve important information.
    - Do not add facts that are not in the supplied text.
    - Keep the response concise.
    - Use headings and bullet points where useful.

    Text:
    {text}
    """

    response = get_llm().invoke(prompt)

    return response.content


def summarise_document(full_text):

    # STEP 1: Split document into manageable chunks

    chunk_size = 4000

    chunks = [
        full_text[i:i + chunk_size]
        for i in range(0, len(full_text), chunk_size)
    ]

    st.write(f"Total sections to process: {len(chunks)}")

    # STEP 2: Map - summarise each section

    summaries = []

    for index, chunk in enumerate(chunks):

        st.write(
            f"Summarising section {index + 1} of {len(chunks)}..."
        )

        summary = summarise_text(
            chunk,
            """
            Summarise this section in approximately 100 words.
            Include its main ideas, important facts and concepts.
            """
        )

        summaries.append(summary)

        # Small pause between requests
        time.sleep(2)

    # STEP 3: Reduce - combine summaries in small groups

    round_number = 1

    while len(summaries) > 1:

        st.write(
            f"Combining summaries - Round {round_number}"
        )

        new_summaries = []

        # Process only 3 summaries at a time
        for i in range(0, len(summaries), 3):

            group = summaries[i:i + 3]

            combined_text = "\n\n".join(group)

            final_part = summarise_text(
                combined_text,
                """
                Combine these section summaries into one concise summary.
                Preserve important ideas and facts.
                Keep the response within approximately 150 words.
                Do not repeat information unnecessarily.
                """
            )

            new_summaries.append(final_part)

            time.sleep(2)

        summaries = new_summaries

        round_number += 1

    # STEP 4: Return final summary

    return summaries[0]


# ----------------------------------
# 4. Main UI
# ----------------------------------

st.title("📚 StudyBuddy")

st.subheader("Your Personal AI Study Assistant")

st.markdown(
    "Learn concepts, ask questions, create flashcards, "
    "and summarise your study notes with AI."
)

st.sidebar.title("🎯 Study Modes")

mode = st.sidebar.radio(
    "Choose a mode",
    ["Chat", "Explain", "Flashcards", "Summarise Notes"]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "StudyBuddy helps you learn using AI. "
    "Ask questions and explore topics."
)


# ----------------------------------
# 5. Initialize chat history
# ----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ----------------------------------
# 6. Chat Mode
# ----------------------------------

if mode == "Chat":

    st.header("💬 Chat with StudyBuddy")

    st.write("Ask any question about your studies.")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask your question here..."):

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                try:
                    response = get_llm().invoke(
                        [SYSTEM] + st.session_state.messages
                    )

                    reply = response.content

                    st.markdown(reply)

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": reply
                        }
                    )

                except Exception as e:
                    st.error(f"Something went wrong: {e}")


# ----------------------------------
# 7. Explain Mode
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
# 8. Flashcards Mode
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

            Continue until all {number} cards are generated.

            Questions should test important concepts.
            Answers should be easy for students to understand.
            """

            with st.spinner("Generating flashcards..."):

                try:
                    response = get_llm().invoke(prompt)

                    st.markdown("## Your Flashcards")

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
# 9. Summarise Notes Mode
# ----------------------------------

elif mode == "Summarise Notes":

    st.header("📄 AI Document Summariser")

    st.write(
        "Load your PDF or TXT study notes and generate "
        "an AI-powered summary automatically."
    )

    if st.button("Load My Notes", type="primary"):

        try:

            with st.spinner("Loading study documents..."):

                documents = load_all("data")

                grouped_docs = {}

                for doc in documents:

                    source = doc.metadata.get(
                        "source", "Unknown document"
                    )

                    grouped_docs.setdefault(source, []).append(doc)

                st.session_state.loaded_docs = grouped_docs

            st.success(
                f"Loaded {len(documents)} document pages or files!"
            )

        except Exception as e:
            st.error(f"Error loading documents: {e}")


    if st.session_state.get("loaded_docs"):

        files = list(st.session_state.loaded_docs.keys())

        selected_file = st.selectbox(
            "Choose a document to summarise",
            files
        )

        if st.button("Summarise My Notes", type="primary"):

            selected_docs = st.session_state.loaded_docs[selected_file]

            full_text = "\n\n".join(
                doc.page_content for doc in selected_docs
            )

            try:

                with st.spinner(
                    "StudyBuddy is reading and summarising your notes..."
                ):

                    final_summary = summarise_document(full_text)

                st.markdown("---")

                st.markdown("## 📝 Document Summary")

                st.markdown(final_summary)

            except Exception as e:

                st.error(
                    f"Error summarising document: {e}"
                )


# ----------------------------------
# 10. Footer
# ----------------------------------

st.markdown("---")

st.caption(
    "StudyBuddy v0.2 | Built with Python, LangChain, "
    "LLM and Streamlit"
)
