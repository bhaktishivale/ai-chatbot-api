# AI Chatbot with REST API

A FastAPI backend that powers an AI chatbot using the Groq API (`llama3-8b-8192`) with simple RAG from a local knowledge file.

## Features

- `POST /chat` — send a message and receive an AI reply
- `GET /history` — retrieve the full in-memory chat history
- RAG context loaded from `knowledge.txt` on every LLM call
- Groq API key loaded from `.env` via `python-dotenv`

## Project Structure

```
ai-chatbot-api/
├── main.py           # FastAPI application
├── chatbot.py        # Groq LLM + RAG logic
├── knowledge.txt     # Sample knowledge base for RAG
├── .env.example      # Environment variable template
├── requirements.txt  # Python dependencies
└── README.md
```

## Setup

1. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   ```

   Windows:

   ```bash
   venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your Groq API key**

   Copy the example env file and add your key from [Groq Console](https://console.groq.com/keys):

   ```bash
   copy .env.example .env
   ```

   Edit `.env`:

   ```
   GROQ_API_KEY=your_actual_groq_api_key
   ```

## Run the Server

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Interactive docs: `http://127.0.0.1:8000/docs`

## Sample API Requests

### Send a chat message

**curl:**

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\": \"What is RAG?\"}"
```

**Response:**

```json
{
  "reply": "Retrieval-Augmented Generation (RAG) enhances LLMs by supplying relevant external documents at query time..."
}
```

### Get chat history

**curl:**

```bash
curl http://127.0.0.1:8000/history
```

**Response:**

```json
[
  {
    "role": "user",
    "content": "What is RAG?"
  },
  {
    "role": "assistant",
    "content": "Retrieval-Augmented Generation (RAG) enhances LLMs..."
  }
]
```

### PowerShell example

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/chat" -Method POST -ContentType "application/json" -Body '{"message": "Explain machine learning"}'
```

## Notes

- Chat history is stored in memory and resets when the server restarts.
- Update `knowledge.txt` to change the RAG context without modifying code.
