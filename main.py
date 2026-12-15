import pymupdf


def read_pdf(file_path):
    text = ""

    with pymupdf.open(file_path) as document:
        print("전체 페이지수:", len(document))
        print(f"이 PDF 문서는 총 {len(document)}페이지입니다.")
        for i, page in enumerate(document, start=1):
            text += f"[{i}페이지]\n"
            text += page.get_text() + "\n"

    return text


pdf_text = read_pdf("data/sample.pdf")

print(pdf_text)
print(f"전체 글자 수 : {len(pdf_text)}")
print("PDF 분석 완료!")
