from embedding import EmbeddingEngine
from similarity import cosine_similarity


class SemanticRetriever:

    def __init__(self):

        self.engine = EmbeddingEngine()

        self.documents = []

        self.embeddings = None

    def add_documents(self, documents):

        self.documents = documents

        if not documents:
            self.embeddings = None
            return

        self.embeddings = self.engine.encode(
            documents
        )

    def search(self, query, top_k=3, min_score=0.5):

        if not self.documents or top_k <= 0:
            return []

        query_vector = self.engine.encode(
            [query]
        )[0]

        results = []

        for index, vector in enumerate(self.embeddings):

            score = cosine_similarity(
                query_vector,
                vector
            )
            if score < min_score:
                continue

            results.append({
                "index": index,
                "text": self.documents[index],
                "score": score
            })

        results.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return results[:top_k]