# Joke AI Agent

Minimal Node.js agent that routes user input to one of three actions using a local Ollama model.

Part of the [codebase-rag-agent](https://github.com/YOUR_USERNAME/codebase-rag-agent) portfolio monorepo.

## What it does

1. Sends user input to Ollama (`mistral` on `localhost:11434`)
2. Parses JSON intent: `search`, `joke`, or `log`
3. Dispatches to the matching action module

## Setup

```bash
npm install
cp .env.example .env
ollama pull mistral
ollama serve
npm start
```

## Environment

| Variable | Purpose |
|----------|---------|
| `OPENAI_API_KEY` | Optional; agent uses Ollama by default |

## Example

```
> tell me a joke
→ routes to actions/joke.js
```

Replace `YOUR_USERNAME` in links when publishing the repo.
