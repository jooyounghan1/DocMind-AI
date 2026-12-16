from preprocessing import clean_text

assert clean_text("  AI  ") == "AI"
assert clean_text("Python    AI") == "Python AI"
assert clean_text("A\n\n\n\nB") == "A\n\nB"
assert clean_text("") == ""

print("모든 테스트 통과!")