from faiss_retriever import FaissRetriever

retriever = FaissRetriever()

documents = [
    "연차 휴가는 연간 15일입니다.",
    "급여는 매월 25일 지급됩니다.",
    "재택근무는 주 2회 가능합니다."
]

# 테스트 1. 빈 인덱스 검색
assert retriever.search("연차") == []

# 문서 등록
retriever.add_documents(documents)

# 테스트 2. 벡터 개수
assert retriever.index.ntotal == 3

# 테스트 3. 벡터 차원
assert retriever.index.d == 384

# 테스트 4. 가장 유사한 문서 검색
results = retriever.search(
    documents[0],
    top_k=2,
    min_score=-1.0
)

assert len(results) == 2
assert results[0]["text"] == documents[0]

# 테스트 5. 유사도 내림차순 정렬
assert results[0]["score"] >= results[1]["score"]

# 테스트 6. Top-K 범위 확인
results = retriever.search(
    documents[0],
    top_k=10,
    min_score=-1.0
)

assert len(results) == 3

# 테스트 7. 최소 유사도 필터링
results = retriever.search(
    documents[0],
    top_k=3,
    min_score=0.5
)

assert len(results) > 0

for result in results:
    assert result["score"] >= 0.5

# 테스트 8. 검색 결과 없음
assert retriever.search(
    documents[0],
    min_score=1.1
) == []

# 테스트 9. 잘못된 검색 조건
assert retriever.search("연차", top_k=0) == []
assert retriever.search("") == []

# 테스트 10. 빈 문서 등록
retriever.add_documents([])
assert retriever.search("연차") == []

print("모든 FAISS Retrieval 테스트 통과!")