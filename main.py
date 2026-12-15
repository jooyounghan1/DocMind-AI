from preprocessing import clean_text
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

cleaned_text = clean_text(pdf_text)

removed_count = len(pdf_text) - len(cleaned_text)

if len(pdf_text) > 0:
    reduction_rate = removed_count / len(pdf_text) * 100
else:
    reduction_rate = 0


print(cleaned_text)

print(f"전처리 이전 글자 수: {len(pdf_text)}")
print(f"전처리 이후 글자 수: {len(cleaned_text)}")
print(f"제거된 글자 수 : {removed_count}")
print(f"전처리 감소율: {reduction_rate:.2f}%")

with open("data/cleaned.txt", "w", encoding="utf-8") as file:
    file.write(cleaned_text)

print("전처리 결과 저장 완료!")

print("PDF 분석 및 전처리 완료!")
