from embedding import EmbeddingEngine
from similarity import cosine_similarity


engine = EmbeddingEngine()

texts = [
    "인공지능을 공부하고 있습니다.",
    "AI 기술을 배우고 있습니다.",
    "오늘 치킨을 먹었습니다.",
    "머신러닝 개발자가 되고 싶습니다."
]

embeddings = engine.encode(texts)

score1 = cosine_similarity(
    embeddings[0],
    embeddings[1]
)

score2 = cosine_similarity(
    embeddings[0],
    embeddings[3]
)

print(f"AI 관련 문장 유사도: {score1:.4f}")

print(f"치킨 관련 문장 유사도: {score2:.4f}")

scores = []

for vector in embeddings[1:]:

    score = cosine_similarity(
        embeddings[0],
        vector
    )

    scores.append(score)

best_score = max(scores)

best_index = scores.index(best_score) + 1

print("가장 유사한 문장:")

print(texts[best_index])

print(f"유사도: {best_score:.4f}")