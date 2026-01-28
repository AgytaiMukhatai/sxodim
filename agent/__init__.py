"""
Almaty Events Agent Package.

A LangChain-based agent that uses Jina Reader to fetch
live event data from sxodim.com.
"""

from dotenv import load_dotenv
load_dotenv()

from .agent import AlmatyEventsAgent
from .config import SYSTEM_PROMPT, BASE_URL, RAG_PERSIST_DIR
from .jina_client import fetch_with_jina, fetch_and_clean
from .tools import all_tools
from .rag import RAGSearch, get_rag_instance

__all__ = [
    "AlmatyEventsAgent",
    "SYSTEM_PROMPT",
    "BASE_URL",
    "RAG_PERSIST_DIR",
    "fetch_with_jina",
    "fetch_and_clean",
    "all_tools",
    "RAGSearch",
    "get_rag_instance",
]
