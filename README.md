# Almaty Events Agent

AI-powered assistant for finding events in Almaty using LangChain, Jina Reader, and RAG.

## Features

- **Live Web Scraping**: Fetches current event data from sxodim.com via Jina Reader
- **RAG Search**: Semantic search through pre-indexed content using ChromaDB
- **LangChain Tools**: 10 specialized tools for different queries
- **Russian Language**: Responds in Russian with event details

## Project Structure

```
sxodim/
├── almaty_events_agent.py    # Main entry point
├── agent/                    # Agent package
│   ├── __init__.py           # Package exports
│   ├── agent.py              # AlmatyEventsAgent class
│   ├── config.py             # Configuration & system prompt
│   ├── jina_client.py        # Jina Reader client
│   ├── rag.py                # RAG semantic search
│   └── tools.py              # LangChain tools (10 tools)
├── data/                     # Source markdown files
│   └── *.md                  # Scraped website pages
├── chroma_db/                # ChromaDB vector store
└── jina.py                   # Jina Reader demo script
```

## Installation

```bash
# Clone and navigate to project
cd sxodim

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install langchain langchain-openai langchain-chroma langgraph python-dotenv requests chromadb

# Set up environment
echo "OPENAI_API_KEY=your_key_here" > .env
```

## Usage

### Interactive CLI

```bash
python almaty_events_agent.py
```

### Programmatic Usage

```python
from agent import AlmatyEventsAgent

agent = AlmatyEventsAgent()

# Simple chat
response = agent.chat("Куда сходить на выходных?")
print(response)

# With tool call visibility
tool_calls, response = agent.get_tool_calls("Какие джазовые концерты есть?")
print(f"Tools used: {[tc['name'] for tc in tool_calls]}")
print(response)
```

### Using Individual Components

```python
from agent import fetch_and_clean, get_rag_instance

# Fetch live data via Jina
content = fetch_and_clean("https://sxodim.com/almaty/events/today")

# Search RAG knowledge base
rag = get_rag_instance()
results = rag.search("джаз концерты", k=5)
```

## Available Tools

### Live Search (Jina Reader)

| Tool | Description |
|------|-------------|
| `get_events_today` | Events happening today |
| `get_events_week` | Events this week |
| `get_events_weekend` | Weekend events |
| `get_events_month` | Monthly events |
| `get_afisha` | General event listings |
| `get_journal_articles` | Articles and blog posts |
| `get_places` | Venues and locations |
| `get_event_details` | Detailed info for specific event URL |
| `search_events` | Keyword search on website |

### Knowledge Base (RAG)

| Tool | Description |
|------|-------------|
| `rag_search` | Semantic search through indexed content |

## Configuration

Edit `agent/config.py`:

```python
# URLs
BASE_URL = "https://sxodim.com/almaty"
JINA_ENDPOINT = "https://r.jina.ai"

# Request settings
REQUEST_TIMEOUT = 30
MAX_CONTENT_LENGTH = 10000

# LLM settings
DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_TEMPERATURE = 0

# RAG settings
RAG_PERSIST_DIR = "./chroma_db"
```

## Example Queries

- "Что интересного сегодня?" → Uses `get_events_today`
- "Куда сходить на выходных?" → Uses `get_events_weekend`
- "Расскажи про джазовые концерты" → Uses `rag_search`
- "Какие выставки есть в январе?" → Uses `rag_search` or `get_events_month`
- "Расскажи подробнее про выставку Дали" → Uses `rag_search`

## Data Sources

- **sxodim.com/almaty/events/today** - Today's events
- **sxodim.com/almaty/events/week** - Weekly events
- **sxodim.com/almaty/events/weekend** - Weekend events
- **sxodim.com/almaty/afisha** - Event listings
- **sxodim.com/almaty/journal** - Articles
- **sxodim.com/almaty/places** - Venues

## Tech Stack

- **LangChain** - Agent framework
- **LangGraph** - ReAct agent pattern
- **OpenAI GPT-4o-mini** - Language model
- **Jina Reader** - Web scraping API
- **ChromaDB** - Vector store for RAG
- **OpenAI Embeddings** - text-embedding-3-small

## License

MIT
