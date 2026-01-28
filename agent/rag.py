"""
RAG (Retrieval-Augmented Generation) module for Almaty Events Agent.
Uses Chroma vector store for semantic search through pre-indexed content.
"""

from pathlib import Path
from langchain_openai import OpenAIEmbeddings

try:
    from langchain_chroma import Chroma
except ImportError:
    from langchain_community.vectorstores import Chroma


class RAGSearch:
    """RAG search using Chroma vector store."""

    def __init__(self, persist_dir: str = "./chroma_db"):
        """Initialize RAG search.

        Args:
            persist_dir: Path to Chroma database directory
        """
        self.persist_dir = persist_dir
        self.vector_store = None
        self.retriever = None
        self._loaded = False

    def load(self) -> bool:
        """Load the vector store.

        Returns:
            True if loaded successfully, False otherwise
        """
        if self._loaded:
            return True

        if not Path(self.persist_dir).exists():
            return False

        try:
            embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
            self.vector_store = Chroma(
                persist_directory=self.persist_dir,
                embedding_function=embeddings,
            )
            self.retriever = self.vector_store.as_retriever(
                search_type="similarity",
                search_kwargs={"k": 5}
            )
            self._loaded = True
            return True
        except Exception as e:
            print(f"Error loading RAG: {e}")
            return False

    def search(self, query: str, k: int = 5) -> list[dict]:
        """Search for relevant documents.

        Args:
            query: Search query
            k: Number of results to return

        Returns:
            List of search results with content and metadata
        """
        if not self._loaded:
            if not self.load():
                return []

        try:
            docs = self.retriever.invoke(query)
            results = []
            for doc in docs[:k]:
                results.append({
                    "content": doc.page_content[:1000],  # Truncate content
                    "title": doc.metadata.get("title", ""),
                    "url": doc.metadata.get("url", ""),
                    "category": doc.metadata.get("category", ""),
                    "date": doc.metadata.get("date", ""),
                    "price": doc.metadata.get("price", ""),
                    "venue": doc.metadata.get("venue", ""),
                })
            return results
        except Exception as e:
            return [{"error": str(e)}]

    def search_formatted(self, query: str, k: int = 5) -> str:
        """Search and return formatted results.

        Args:
            query: Search query
            k: Number of results to return

        Returns:
            Formatted string with search results
        """
        results = self.search(query, k)

        if not results:
            return f"No results found for '{query}' in the knowledge base."

        if "error" in results[0]:
            return f"Error searching: {results[0]['error']}"

        output = f"Found {len(results)} relevant results for '{query}':\n\n"

        for i, r in enumerate(results, 1):
            output += f"--- Result {i} ---\n"
            if r["title"]:
                output += f"Title: {r['title']}\n"
            if r["category"]:
                output += f"Category: {r['category']}\n"
            if r["date"]:
                output += f"Date: {r['date']}\n"
            if r["venue"]:
                output += f"Venue: {r['venue']}\n"
            if r["price"]:
                output += f"Price: {r['price']}\n"
            if r["url"]:
                output += f"URL: {r['url']}\n"
            output += f"\nContent:\n{r['content']}\n\n"

        return output


# Global RAG instance (lazy loaded)
_rag_instance = None


def get_rag_instance(persist_dir: str = "/Users/agytaimukhatai/agytai/sxodim/chroma_db") -> RAGSearch:
    """Get or create RAG instance.

    Args:
        persist_dir: Path to Chroma database

    Returns:
        RAGSearch instance
    """
    global _rag_instance
    if _rag_instance is None:
        _rag_instance = RAGSearch(persist_dir)
    return _rag_instance
