from app.rag.embeddings import embed_texts
from app.rag.similarity import cosine_similarity


def semantic_search(query: str, docs: list[str], top_k: int = 3) -> list[tuple[float, str]]:
    doc_vectors = embed_texts(docs, "RETRIEVAL_DOCUMENT")
    query_vectors = embed_texts([query], "RETRIEVAL_QUERY")
    if doc_vectors is None or query_vectors is None:
        return []

    query_vector = query_vectors[0]
    scored = [
        (cosine_similarity(query_vector, vec), doc)
        for vec, doc in zip(doc_vectors, docs)
    ]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return scored[:top_k]