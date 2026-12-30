import faiss
import numpy as np

from embedding import EmbeddingEngine


class FaissRetriever:

    def __init__(self):
        self.engine = EmbeddingEngine()
        self.documents = []
        self.index = None

    def add_documents(self, documents):

        self.documents = list(documents)
        self.index = None

        if not self.documents:
            return

        vectors = self.engine.encode(self.documents)

        vectors = np.array(
            vectors,
            dtype=np.float32
        )

        faiss.normalize_L2(vectors)

        dimension = vectors.shape[1]

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(vectors)

    def search(self, query, top_k=3, min_score=0.5):

        if self.index is None or top_k <= 0:
            return []

        if not query.strip():
            return []

        query_vector = self.engine.encode([query])

        query_vector = np.array(
            query_vector,
            dtype=np.float32
        )

        faiss.normalize_L2(query_vector)

        top_k = min(top_k, len(self.documents))

        scores, indices = self.index.search(
            query_vector,
            top_k
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index < 0:
                continue

            if score < min_score:
                continue
            
            results.append({
                "index": int(index),
                "text": self.documents[index],
                "score": float(score)
            })

        return results