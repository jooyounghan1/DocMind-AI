from sentence_transformers import SentenceTransformer


class EmbeddingEngine:

    def __init__(self):

        self.model = SentenceTransformer(
            "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )

    def encode(self, texts):

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings

if __name__ == "__main__":

    engine = EmbeddingEngine()

    texts = [
        "인공지능을 공부하고 있습니다.",
        "AI 기술을 배우고 있습니다.",
        "오늘 치킨을 먹었습니다."
    ]

    embeddings = engine.encode(texts)

    print("문장 개수:", len(texts))

    print("Embedding Shape:", embeddings.shape)

    print("벡터 차원:", embeddings.shape[1])

    print("첫 번째 벡터:")

    print(embeddings[0][:10])