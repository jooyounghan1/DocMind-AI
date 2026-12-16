from chunking import split_text

assert split_text("ABCDEFGHIJ", 4, 0) == [
    "ABCD", "EFGH", "IJ"
]

assert split_text("ABCDEFGH", 4, 2) == [
    "ABCD", "CDEF", "EFGH"
]

assert split_text("") == []
assert split_text("AI") == ["AI"]

print("모든 Chunking 테스트 통과!")
