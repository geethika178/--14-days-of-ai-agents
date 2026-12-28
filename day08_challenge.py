
from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    TextLoader
)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


# 1. Load documents

pdf_pages = PyPDFLoader("data/llm_notes.pdf").load()

web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
).load()

text_docs = TextLoader(
    "data/ai_notes.txt",
    encoding="utf-8"
).load()


# 2. Print document counts

print("\nPDF documents:", len(pdf_pages))
print("Web documents:", len(web_docs))
print("Text documents:", len(text_docs))


# 3. Print metadata

print("\nPDF metadata:")
for doc in pdf_pages[:3]:
    print(doc.metadata)

print("\nWeb metadata:")
for doc in web_docs:
    print(doc.metadata)

print("\nText metadata:")
for doc in text_docs:
    print(doc.metadata)


# 4. Create summarisation chain

prompt = ChatPromptTemplate.from_template(
    "Summarise for a beginner in 5 bullets:\n\n{text}"
)

summarise = prompt | get_llm() | StrOutputParser()


# 5. Stuff summarisation

print("\n========== STUFF SUMMARY ==========")

web_text = web_docs[0].page_content[:8000]

stuff_summary = summarise.invoke({
    "text": web_text
})

print(stuff_summary)


# 6. Map-Reduce summarisation

print("\n========== MAP-REDUCE SUMMARY ==========")

page_summaries = summarise.batch(
    [{"text": page.page_content} for page in pdf_pages]
)

final_summary = summarise.invoke({
    "text": "\n\n".join(page_summaries)
})

print(final_summary)
