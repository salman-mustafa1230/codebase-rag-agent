# Codebase RAG Agent

Ask questions about a local JavaScript or Java codebase using **local embeddings (MiniLM) + ChromaDB** and **Ollama (Mistral)** — no cloud API required for inference.

Part of the [codebase-rag-agent](https://github.com/YOUR_USERNAME/codebase-rag-agent) portfolio monorepo.

## What it does

- Ingest `.java` and `.js` files from `services/` (including nested folders)
- Embed and store vectors in ChromaDB
- Answer questions in a Streamlit UI with retrieved code context
- Optional: clone repos listed in `GITHUB_REPOS` (see `.env.example`)

## Tech stack

| Component | Role |
|-----------|------|
| LangChain | Retrieval + prompting |
| HuggingFace MiniLM | Embeddings |
| ChromaDB | Vector store |
| Ollama + Mistral | Local LLM |
| Streamlit | Web UI |

## Setup

### 1. Ollama

```bash
brew install ollama   # or install from ollama.com
ollama pull mistral
ollama serve          # keep running in background
```

### 2. Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # optional
```

### 3. Add code to index

Clone or copy repositories under `services/` (this folder is gitignored):

```bash
mkdir -p services
cd services
git clone https://github.com/your-user/your-repo.git
cd ..
```

Or set `GITHUB_REPOS` in `.env` for automated clone during ingest.

### 4. Index and run

```bash
python ingest.py
streamlit run web_ui.py
```

Or use the helper script:

```bash
./start.sh
```

## Sample questions

- What does this service do?
- Which files handle external API calls?
- Is authentication implemented anywhere?
- Are there TODOs in the codebase?

## How it works

1. `ingest.py` — chunk code, embed with MiniLM, persist to `chroma_store/`
2. `web_ui.py` — retrieve top chunks, prompt Mistral with context
3. `ingest_watchdog.py` — optional file watcher to re-index on changes

The LLM only sees retrieved snippets, not the full repository.

## Requirements

- Python 3.10+
- Ollama with `mistral` model
- Java or JavaScript source code in `services/`

## Other projects in this repo

| Project | Description |
|---------|-------------|
| [`../youtube_shorts/`](../youtube_shorts/) | Multi-agent YouTube Short script writer (Google ADK + Gemini) |
| [`../joke-ai/`](../joke-ai/) | Minimal Ollama intent-routing agent (Node.js) |

See the [monorepo README](../README.md) for clone instructions and security notes.
