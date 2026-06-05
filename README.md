# Legal Document Q&A — RAG System

A Retrieval-Augmented Generation (RAG) system that lets you upload any legal contract or document and ask natural language questions about it. Built with Pinecone, Claude (Anthropic), and Gradio.

---

## Features

- Upload any legal PDF (contracts, agreements, NDAs, terms of service)
- Automatic text extraction, chunking, and vector indexing via Pinecone
- Semantic search retrieves the most relevant document sections
- Claude answers questions grounded strictly in the document
- Clean Gradio chat interface with example questions
- No hallucinations — answers are sourced from the document only

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Embeddings + Vector DB | Pinecone (multilingual-e5-large) |
| LLM | Anthropic Claude (claude-sonnet-4) |
| Frontend | Gradio |
| PDF Parsing | pypdf |
| Language | Python 3.10+ |

---

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/legal-rag.git
cd legal-rag
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get API Keys
- **Pinecone**: Sign up at [pinecone.io](https://pinecone.io) — free tier available
- **Anthropic**: Get your key at [console.anthropic.com](https://console.anthropic.com)

### 4. Run the app
```bash
python app.py
```

The app will launch in your browser. Enter your API keys in the UI — no `.env` file needed.

---

## How It Works

```
PDF Upload
    │
    ▼
Text Extraction (pypdf)
    │
    ▼
Chunking (500 words, 50 word overlap)
    │
    ▼
Embedding (Pinecone multilingual-e5-large)
    │
    ▼
Vector Storage (Pinecone Index)
    │
    ▼
User Question → Embed Query → Retrieve Top-5 Chunks
    │
    ▼
Claude generates answer grounded in retrieved context
    │
    ▼
Answer displayed in Gradio chat
```

---

## Project Structure

```
legal-rag/
├── app.py              # Main application
├── requirements.txt    # Dependencies
└── README.md           # This file
```

---

## Example Use Cases

- "What are the termination clauses in this contract?"
- "What are the payment terms?"
- "Does this agreement include a non-compete clause?"
- "What jurisdiction governs this contract?"
- "What are the penalties for breach of contract?"

---

## Author

**Rana Abdul Sammad**
- LinkedIn: [linkedin.com/in/abdul-sammad-b90b9b218](https://linkedin.com/in/abdul-sammad-b90b9b218)
- GitHub: [github.com/abdulsammad2004](https://github.com/abdulsammad2004)
