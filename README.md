# 📄 Ask AI PDF

> **Talk to your PDF documents using a local AI — no cloud, no API keys, fully private.**

Upload any PDF and ask questions in natural language. The app reads the document, understands it, and answers with detail and accuracy — powered entirely by a local LLM running on your own machine.

---

## ✨ Features

- 📤 **Upload PDFs** via a simple REST API
- 🧠 **Ask anything** about the uploaded document
- 🔍 **Smart retrieval** using MMR (Maximal Marginal Relevance) for diverse context
- 💬 **Answers in the same language** as your question (Indonesian or English)
- 🔒 **100% local** — no data ever leaves your machine
- ⚡ **Fast** vector search powered by ChromaDB

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Web Framework** | [FastAPI](https://fastapi.tiangolo.com/) | REST API server |
| **LLM Runtime** | [Ollama](https://ollama.com/) | Run LLMs locally |
| **Chat Model** | `llama3.2` | Answer generation |
| **Embedding Model** | `nomic-embed-text` | Semantic document search |
| **RAG Framework** | [LangChain](https://www.langchain.com/) | Retrieval-Augmented Generation pipeline |
| **Vector Database** | [ChromaDB](https://www.trychroma.com/) | Store & query document embeddings |
| **PDF Parser** | [PyPDF](https://pypdf.readthedocs.io/) | Extract text from PDF files |
| **Language** | Python 3.10+ | Core runtime |

---

## 📁 Project Structure

```
Ask AI PDF/
├── app/
│   ├── main.py              # FastAPI app entry point
│   ├── routes/
│   │   ├── upload.py        # POST /upload/ — upload & index a PDF
│   │   └── ask.py           # POST /ask/   — ask a question
│   ├── services/
│   │   ├── pdf_loader.py    # PDF text extraction
│   │   ├── embedding.py     # Chunking + embedding + storing to ChromaDB
│   │   └── rag.py           # Retrieval + LLM answer generation
│   └── db/
│       └── chroma_db/       # Persistent vector store (auto-generated)
├── uploads/                 # Uploaded PDF files (auto-generated)
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10 or higher
- [Ollama](https://ollama.com/download) installed and running

### 2. Pull the required Ollama models

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### 3. Clone & install dependencies

```bash
git clone <your-repo-url>
cd "Ask AI PDF"

python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

pip install -r requirements.txt
```

### 4. Run the server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

---

## 📡 API Usage

### Upload a PDF

```http
POST /upload/
Content-Type: multipart/form-data
```

**Example (curl):**
```bash
curl -X POST "http://127.0.0.1:8000/upload/" \
     -F "file=@your_document.pdf"
```

**Response:**
```json
{ "message": "your_document.pdf uploaded successfully." }
```

---

### Ask a Question

```http
POST /ask/
Content-Type: application/json
```

**Body:**
```json
{ "question": "What is the main topic of this document?" }
```

**Example (curl):**
```bash
curl -X POST "http://127.0.0.1:8000/ask/" \
     -H "Content-Type: application/json" \
     -d "{\"question\": \"What is the main topic of this document?\"}"
```

**Response:**
```json
{ "answer": "The document discusses ..." }
```

> **Tip:** You can also use the interactive Swagger UI at `http://127.0.0.1:8000/docs` to test endpoints directly in the browser.

---

## ⚙️ Configuration & Customization

All model and retrieval settings live in `app/services/rag.py` and `app/services/embedding.py`.

### Change the LLM model

Open `app/services/rag.py` and update:

```python
CHAT_MODEL = "llama3.2"   # ← replace with any model you have pulled in Ollama
                           #   e.g. "mistral", "gemma3", "phi4", "deepseek-r1"
```

### Change the embedding model

Update in both `app/services/rag.py` and `app/services/embedding.py`:

```python
EMBED_MODEL = "nomic-embed-text"  # ← e.g. "mxbai-embed-large"
```

> ⚠️ If you change the embedding model after uploading documents, delete `app/db/chroma_db/` and re-upload your PDF so embeddings are regenerated with the new model.

### Tune retrieval behaviour

In `app/services/rag.py`, adjust the retriever:

```python
retriever = vectorstore.as_retriever(
    search_type="mmr",             # "mmr" for diversity, "similarity" for precision
    search_kwargs={
        "k": 10,                   # number of chunks returned to the LLM
        "fetch_k": 20              # candidate pool size for MMR
    }
)
```

### Tune chunk size

In `app/services/embedding.py`:

```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,    # ← characters per chunk (increase for more context per chunk)
    chunk_overlap=50   # ← overlap between chunks (increase for continuity)
)
```

### Customize the system prompt

In `app/services/rag.py`, edit the `system_prompt` string to change how the AI responds — e.g. make it more concise, add a persona, or restrict the output format.

---

## 🔄 Workflow Overview

```
User uploads PDF
      │
      ▼
PDF text extracted  (PyPDF)
      │
      ▼
Text split into chunks  (LangChain RecursiveCharacterTextSplitter)
      │
      ▼
Each chunk embedded  (Ollama nomic-embed-text)
      │
      ▼
Embeddings stored in ChromaDB
      │
      ▼
User asks a question
      │
      ▼
Question embedded & top-k relevant chunks retrieved  (MMR)
      │
      ▼
Chunks + question sent to LLM  (Ollama llama3.2)
      │
      ▼
Answer returned to user
```

---

## 📦 Dependencies

```
fastapi
uvicorn
python-multipart
langchain
langchain-community
langchain-chroma
langchain-ollama
chromadb
pypdf
```

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).

---

<div align="center">
  Built with ❤️ using FastAPI + LangChain + Ollama
</div>
