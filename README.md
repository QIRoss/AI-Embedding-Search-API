# AI Embedding Search API

A simple FastAPI-based API for semantic search of texts using embeddings and FAISS.  
This project allows you to add texts, generate embeddings with Sentence Transformers, store them in a FAISS index, and search for similar texts efficiently.

---

## Features

- Add texts and generate embeddings automatically.
- Store embeddings in a FAISS vector index for fast similarity search.
- Search for similar texts using semantic embeddings.
- Fully local, CPU-compatible (no GPU required).
- Simple, modular Python project structure suitable for learning AI engineering concepts.

---

## Tech Stack

- **Python 3.11+**
- **FastAPI** – API framework
- **FAISS** – Vector similarity search
- **Sentence Transformers** – Embedding generation
- **NumPy** – Numerical operations
- **Pydantic** – Data validation

---

## Installation

1. Clone the repository:

```
git clone https://github.com/yourusername/ai-embedding-search.git
cd ai-embedding-search
```

2. Create and activate a virtual environment

```
python3 -m venv embedding_env
source embedding_env/bin/activate
```

3. Install dependencies:

```
pip install -r requirements.txt
```

## Usage

Start the API server:

```
uvicorn app.main:app --reload
```

Open http://localhost:8000/docs to see the interactive Swagger UI.

### Add Texts

#### POST /add_text
```
{
  "text": "The quick brown fox jumps over the lazy dog."
}
```

### Search for Similar Texts

#### POST /search
```
{
  "query": "A fast brown animal jumps over a sleepy dog",
  "top_k": 3
}
```

####
```
{
  "results": [
    {
      "text": "The quick brown fox jumps over the lazy dog.",
      "distance": 0.12
    },
    {
      "text": "Another similar text here",
      "distance": 0.35
    }
  ]
}
```