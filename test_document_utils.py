from document_utils import generate_document_id

id1 = generate_document_id(b"DocMind AI")
id2 = generate_document_id(b"DocMind AI")
id3 = generate_document_id(b"Python AI")

assert id1 == id2
assert id1 != id3
assert len(id1) == 64

print("모든 Document ID 테스트 통과!")