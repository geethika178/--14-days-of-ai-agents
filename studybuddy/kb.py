
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from studybuddy.loaders import load_all


DB_DIR = "./chroma_db"
COLLECTION_NAME = "studybuddy"


def split_docs(docs):
    """Split documents into smaller chunks for semantic search."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    print(f"Total chunks created: {len(chunks)}")
    return chunks


def get_embeddings():
    """Load the Hugging Face embedding model."""

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def build_index(data_folder="data"):
    """Create Chroma index only when the database is empty."""

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=DB_DIR,
    )

    existing_ids = store.get(limit=1)["ids"]

    if existing_ids:
        print("Vector database already exists.")
        print("Skipping document indexing to avoid duplicates.")
        return store

    print("Loading documents...")

    docs = load_all(data_folder)

    chunks = split_docs(docs)

    if not chunks:
        print("No document chunks found.")
        return store

    print("Adding documents to Chroma...")

    store.add_documents(chunks)

    print("Vector database created successfully!")
    print(f"Saved at: {DB_DIR}")

    return store


def get_retriever(k=4, search_type="similarity"):
    """Return a retriever for semantic search."""

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=DB_DIR,
    )

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )
