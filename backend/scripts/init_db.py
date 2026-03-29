import json
import os
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

# Move execution out of module imports so script runs when called
def setup_qdrant():
    print("Connecting to Qdrant...")
    client = QdrantClient("localhost", port=6333)
    
    COLLECTION_NAME = "bhagavad_gita"
    
    # Try creating collection, recreate if needed
    try:
        client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE),
        )
        print(f"Collection {COLLECTION_NAME} initialized.")
    except Exception as e:
        print(f"Error creating collection: {e}")
        return

    print("Loading embedder model...")
    embedder = SentenceTransformer("all-MiniLM-L6-v2")
    
    # Load JSON
    script_dir = os.path.dirname(__file__)
    data_path = os.path.join(script_dir, "..", "data", "gita.json")
    
    print(f"Loading data from {data_path}...")
    with open(data_path, "r", encoding="utf-8") as f:
        gita_data = json.load(f)
        
    print(f"Encoding {len(gita_data)} verses...")
    
    # Create text representations for encoding
    texts = [f"{item['translation']} {item['commentary']}" for item in gita_data]
    vectors = embedder.encode(texts).tolist()
    
    points = [
        PointStruct(
            id=idx,
            vector=vector,
            payload={
                "chapter": item["chapter"],
                "verse": item["verse"],
                "translation": item["translation"],
                "commentary": item["commentary"],
                "themes": item["themes"]
            }
        )
        for idx, (vector, item) in enumerate(zip(vectors, gita_data))
    ]
    
    print("Uploading to Qdrant...")
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )
    print("Data ingested successfully!")

if __name__ == "__main__":
    setup_qdrant()
