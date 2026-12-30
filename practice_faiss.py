from faiss_retriever import FaissRetriever


documents = [
    "연차 휴가는 연간 15일입니다.",
    "급여는 매월 25일 지급됩니다.",
    "재택근무는 주 2회 가능합니다.",
    "직원은 매년 보안 교육을 받아야 합니다.",
    "출장비는 회사에서 지원합니다."
]


retriever = FaissRetriever()

retriever.add_documents(documents)

print("등록된 벡터 개수:", retriever.index.ntotal)

query = input("질문을 입력하세요: ")

results = retriever.search(query, top_k=3)


for rank, result in enumerate(results, start=1):

    print(f"\n검색 순위: {rank}")
    print("문서 내용:", result["text"])
    print(f"유사도: {result['score']:.4f}")