
import streamlit as st
import pymupdf

from preprocessing import clean_text
from chunking import split_text

st.set_page_config(
    page_title="DocMind AI",
    page_icon="📄",
    layout="wide"
)

st.title("DocMind AI")
st.write("기업 문서 분석 및 AI 질의응답 시스템")

uploaded_file = st.file_uploader(
    "PDF 파일을 업로드하세요.",
    type=["pdf"]
)

st.subheader("텍스트 분할 설정")

chunk_size = st.slider(
    "Chunk Size",
    min_value=100,
    max_value=1000,
    value=500,
    step=100
)

overlap = st.slider(
    "Overlap",
    min_value=0,
    max_value=min(200, chunk_size - 10),
    value=50,
    step=10
)

if uploaded_file is not None:
    if st.button("문서 분석 실행"):

        text = ""

        with pymupdf.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        ) as document:

            page_count = len(document)

            for i, page in enumerate(document, start=1):
                text += f"[{i}페이지]\n"
                text += page.get_text() + "\n"

        cleaned_text = clean_text(text)

        chunks = split_text(
            cleaned_text,
            chunk_size=chunk_size,
            overlap=overlap
        )

        st.success("문서 분석 완료!")

        col1,col2,col3 = st.columns(3)

        col1.metric("PDF 페이지", page_count)
        col2.metric("글자 수", len(cleaned_text))
        col3.metric("Chunk 개수", len(chunks))

        st.metric("전처리 이전 글자 수", len(text))

        removed_count = len(text) - len(cleaned_text)

        total_length = 0

        for chunk in chunks:
            total_length += len(chunk)

        if len(chunks) > 0:
            average_length = total_length / len(chunks)
        else:
            average_length = 0

        st.metric(
            "평균 Chunk 글자 수",
            f"{average_length:.2f}"
        )

        st.metric("제거된 글자 수", removed_count)

        st.subheader("분할된 텍스트")

        for i, chunk in enumerate(chunks, start=1):
            with st.expander(f"Chunk {1}"):
                st.write(chunk)
                st.write(f"글자 수: {len(chunk)}")

else:
    st.warning("PDF 파일을 먼저 업로드 해주세요.")
