import streamlit as st

from faiss_retriever import FaissRetriever

st.set_page_config(
    page_title="DocMind AI",
    layout="wide"
)

st.title("DocMind AI")
st.caption("기업 문서 AI 검색 시스템")

@st.cache_resource
def load_retriever(folder):

    retriever = FaissRetriever()
    retriever.load(folder)

    return retriever

folder = st.sidebar.text_input(
    "인덱스 저장 폴더",
    value="my_vectors"
)

top_k = st.sidebar.slider(
    "검색 결과 개수",
    min_value=1,
    max_value=10,
    value=3
)

min_score = st.sidebar.slider(
    "최소 유사도",
    min_value=0.0,
    max_value=1.0,
    value=0.3
)

query = st.text_input(
    "기업 문서에 대해 질문하세요."
)

if st.button("검색"):

    if not query.strip():
        st.warning("질문을 입력하세요.")

    else:
        try:
            retriever = load_retriever(folder)

            results = retriever.search(
                query,
                top_k=top_k,
                min_score=min_score
            )

            st.write("검색된 문서 개수:", len(results))

            if not results:
                st.info("관련 문서를 찾지 못했습니다.")

            for rank, result in enumerate(
                results, start=1
            ):

                st.subheader(f"검색 결과 {rank}")

                st.write(result["text"])

                st.metric(
                    "유사도",
                    f"{result['score']:.4f}"
                )

        except FileNotFoundError:
            st.error("저장된 인덱스가 없습니다.")