from document_manager import DocumentManager

manager = DocumentManager()

file_bytes = "기업 인사규정 문서".encode("utf-8")

document_id = manager.generate_document_id(
    file_bytes
)

folder = manager.get_document_folder(
    document_id
)

print("문서 ID:", document_id)
print("문서 ID 길이:", len(document_id))
print("저장 경로:", folder)
print("기존 인덱스:", manager.has_saved_index(document_id))

file_a = b"Company Policy"
file_b = b"Company Policy"

id_a = manager.generate_document_id(file_a)
id_b = manager.generate_document_id(file_b)

print("동일한 문서:", id_a == id_b)

