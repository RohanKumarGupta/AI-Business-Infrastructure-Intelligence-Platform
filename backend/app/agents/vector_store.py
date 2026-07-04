"""
Vector Store (ChromaDB)
------------------------
Manages embeddings for market trends and reports.
Enables semantic search across stored analysis data.
Uses ChromaDB for local, zero-config vector storage.
"""

import logging
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

# Lazy-initialize ChromaDB client
_client = None
_collection = None


def _get_collection():
    """Get or create the ChromaDB collection."""
    global _client, _collection
    if _collection is None:
        try:
            import chromadb
            from app.core.config import settings

            _client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)
            _collection = _client.get_or_create_collection(
                name="business_intelligence",
                metadata={"hnsw:space": "cosine"},
            )
            logger.info("ChromaDB collection initialized")
        except ImportError:
            logger.warning("ChromaDB not installed – vector search disabled")
            return None
        except Exception as e:
            logger.warning(f"ChromaDB init failed: {e} – vector search disabled")
            return None
    return _collection


def store_embeddings(
    documents: List[str],
    metadatas: List[Dict[str, Any]],
    ids: List[str],
) -> bool:
    """
    Store documents with metadata in the vector store.

    Args:
        documents: List of text documents to embed
        metadatas: List of metadata dictionaries
        ids: List of unique IDs for each document

    Returns:
        True if stored successfully, False otherwise
    """
    collection = _get_collection()
    if collection is None:
        return False

    try:
        collection.upsert(
            documents=documents,
            metadatas=metadatas,
            ids=ids,
        )
        logger.info(f"Stored {len(documents)} documents in vector store")
        return True
    except Exception as e:
        logger.error(f"Failed to store embeddings: {e}")
        return False


def semantic_search(
    query: str,
    n_results: int = 5,
    filter_metadata: Optional[Dict] = None,
) -> List[Dict[str, Any]]:
    """
    Search for documents semantically similar to the query.

    Args:
        query: Natural language search query
        n_results: Number of results to return
        filter_metadata: Optional metadata filter

    Returns:
        List of matching documents with scores
    """
    collection = _get_collection()
    if collection is None:
        return []

    try:
        kwargs = {
            "query_texts": [query],
            "n_results": n_results,
        }
        if filter_metadata:
            kwargs["where"] = filter_metadata

        results = collection.query(**kwargs)

        # Format results
        formatted = []
        if results and results["documents"]:
            for i, doc in enumerate(results["documents"][0]):
                formatted.append({
                    "document": doc,
                    "metadata": results["metadatas"][0][i] if results["metadatas"] else {},
                    "distance": results["distances"][0][i] if results["distances"] else 0,
                    "id": results["ids"][0][i] if results["ids"] else "",
                })

        return formatted
    except Exception as e:
        logger.error(f"Semantic search failed: {e}")
        return []


def store_project_analysis(project_id: int, project_name: str, analysis_text: str, doc_type: str) -> bool:
    """
    Convenience method to store a project's analysis in the vector store.

    Args:
        project_id: Project ID
        project_name: Project name
        analysis_text: The text analysis to store
        doc_type: Type of document (market_analysis, cost_analysis, feasibility, report)
    """
    return store_embeddings(
        documents=[analysis_text],
        metadatas=[{
            "project_id": str(project_id),
            "project_name": project_name,
            "doc_type": doc_type,
        }],
        ids=[f"{doc_type}_{project_id}"],
    )
