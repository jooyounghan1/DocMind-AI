from pathlib import Path
from document_manager import DocumentManager

manager = DocumentManager()

pdf_path = Path("data/sample.pdf")

pdf_bytes = pdf_path.read_bytes()

retriever, metadata, cached = manager.process_document(
    pdf_bytes,
    pdf_path.name
)

print("\n===== 문서 정보 =====")

print("파일 이름:", metadata["filename"])
print("페이지 수:", metadata["page_count"])
print("Chunk 개수:", metadata["chunk_count"])
print("전체 벡터 개수:", retriever.index.ntotal)

total_length = 0

for chunk in retriever.documents:
    total_length += len(chunk)

chunk_count = len(retriever.documents)

if chunk_count > 0:
    average_length = total_length / chunk_count
else:
    average_length = 0

print(f"평균 Chunk 길이: {average_length:.2f}자")
print("캐시 사용:", cached)

if cached:
    print("기존 문서를 재사용했습니다.")
else:
    print("새로운 문서를 처리했습니다.")

query = input("\n질문을 입력하세요: ")

results = retriever.search(
    query,
    top_k=3,
    min_score=0.3
)

for rank, result in enumerate(results, start=1):

    print(f"\n검색 순위: {rank}")
    print("문서:", result["text"])
    print(f"유사도: {result['score']:.4f}")