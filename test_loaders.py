from studybuddy.loaders import load_all

documents = load_all("data")

print("\nDocument count:", len(documents))

for doc in documents[:5]:
    print("\nMetadata:", doc.metadata)
    print("Content:", doc.page_content[:200])