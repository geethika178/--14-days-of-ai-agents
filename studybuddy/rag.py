
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


retriever = get_retriever()
llm = get_llm()


rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are StudyBuddy, an educational assistant.

Answer ONLY using the provided context.

Rules:
- Never use outside knowledge.
- Do not invent facts or sources.
- Give simple, clear answers.
- If the context does not contain the answer,
  reply exactly: I don't know from these notes.
- Do not claim a source supports information
  that is not present in that source.

Context:
{context}
"""
    ),
    ("human", "{question}")
])


def format_docs(docs):

    if not docs:
        return "No relevant information found."

    formatted = []

    for doc in docs:

        source = doc.metadata.get("source", "Unknown")

        page = doc.metadata.get("page")

        # Convert PDF page index to human-readable page
        if page is not None:
            page = int(page) + 1
        else:
            page = "Unknown"

        formatted.append(
            f"[Source: {source} | Page: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted)


def ask_my_notes(question):

    # Retrieve documents only once
    docs = retriever.invoke(question)

    # Use the same retrieved documents for the answer
    context = format_docs(docs)

    # Generate grounded answer
    answer = (
        rag_prompt
        | llm
        | StrOutputParser()
    ).invoke({
        "context": context,
        "question": question
    })

    sources = []

    for doc in docs:

        page = doc.metadata.get("page")

        if page is not None:
            page = int(page) + 1
        else:
            page = "Unknown"

        sources.append({
            "file": doc.metadata.get("source", "Unknown"),
            "page": page,
            "content": doc.page_content
        })

    return answer, sources
