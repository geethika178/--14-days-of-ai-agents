
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

# Load PDF
pdf_pages = PyPDFLoader("data/llm_notes.pdf").load()

# Use only 5 pages to avoid Groq rate limits
small_pages = pdf_pages[:5]

# Short prompt
prompt = ChatPromptTemplate.from_template(
    "Summarise this text in 3 short bullet points:\n\n{text}"
)

summarise = prompt | get_llm() | StrOutputParser()

# MAP: Summarise each page one at a time
page_summaries = []

for i, page in enumerate(small_pages):
    print(f"Summarising page {i + 1}...")

    summary = summarise.invoke({
        "text": page.page_content[:1500]
    })

    page_summaries.append(summary)

# REDUCE: Combine the individual summaries
print("\nCreating final summary...")

final_summary = summarise.invoke({
    "text": "\n\n".join(page_summaries)
})

print("\n========== FINAL MAP-REDUCE SUMMARY ==========")
print(final_summary)
