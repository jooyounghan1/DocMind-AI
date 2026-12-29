from practice_retrieval import retriever, documents

filtered_results = retriever.search(
    documents[0],
    top_k=3,
    min_score=0.5
)

assert len(filtered_results) > 0

for result in filtered_results:
    assert result["score"] >= 0.5

empty_results = retriever.search(
    documents[0],
    top_k=3,
    min_score=1.1
)

assert len(empty_results) == 0

print("최소 유사도 필터링 테스트 통과!")