
import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

models = {
    "Groq Large (GPT-OSS 120B)": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3
    ),
    "Groq Small (GPT-OSS 20B)": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3
    ),
    "Local Ollama (Llama 3.2)": ChatOllama(
        model="llama3.2",
        temperature=0.3
    )
}

prompts = [
    "What is generative AI? Explain in two lines.",
    "Explain Python loops to a beginner with one example.",
    "What is an AI agent? Explain in simple words."
]

for prompt in prompts:
    print("\n" + "=" * 60)
    print("PROMPT:", prompt)
    print("=" * 60)

    for name, model in models.items():
        start = time.time()

        try:
            answer = model.invoke(prompt).content
            elapsed = time.time() - start

            print(f"\nMODEL: {name}")
            print(f"TIME: {elapsed:.2f} seconds")
            print(f"ANSWER: {answer}")

        except Exception as e:
            print(f"\nMODEL: {name}")
            print("ERROR:", e)
