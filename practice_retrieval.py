from retrieval import SemanticRetriever


documents = [
    "연차 휴가는 연간 15일입니다.",
    "휴가 신청은 최소 3일 전에 해야 합니다.",
    "급여는 매월 25일에 지급됩니다.",
    "재택근무는 주 2회 가능합니다.",
    "보안 교육은 매년 필수입니다.",
    "출장 비용은 회사에서 지원합니다."
]

retriever = SemanticRetriever()

retriever.add_documents(documents)

query = input("질문을 입력하세요: ")

top_k = int(input("검색할 문서 개수: "))

results = retriever.search(
    query,
    top_k=top_k
)

print("검색 결과 개수:",len(documents) )

for rank, result in enumerate(results, start=1):

    print(f"\n검색 순위: {rank}")

    print("문서:", result["text"])

    print(f"유사도: {result['score']:.4f}")

if results: 
    best_result = results[0]

    print("\n===== 가장 유사한 문서 =====")
    print("문서 내용:", best_result["text"])

    print(f"유사도: {best_result['score']:.4f}")
else:
    print("검색 결과가 없습니다.")