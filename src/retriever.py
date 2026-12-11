import faiss
from sentence_transformers import SentenceTransformer


class Retriever:
    def __init__(self, records: list[dict]):
        self.records = records
        self.model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        vectors = self.model.encode(
            [record["text"] for record in records], normalize_embeddings=True
        )
        # Unit-length vectors give cosine similarity with inner product.
        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)

    def search(self, question: str, top_k: int = 3, threshold: float = 0.30) -> list[dict]:
        vector = self.model.encode([question], normalize_embeddings=True)
        scores, positions = self.index.search(vector, min(top_k, len(self.records)))
        return [
            self.records[position]
            for score, position in zip(scores[0], positions[0])
            if score >= threshold
        ]
