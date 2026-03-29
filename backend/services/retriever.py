import os
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.http.models import Filter, FieldCondition, MatchValue

qdrant = QdrantClient("localhost", port=6333)
embedder = SentenceTransformer("all-MiniLM-L6-v2")

def get_relevant_verses(query: str, category: str, top_k: int = 3):
    """
    Retrieves the most semantically relevant Bhagavad Gita verses using a 
    pre-trained SentenceTransformer model, with metadata filtering.
    """
    try:
        query_vector = embedder.encode(query).tolist()

        # We construct a filter to enforce retrieving verses related to the category 
        # (Though we can also search without strict metadata filtering for broader themes).
        # We will use 'Should' so that if no exact matches exist, we still get the best semantic fit.
        search_result = qdrant.query_points(
            collection_name="bhagavad_gita",
            query=query_vector,
            query_filter=Filter(
                should=[
                    FieldCondition(
                        key="themes",
                        match=MatchValue(value=category)
                    )
                ]
            ),
            limit=top_k
        )

        return [hit.payload for hit in search_result.points]

    except Exception as e:
        print(f"Retrieval Error: {e}")
        return []
