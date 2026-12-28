
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


def load_all(folder="data"):
    """
    Load every PDF and text file from a folder.

    Returns:
        List of LangChain Document objects.
    """

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(
            f"Folder not found: {folder}"
        )

    documents = []

    # Load PDF files
    for pdf_file in folder.rglob("*.pdf"):
        print(f"Loading PDF: {pdf_file}")

        loader = PyPDFLoader(str(pdf_file))
        documents.extend(loader.load())

    # Load text files
    for text_file in folder.rglob("*.txt"):
        print(f"Loading text file: {text_file}")

        loader = TextLoader(
            str(text_file),
            encoding="utf-8"
        )

        documents.extend(loader.load())

    print(f"\nTotal documents loaded: {len(documents)}")

    return documents
