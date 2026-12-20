import pymupdf


def extract_pdf_text(pdf_bytes):

    text = ""

    with pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
    ) as document:

        page_count = len(document)

        for i, page in enumerate(
            document, start=1
        ):

            text += f"[{i}페이지]\n"

            text += page.get_text(
                "text",
                sort=False
            ) + "\n"

    return text, page_count

def count_broken_characters(text):

    broken_count = text.count("\ufffd")

    return broken_count

if __name__ == "__main__":

    with open("data/sample.pdf", "rb") as file:

        pdf_bytes = file.read()

    text, page_count = extract_pdf_text(pdf_bytes)

    print("PDF 페이지:", page_count)

    print("전체 글자 수:", len(text))

    print(text[:300])