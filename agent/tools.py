"""
LangChain tools for Almaty Events Agent.
"""

from urllib.parse import quote
from langchain_core.tools import tool

from .config import BASE_URL
from .jina_client import fetch_and_clean
from .rag import get_rag_instance


@tool
def get_events_today() -> str:
    """Get events happening TODAY in Almaty.

    Use this when the user asks about events for today, what to do today,
    or wants current day recommendations.
    """
    url = f"{BASE_URL}/events/today"
    return fetch_and_clean(url)


@tool
def get_events_week() -> str:
    """Get events happening THIS WEEK in Almaty.

    Use this when the user asks about events this week,
    weekly activities, or wants a week's overview.
    """
    url = f"{BASE_URL}/events/week"
    return fetch_and_clean(url)


@tool
def get_events_weekend() -> str:
    """Get events happening THIS WEEKEND in Almaty.

    Use this when the user asks about weekend plans,
    Saturday/Sunday events, or weekend recommendations.
    """
    url = f"{BASE_URL}/events/weekend"
    return fetch_and_clean(url)


@tool
def get_events_month() -> str:
    """Get events happening THIS MONTH in Almaty.

    Use this when the user asks about monthly events,
    what's coming up this month, or long-term planning.
    """
    url = f"{BASE_URL}/search-events?date_from=01.01.2026&date_to=31.01.2026"
    return fetch_and_clean(url)


@tool
def get_afisha() -> str:
    """Get the main event listings (afisha) for Almaty.

    Use this to browse all available events, get a general overview,
    or when the user wants to see what's happening in general.
    """
    url = f"{BASE_URL}/afisha"
    return fetch_and_clean(url)


@tool
def get_journal_articles() -> str:
    """Get articles and journal entries about Almaty events and culture.

    Use this when the user asks about articles, blog posts,
    cultural information, or wants to read about events/traditions.
    """
    url = f"{BASE_URL}/journal"
    return fetch_and_clean(url)


@tool
def get_places() -> str:
    """Get a list of venues and places in Almaty.

    Use this when the user asks about venues, locations,
    where events take place, or wants to explore places.
    """
    url = f"{BASE_URL}/places"
    return fetch_and_clean(url)


@tool
def get_event_details(event_url: str) -> str:
    """Get detailed information about a specific event.

    Use this to get full details about an event including:
    description, date, time, venue, price, and how to buy tickets.

    Args:
        event_url: The full URL of the event page (e.g., https://sxodim.com/almaty/event/...)
                   or just the path (e.g., /almaty/event/...)
    """
    # Handle relative URLs
    if event_url.startswith("/"):
        event_url = f"https://sxodim.com{event_url}"
    elif not event_url.startswith("http"):
        event_url = f"https://sxodim.com/almaty/event/{event_url}"

    return fetch_and_clean(event_url)


@tool
def search_events(query: str) -> str:
    """Search for events by keyword on sxodim.com (live web search).

    Use this when the user is looking for specific types of events
    like jazz, theater, exhibitions, comedy, etc.

    Args:
        query: Search term (e.g., 'джаз', 'театр', 'выставка', 'комедия')
    """
    url = f"{BASE_URL}/afisha?search={quote(query)}"
    content = fetch_and_clean(url)

    # Fallback to main afisha if search returns little content
    if not content or len(content) < 100:
        url = f"{BASE_URL}/afisha"
        content = fetch_and_clean(url)

    return content


@tool
def rag_search(query: str) -> str:
    """Search the knowledge base using semantic search (RAG).

    Use this for:
    - Finding detailed information about specific events
    - Searching by topic, theme, or category
    - Getting recommendations based on interests
    - Finding information that might not be on the current website pages

    This searches through pre-indexed content from sxodim.com including
    event descriptions, articles, and venue information.

    Args:
        query: What to search for (e.g., 'джаз концерты', 'выставка Дали', 'театр для детей')
    """
    rag = get_rag_instance()
    return rag.search_formatted(query)


# List of all available tools
all_tools = [
    get_events_today,
    get_events_week,
    get_events_weekend,
    get_events_month,
    get_afisha,
    get_journal_articles,
    get_places,
    get_event_details,
    search_events,
    rag_search,
]
