import streamlit as st

from document_manager import DocumentManager

st.set_page_config(
    page_title="DocMind AI",
    layout="wide"
)

st.title("DocMind AI")
st.caption("기업 문서 지능형 검색 시스템")

manager = DocumentManager()

uploaded_file = st.sidebar.file_uploader(
    "PDF 파일 업로드",
    type=["pdf"]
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

if uploaded_file is None:

    st.session_state.pop("pdf_search", None)

    st.info("PDF 파일을 업로드하세요.")

    st.stop()

pdf_bytes = uploaded_file.getvalue()

document_id = manager.generate_document_id(pdf_bytes)

saved = st.session_state.get("pdf_search")

if saved is None or saved["document_id"] != document_id:

    st.session_state.pop("pdf_search", None)

    try:
        with st.spinner("문서를 처리하고 있습니다..."):

            retriever, metadata, cached = (
                manager.process_document(
                    pdf_bytes,
                    uploaded_file.name
                )
            )

            st.session_state["pdf_search"] = {
                "document_id": document_id,
                "retriever": retriever,
                "metadata": metadata,
                "cached": cached
            }

    except Exception as e:

        st.error(f"문서 처리 오류: {e}")

        st.stop()

saved = st.session_state["pdf_search"]

retriever = saved["retriever"]
metadata = saved["metadata"]
cached = saved["cached"]

if cached:
    st.success("기존 FAISS 인덱스를 불러왔습니다.")
else:
    st.success("새로운 FAISS 인덱스를 생성했습니다.")

col1, col2, col3, col4 = st.columns(3)

col1.metric("파일 이름", uploaded_file.name)
col2.metric("페이지 수", metadata["page_count"])
col3.metric("Chunk 개수", metadata["chunk_count"])

if cached:
    col4.metric("캐시 상태", "HIT")
else:
    col4.metric("캐시 상태", "MISS")
    
st.divider()

query = st.text_input(
    "문서에 대해 질문하세요."
)

if st.button("검색"):

    if not query.strip():

        st.warning("질문을 입력하세요.")

    else:

        results = retriever.search(
            query,
            top_k=top_k,
            min_score=min_score
        )

        st.write("검색된 문서 개수:", len(results))

        if not results:

            st.info("관련 문서를 찾지 못했습니다.")

        for rank, result in enumerate(results, start=1):

            with st.expander(
                f"검색 결과 {rank}",
                expanded=(rank == 1)
            ):

                st.write(result["text"])

                st.metric(
                    "유사도",
                    f"{result['score']:.4f}"
                )