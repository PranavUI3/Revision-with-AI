from qdrant_client.models import (
    PointStruct,
    PayloadSchemaType
)

from services.playlist import get_playlist_videos
from services.transcript import get_transcript
from services.chunking import make_chunks
from services.embeddings import generate_embeddings
from services.vector_store import qdrant, COLLECTION, create_collection


def build_database(playlist_url):

    create_collection()

    qdrant.create_payload_index(
        collection_name=COLLECTION,
        field_name="video_id",
        field_schema=PayloadSchemaType.KEYWORD
    )

    point_id = 0

    videos = get_playlist_videos(playlist_url)

    for video in videos:

        print("Processing:", video["title"])

        snippets = get_transcript(video["video_id"])

        chunks = make_chunks(snippets)

        if not chunks:
            continue

        vectors = generate_embeddings(
            [chunk["text"] for chunk in chunks]
        )

        points = []

        for chunk, vector in zip(chunks, vectors):

            points.append(
                PointStruct(
                    id=point_id,
                    vector=vector.tolist(),
                    payload={
                        "text": chunk["text"],
                        "video_id": video["video_id"],
                        "title": video["title"],
                        "start_time": chunk["start"],
                        "url": (
                            f"https://www.youtube.com/watch?"
                            f"v={video['video_id']}&t={chunk['start']}s"
                        )
                    }
                )
            )

            point_id += 1

        if points:
            qdrant.upsert(
                collection_name=COLLECTION,
                points=points
            )

    print("Database building completed!")
    print("Total chunks:", point_id)