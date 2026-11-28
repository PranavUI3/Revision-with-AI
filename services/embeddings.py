from sentence_transformers import SentenceTransformer

embed_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def generate_embeddings(texts):

    vectors = embed_model.encode(texts)

    return vectors