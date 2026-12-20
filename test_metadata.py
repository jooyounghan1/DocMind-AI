from metadata import create_metadata

chunks = ["Python", "AI", "RAG"]

result = create_metadata(
    chunks,
    "sample.pdf",
    500,
    50
)

assert len(result) == 3
assert result[0]["chunk_id"] == 1
assert result[0]["source"] == "sample.pdf"
assert result[0]["text"] == "Python"
assert result[0]["length"] == 6
assert result[0]["chunk_size"] == 500
assert result[0]["overlap"] == 50 

empty_result = create_metadata(
    [],
    "sample.pdf",
    500,
    50
)

assert empty_result == []

print("모든 Metadata 테스트 통과!")