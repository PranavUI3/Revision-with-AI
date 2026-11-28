from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)

from services.embeddings import generate_embeddings
from services.vector_store import qdrant, COLLECTION


def search(question, top_k=4, video_id=None):

    q_vector = generate_embeddings([question])[0].tolist()

    query_filter = None

    if video_id:

        query_filter = Filter(
            must=[
                FieldCondition(
                    key="video_id",
                    match=MatchValue(value=video_id)
                )
            ]
        )

    result = qdrant.query_points(
        collection_name=COLLECTION,
        query=q_vector,
        query_filter=query_filter,
        limit=top_k
    )

    return result.points

from config import client, GROQ_MODEL


def ask(question, video_id=None):

    points = search(
        question,
        video_id=video_id
    )

    if not points:
        return "No relevant notes found."

    context_parts = []

    for point in points:

        info = point.payload

        context_parts.append(
            f"""
            Video: {info['title']}
            Time: {info['start_time']} seconds

            Content: {info['text']}
            """
        )

    context = "\n\n".join(context_parts)

    system_prompt = f"""
    You are an AI study assistant.

    Answer using ONLY the provided video notes.

    Use simple English.
    Explain concepts clearly.
    Do not invent information.

    If the notes do not contain the answer,
    say: I could not find this in the videos.

    Keep the answer concise.

    Video notes:
    {context}
    """

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content

    sources = "\n".join(
        f"- {p.payload['title']}: {p.payload['url']}"
        for p in points
    )

    return answer + "\n\nSources:\n" + sources


def make_quiz(topic, number=5):

    points = search(topic, top_k=5)

    if not points:
        return "No relevant notes found."

    notes = "\n\n".join(
        p.payload["text"] for p in points
    )

    prompt = f"""
    You are an experienced teacher.

    Create {number} quiz questions
    about {topic}.

    Use ONLY the notes below.

    Include the correct answer
    after each question.

    Notes:
    {notes}
    """

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5
    )

    return response.choices[0].message.content