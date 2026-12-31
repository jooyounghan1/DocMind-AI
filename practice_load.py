from faiss_retriever import FaissRetriever

retriever = FaissRetriever()

try:
    retriever.load(folder="my_vectors")

except FileNotFoundError:
    print("저장된 인덱스가 없습니다.")
    raise SystemExit(1)

print("불러온 벡터 개수:", retriever.index.ntotal)

print("원본 문서 개수:", len(retriever.documents) )

query = input("질문을 입력하세요: ")

results = retriever.search(
    query,
    top_k=3,
    min_score=0.3
)

for rank, result in enumerate(results, start=1):

    print(f"\n검색 순위: {rank}")
    print("문서:", result["text"])
    print(f"유사도: {result['score']:.4f}")     