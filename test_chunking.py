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

try:
    split_text("Python AI", 100, 100)

except ValueError:
    print("잘못된 Overlap 설정 테스트 통과!")

else:
    raise AssertionError("예외 처리 실패")