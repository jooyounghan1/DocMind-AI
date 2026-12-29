from pdf_parser import extract_pdf_text
from preprocessing import clean_text
from chunking import split_text
from metadata import create_metadata
from retrieval import SemanticRetriever


with open("data/sample.pdf", "rb") as file:

    pdf_bytes = file.read()


text, page_count = extract_pdf_text(pdf_bytes)

cleaned_text = clean_text(text)

chunks = split_text(
    cleaned_text,
    chunk_size=300,
    overlap=50
)

metadata_list = create_metadata(
    chunks,
    "sample.pdf",
    300,
    50
)

print("PDF 페이지:", page_count)
print("Chunk 개수:", len(chunks))


retriever = SemanticRetriever()

retriever.add_documents(chunks)


query = input("\n질문을 입력하세요: ")

results = retriever.search(
    query,
    top_k=3
)


for rank, result in enumerate(results, start=1):

    item = metadata_list[result["index"]]

    print(f"\n검색 순위: {rank}")

    print("출처:", item["source"])

    print("Chunk ID:", item["chunk_id"])

    print(f"유사도: {result['score']:.4f}")

    print("내용:", result["text"])