
import streamlit as st
import pymupdf

st.title("DocMind AI")
st.write("AI 기반 문서 분석 시스템")

uploaded_file = st.file_uploader(
    "PDF 파일을 업로드하세요.",
    type=["pdf"]
)

if uploaded_file is not None:
    text = ""

    with pymupdf.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    ) as document:
        for page in document:
            text += page.get_text() + "\n"

    st.success("문서 분석 완료!")
    st.text_area("문서 내용", text, height=400)
