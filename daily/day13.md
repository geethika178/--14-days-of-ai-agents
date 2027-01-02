# Day 13 – Building Your First AI Agent in n8n (StudyBuddy v0.3)

**Date:** 02/01/2027  
**Workflow File:** `n8n/day13-studybuddy-agent.json`

---

## 🎯 What I Built
Upgraded StudyBuddy from a fixed LLM chain to an autonomous **AI Agent (v0.3)** in n8n capable of reasoning, deciding which tool to invoke, and maintaining short-term conversation context.

### Architecture Components
- **Trigger:** `When chat message received` (n8n built-in Chat Trigger)
- **Agent Node:** `AI Agent` configured with a custom **StudyBuddy System Message** (friendly persona, under 150 words, ends with a check-your-understanding question)
- **Chat Model (Brain):** `Groq Chat Model`
- **Memory:** `Simple Memory` (Context Window Length: `5`)
- **Tools (Hands):**
  - `Wikipedia` (for factual lookups and historical dates)
  - `Calculator` (for exact arithmetic operations)

---

## 🧪 4-Turn Test Run & Execution Log Notes

### Turn 1: Setting Study Context
- **Prompt:** `"Hi! Today I am studying attention mechanisms."`
- **Tool Triggered:** None (Direct conversational response)
- **Observation:** StudyBuddy greeted me warmly, acknowledged the topic (*attention mechanisms*), kept the explanation concise, and ended with a check-your-understanding question.

### Turn 2: Factual Lookup (Wikipedia Test)
- **Prompt:** `"Who introduced the Transformer paper and when?"`
- **Tool Triggered:** `Wikipedia`
- **Observation:** Execution logs confirmed the agent autonomously queried Wikipedia, retrieved details on the 2017 *"Attention Is All You Need"* paper by Ashish Vaswani et al., summarized it under 150 words, and asked a follow-up question.

### Turn 3: Arithmetic Calculation (Calculator Test)
- **Prompt:** `"If an attention matrix is 512 by 512, how many cells is that?"`
- **Tool Triggered:** `Calculator` (`512 * 512`)
- **Observation:** Instead of estimating, the agent routed the math to the Calculator tool, returned the exact answer (**262,144 cells**), explained what the cells represent in self-attention, and ended with a check-your-understanding prompt.

### Turn 4: Short-Term Memory Recall
- **Prompt:** `"What topic did I say I am studying today?"`
- **Tool Triggered:** None (Retrieved from `Simple Memory`)
- **Observation:** Using the 5-turn context window, StudyBuddy accurately recalled **"attention mechanisms"** from Turn 1 without needing the topic repeated.

---

## 💡 Key Takeaway: Fixed Workflow vs. AI Agent
- **Fixed Workflow:** Best when every step is predictable, deterministic, and follows the exact same sequence every time.
- **AI Agent:** Best when user inputs vary and the system needs to dynamically reason, pick the right tool on the fly, and loop until it has a complete answer.
