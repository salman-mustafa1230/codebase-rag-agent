# YouTube Shorts — Multi-Agent Script Writer

Multi-agent **Google ADK** workflow that drafts YouTube Short scripts, visual cues, and formatted output using **Gemini** and **Google Search**.

Part of the [codebase-rag-agent](https://github.com/YOUR_USERNAME/codebase-rag-agent) portfolio monorepo.

## What it does

| Agent | Role |
|-------|------|
| **ShortsScriptwriter** | Research + script draft (`google_search` tool) |
| **ShortsVisualizer** | Visual concepts from the script |
| **ConceptFormatter** | Final markdown (hook, script/visuals table, CTA) |
| **youtube_shorts_agent** | Orchestrates the three sub-agents |

Instructions live in `*_instruction.txt` files; see `agent.py` for the agent graph.

## Tech stack

- Google Agent Development Kit (ADK)
- Gemini (`gemini-2.0-flash-001`)
- Google Search tool (via ADK)

## Setup

```bash
cd youtube_shorts
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add GOOGLE_API_KEY from https://aistudio.google.com/app/apikey
export GOOGLE_API_KEY=your_key   # or: set in .env and load before adk web
adk web
```

Use the ADK web UI to chat with `root_agent` and generate short-video concepts.

## Requirements

- Python 3.10+
- [Gemini API key](https://aistudio.google.com/app/apikey)
- Google Search / grounding may require additional API access in Google Cloud (check your project quotas)

## Project layout

```
youtube_shorts/
├── agent.py                      # Agents + root_agent
├── util.py                       # Load instruction files
├── scriptwriter_instruction.txt
├── visualizer_instruction.txt
├── shorts_agent_instruction.txt
└── requirements.txt
```

## Attribution

Based on the [GCP ADK Short Video Script Generator](https://github.com/Malaya2003/GCP_Agent_Development_Kit_Short_Video_script_Generator) sample; adapted for this portfolio monorepo.

## Related reading

- [Gemini API](https://ai.google.dev/)
- [Google ADK documentation](https://google.github.io/adk-docs/)

Replace `YOUR_USERNAME` in monorepo links when publishing.
