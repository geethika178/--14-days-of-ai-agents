\# Day 6 – A Chatbot That Remembers



\*\*Challenge:\*\* 14 Days of AI Agents  

\*\*Date:\*\* 26/12/2026  

\*\*Project:\*\* StudyBuddy



\## What I Learned



\- LLMs are stateless, meaning they do not automatically remember previous calls.

\- Chat history can be maintained as a list of messages.

\- Sending the previous conversation with every new message allows the chatbot to respond with context.

\- Longer conversation histories consume more tokens, increase response time, and may reach the model's context window limit.

\- History trimming helps control memory usage by keeping the system message and recent messages.

\- A system message defines the chatbot's personality, behavior, and rules.



\## What I Built



Created `studybuddy/chat.py` with a `chat(history, user\_text)` function.



Features:

\- Friendly StudyBuddy persona

\- Conversation history

\- LLM response generation using LangChain

\- Updated history returned after each chat

\- History trimming to keep the system message and last four messages



Created `studybuddy/day06\_demo.py` to run StudyBuddy as an interactive terminal chatbot.



\## Memory Experiment



I told StudyBuddy:



"My name is Geethika. My favorite hobby is painting. Remember this."



Initially, StudyBuddy correctly responded with my name and hobby.



Then I chatted about:

\- Python variables

\- Python lists

\- Python functions



After several exchanges, I asked:



"What is my name and favorite hobby?"



StudyBuddy could no longer recall my details.



\## Observation



The chatbot remembered earlier information while it was present in the conversation history. After trimming removed older messages, the chatbot lost access to those details.



This demonstrated that LLM memory is simulated by maintaining and resending conversation history rather than automatically remembering previous conversations.



\## Key Takeaway



Chat history gives an LLM conversational memory. However, history trimming saves tokens at the cost of potentially losing older information.



\## Project Files



\- `studybuddy/chat.py`

\- `studybuddy/day06\_demo.py`

\- `daily/day06.md`



\*\*Day 6 Status:\*\* Completed – Chatbot Memory and History Trimming



