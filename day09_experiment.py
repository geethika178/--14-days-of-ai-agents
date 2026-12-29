
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all

# Load your existing documents
docs = load_all("data")

print("Total documents loaded:", len(docs))

# Test different chunk sizes
chunk_sizes = [300, 1000, 2000]

for size in chunk_sizes:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200 if size > 200 else 50
    )

    chunks = splitter.split_documents(docs)

    print("\nChunk size:", size)
    print("Total chunks:", len(chunks))

    print("\nFirst chunk preview:")
    print(chunks[0].page_content[:300])

    print("-" * 50)
