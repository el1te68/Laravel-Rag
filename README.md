# 🤖 Laravel Docs RAG Assistant

A local RAG (Retrieval-Augmented Generation) system that lets you chat with the **Laravel 12.x documentation** — fully offline using LM Studio.

## How It Works

```
Laravel Docs → Crawl → Chunk → Embed → ChromaDB → RAG → Streamlit UI
```

1. **Crawler** scrapes all Laravel 12.x docs pages
2. **Chunker** splits content into 500-char chunks
3. **Builder** embeds chunks and stores them in ChromaDB
4. **App** lets you chat with the docs via a Streamlit UI

## Requirements

- Python 3.10+
- [LM Studio](https://lmstudio.ai/) running locally on port `1234`

### Models used in LM Studio
| Purpose | Model |
|---|---|
| Embeddings | `text-embedding-nomic-embed-text-v1.5` |
| Chat | `gemma-3-4b-it` |

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/el1te68/Laravel-Rag.git
cd laravel-rag

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start LM Studio and load both models
```

## Usage

Run each step in order:

```bash
# Step 1 — Crawl the docs
python crawler/crawl.py

# Step 2 — Chunk the content
python embedding/chunk.py

# Step 3 — Build the vector database
python vectorstore/build_db.py

# Step 4 — Launch the chat UI
streamlit run app.py
```

### Optional: CLI tools

```bash
# Search without LLM (raw vector results)
python search.py

# Chat in terminal (no UI)
python rag/chat.py
```

## Project Structure

```
laravel-rag/
├── crawler/
│   └── crawl.py          # Scrapes Laravel docs
├── embedding/
│   └── chunk.py          # Splits pages into chunks
├── rag/
│   ├── chat.py           # CLI chat interface
│   └── rag_engine.py     # Core RAG logic (used by app.py)
├── vectorstore/
|   ├── build_db.py           # Embeds chunks → ChromaDB
|   └── search.py             # Raw vector search (no LLM)
├── app.py                # Streamlit UI
└── requirements.txt
```

> **Note:** `data/` and `vectorstore/` folders are not included in the repo.  
> You need to run the pipeline steps above to generate them locally.

## License

MIT
