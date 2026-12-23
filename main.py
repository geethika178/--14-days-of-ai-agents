from llm import get_llm
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

# Step 1: Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found!")

else:
    print("API key loaded successfully")

    # Step 2: Create AI model
    llm = get_llm()
    

    # Step 3: Send messages
    try:
        reply = llm.invoke([
            (
                "system",
                "You are a friendly Python teacher. "
                "Explain everything in simple English."
            ),
            (
                "human",
                "What is Python? Explain with one example."
            )
        ])

        # Step 4: Display response
        print("\nAI Response:")
        print(reply.content)

    except Exception as e:
        print("ERROR:", e)