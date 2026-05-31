# codebase-rag-agent

Applied AI engineering portfolio monorepo: local LLM RAG, multi-agent ADK workflows, and small agent demos.

## Projects

| Project | Stack | Description |
|---------|-------|-------------|
| [`codebase-rag-agent/`](codebase-rag-agent/) | Python, LangChain, ChromaDB, Ollama, Streamlit | Index Java/JS codebases and ask questions via local RAG |
| [`youtube_shorts/`](youtube_shorts/) | Python, Google ADK, Gemini | Multi-agent YouTube Short script + visuals pipeline |
| [`joke-ai/`](joke-ai/) | Node.js, Ollama | Minimal intent-routing agent (search / joke / log) |

## Quick start

Clone once, then set up each project you want to run:

```bash
git clone https://github.com/YOUR_USERNAME/codebase-rag-agent.git
cd codebase-rag-agent
```

### Codebase RAG (local LLM)

```bash
cd codebase-rag-agent
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # optional: GITHUB_REPOS for auto-clone into services/

mkdir -p services && cd services
git clone https://github.com/your-user/your-repo.git
cd ..

ollama pull mistral && ollama serve   # separate terminal
python ingest.py
streamlit run web_ui.py
```

See [`codebase-rag-agent/README.md`](codebase-rag-agent/README.md) for full details.

### YouTube Shorts (Google ADK + Gemini)

```bash
cd youtube_shorts
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Set GOOGLE_API_KEY in .env or your shell
adk web
```

See [`youtube_shorts/README.md`](youtube_shorts/README.md) for architecture and attribution.

### Joke AI agent

```bash
cd joke-ai
npm install
cp .env.example .env   # optional; defaults to Ollama on localhost
npm start
```

See [`joke-ai/README.md`](joke-ai/README.md) for details.

## Security

- `.env` files are gitignored; only `.env.example` templates are tracked.
- Do not commit `node_modules/`, virtualenvs, `chroma_store/`, or `codebase-rag-agent/services/` (clone those repos locally).

## Related portfolio project

- [cv-maker](https://github.com/YOUR_USERNAME/cv-maker) — Streamlit + Ollama ATS resume optimizer

Replace `YOUR_USERNAME` with your GitHub handle when publishing.
