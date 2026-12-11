from app.core.log_setup import setup_logging
from app.rag.embeddings import embed_texts
from app.rag.retriever import semantic_search

DOCS = [
    "Python is a beginner-friendly programming language used for AI and web development.",
    "Imran Khan captained Pakistan to win the 1992 Cricket World Cup.",
    "To make biryani, cook rice and spiced chicken together on low heat.",
    "RAG lets a language model answer questions using your own documents.",
    "Heavy rain is expected in Lahore tomorrow, so carry an umbrella.",
]

QUERIES = [
    "How do I start learning to code?",
    "Which captain lifted a famous trophy?",
    "What food can I prepare tonight?",
    "Do I need a raincoat?",
]


def keyword_score(query: str, doc: str) -> int:
    q_words = set(query.lower().replace("?", "").split())
    d_words = set(doc.lower().replace(".", "").replace(",", "").split())
    return len(q_words & d_words)


def show_vector() -> None:
    vectors = embed_texts(["Hello world"])
    if vectors is None:
        print("Embedding nahi mili")
        return
    vec = vectors[0]
    print("Numbers ki ginti:", len(vec))
    print("Pehle 5 numbers:", vec[:5])


def compare_searches() -> None:
    for query in QUERIES:
        print("\nSawal:", query)

        best_kw = max(DOCS, key=lambda d: keyword_score(query, d))
        print("  Keyword search :", keyword_score(query, best_kw), "|", best_kw)

        results = semantic_search(query, DOCS, top_k=1)
        if results:
            score, doc = results[0]
            print(f"  Semantic search: {score:.2f} | {doc}")


def main() -> None:
    setup_logging()
    print("=== 1. Ek embedding kaisi dikhti hai ===")
    show_vector()
    print("\n=== 2. Keyword vs Semantic search ===")
    compare_searches()


if __name__ == "__main__":
    main()