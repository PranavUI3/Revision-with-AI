from qdrant_client import QdrantClient
from qdrant_client.models import (
    VectorParams,
    Distance,
    PointStruct
)

qdrant = QdrantClient(path="youtube_db")

COLLECTION = "youtube_notes"

def create_collection():

    if qdrant.collection_exists(COLLECTION):
        return

    qdrant.create_collection(
        collection_name=COLLECTION,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )