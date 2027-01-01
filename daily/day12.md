# Day 12 – Introduction to n8n

## What is n8n?

n8n is a visual workflow automation platform. It helps us connect different applications, APIs, and AI models using nodes without writing too much code.

## What I Learned

### 1. Triggers
Triggers start a workflow. For example, Manual Trigger starts a workflow when we click the Execute button.

### 2. Nodes
Nodes are building blocks of a workflow. Each node performs a specific task, such as fetching data, editing data, or generating an AI response.

### 3. JSON Data Flow
Data moves between nodes in JSON format. Each node receives data from the previous node and passes its output to the next node.

### 4. Expressions
Expressions help us access and process data dynamically.

Examples:
- `{{ $json.title }}` – Gets the article title.
- `{{ $json.extract.slice(0, 800) }}` – Extracts the first 800 characters of the article.
- `{{ $now.toFormat('yyyy-MM-dd') }}` – Gets the current date.

### 5. Credentials
API keys and login details should be stored securely using n8n Credentials instead of writing them directly inside workflow nodes.

## My Day 12 Project – StudyBuddy AI

I created an AI workflow using n8n and Groq.

### Workflow Nodes

1. **Manual Trigger:** Starts the workflow manually.
2. **HTTP Request:** Fetches a Wikipedia article about Transformers.
3. **Edit Fields:** Extracts the article title and content.
4. **Basic LLM Chain:** Sends the article content to an AI model and generates three simple learning points.

### AI Model
- Provider: Groq
- Model: `openai/gpt-oss-120b`

## My Key Takeaway

I learned how to build an AI-powered workflow visually using n8n. I also understood how APIs, JSON data, expressions, and language models work together.

Python gives more flexibility through coding, while n8n makes workflow automation visual and easier to connect.

## Outcome

Successfully built and executed my first n8n AI workflow for Day 12 of the #14DaysOfAIAgents challenge.

