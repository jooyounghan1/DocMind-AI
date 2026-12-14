import pymupdf


def read_pdf(file_path):
    text = ""

    with pymupdf.open(file_path) as document:
        for page in document:
            text += page.get_text() + "\n"

    return text


pdf_text = read_pdf("data/sample.pdf")

print(pdf_text)
