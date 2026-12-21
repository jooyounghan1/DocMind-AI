import pymupdf

from pdf_parser import (
    extract_pdf_text,
    count_broken_characters
)


with pymupdf.open() as document:

    page = document.new_page()

    page.insert_text(
        (72, 72),
        "DocMind AI Test"
    )

    pdf_bytes = document.tobytes()


text, page_count = extract_pdf_text(pdf_bytes)

assert page_count == 1

assert "DocMind AI Test" in text

assert count_broken_characters("Python") == 0

assert count_broken_characters("AI\ufffd") == 1

print("모든 PDF Parser 테스트 통과!")