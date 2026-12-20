
import streamlit as st
import pymupdf
import json

from preprocessing import clean_text
from chunking import split_text
from metadata import create_metadata


# ========================================
# 1. 페이지 기본 설정
# ========================================

st.set_page_config(
    page_title="DocMind AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)
# ========================================
# Session State 초기화
# ========================================

if "analysis_result" not in st.session_state:

    st.session_state["analysis_result"] = None

# ========================================
# 2. 사이드바
# ========================================

with st.sidebar:

    st.title("DocMind AI")
    st.caption("Enterprise Document Intelligence")
    st.caption("Version 0.1.0")

    st.divider()

    if st.button(
        "분석 결과 초기화",
        use_container_width=True
    ):
        st.session_state["analysis_result"] = None

        st.rerun()


    st.subheader("분석 설정")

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

    st.divider()

    if st.session_state["analysis_result"] is not None: 

        st.success("분석 결과 저장됨")

    else:

        st.info("분석 대기중")


    st.subheader("System Modules")

    st.write("🟢 PDF Extraction")
    st.write("🟢 Text Preprocessing")
    st.write("🟢 Text Chunking")
    st.write("⚪ Embedding - 예정")
    st.write("⚪ FAISS - 예정")
    st.write("⚪ LLM Engine - 예정")

    st.divider()

    st.caption("Enterprise RAG System")
    st.caption("Developed with Python & Streamlit")


# ========================================
# 3. 메인 화면
# ========================================

st.title("📄 Document Analysis")

st.caption(
    "기업 문서를 분석하고 AI 질의응답을 위한 "
    "데이터를 생성합니다."
)

st.divider()

uploaded_file = st.file_uploader(
    "PDF 문서 업로드",
    type=["pdf"],
    help="분석할 PDF 문서를 선택하세요."
)


# ========================================
# 4. PDF 문서 분석
# ========================================

if uploaded_file is not None:

    result = st.session_state["analysis_result"]

    if result is not None:

        if result["source"] != uploaded_file.name:

            st.session_state["analysis_result"] = None

    st.info(f"선택된 문서: {uploaded_file.name}")

    if st.button(
        "문서 분석 실행",
        type="primary",
        use_container_width=True
    ):

        with st.spinner("문서를 분석하고 있습니다..."):

            text = ""

            try:
                with pymupdf.open(
                    stream=uploaded_file.getvalue(),
                    filetype="pdf"
                ) as document:

                    page_count = len(document)

                    for i, page in enumerate(
                        document, start=1
                    ):
                        text += f"[{i}페이지]\n"
                        text += page.get_text("text", sort=False) + "\n"

            except Exception:
                st.error("PDF 파일을 읽을 수 없습니다.")
                st.stop()

            broken_count = text.count("\ufffd")

            if broken_count > 0:
                st.warning(
                    f"문자 추출 오류가 의심되는 문자 "
                    f"{broken_count}개가 발견되었습니다."
                )

            cleaned_text = clean_text(text)

            chunks = split_text(
                cleaned_text,
                chunk_size=chunk_size,
                overlap=overlap
            )

            metadata_list = create_metadata(
                chunks,
                uploaded_file.name,
                chunk_size,
                overlap
            )

            removed_count = len(text) - len(cleaned_text)

            if len(text) > 0:
                reduction_rate = (
                    removed_count / len(text) * 100
                )
            else:
                reduction_rate = 0

            total_length = 0

            for chunk in chunks:
                total_length += len(chunk)

            if len(chunks) > 0:
                average_length = total_length / len(chunks)
            else:
                average_length = 0

            st.session_state["analysis_result"] = {
                "source": uploaded_file.name,
                "page_count": page_count,
                "text": text,
                "cleaned_text": cleaned_text,
                "chunks": chunks,
                "metadata_list": metadata_list,
                "removed_count": removed_count,
                "reduction_rate": reduction_rate,
                "average_length": average_length,
                "broken_count": broken_count,
                "chunk_size": chunk_size,
                "overlap": overlap
            }

        st.success("문서 분석 완료!")
     
    result = st.session_state["analysis_result"]

    if result is not None:

        page_count = result["page_count"]
        text = result["text"]
        cleaned_text = result["cleaned_text"]
        chunks = result["chunks"]
        metadata_list = result["metadata_list"]
        removed_count = result["removed_count"]
        reduction_rate = result["reduction_rate"]
        average_length = result["average_length"]
        broken_count = result["broken_count"]

        # ========================================
        # 5. KPI 대시보드
        # ========================================

        st.subheader("Analysis Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "PDF 페이지",
            f"{page_count:,}"
        )

        col2.metric(
            "원본 글자 수",
            f"{len(text):,}"
        )

        col3.metric(
            "전처리 글자 수",
            f"{len(cleaned_text):,}"
        )

        col4.metric(
            "Chunk 개수",
            f"{len(chunks):,}"
        )

        col5, col6, col7, col8 = st.columns(4)

        col5.metric(
            "제거된 글자 수",
            f"{removed_count:,}"
        )

        col6.metric(
            "전처리 감소율",
            f"{reduction_rate:.2f}%"
        )

        col7.metric(
            "평균 Chunk 길이",
            f"{average_length:.2f}"
        )

        col8.metric(
            "Metadata 개수",
            len(metadata_list)
        )

        max_length = 0

        for item in metadata_list:

            if item["length"] > max_length: 

                max_length = item["length"]

        st.metric(
            "최대 Chunk 길이",
            max_length
        )

        st.divider()


        # ========================================
        # 6. 분석 결과 탭
        # ========================================

        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 분석 요약",
            "📦 Chunks",
            "📄 원본 텍스트",
            "✨ 전처리 텍스트"
        ])


        # 분석 요약
        with tab1:

            st.subheader("Text Processing Report")

            st.write(
                f"분석 문서: {result['source']}"
            )

            chart_data = {
                "글자 수": [
                    len(text),
                    len(cleaned_text)
                ]
            }

            st.bar_chart(
                chart_data
            )

            st.caption(
                "그래프 순서: 원본 텍스트, 전처리 텍스트"
            )

            st.write("전처리 후 문자 유지 비율")

            if len(text) > 0:
                st.progress(
                    len(cleaned_text) / len(text)
                )
            else:
                st.progress(0)

            st.write(
            f"Chunk Size: {result['chunk_size']}"
            )

            st.write(
            f"Overlap: {result['overlap']}"
            )

            if (
            chunk_size != result["chunk_size"]
            or overlap != result["overlap"]
            ):

                st.warning(
                "분석 설정이 변경되었습니다. "
                "새로운 설정을 적용하려면 "
                "문서 분석을 다시 실행해 주세요."
                )


        # Chunk 목록
        with tab2:

            st.subheader("Document Chunks")

            st.caption(f"총 {len(chunks)}개의 Chunk")

            for item in metadata_list:

                with st.expander(
                    f"Chunk {item['chunk_id']:03d} "
                    f"| {item['length']} chars"
                ):

                    st.caption(
                        f"출처: {item['source']}"
                    )

                    st.code(item["text"], language=None)

                    st.caption(
                        f"글자 수: {item['length']}"
                    )

            json_data = json.dumps(
                metadata_list,
                ensure_ascii=False,
                indent=4
            )

            st.download_button(
                label="Metadata JSON 다운로드",
                data=json_data,
                file_name="chunks.json",
                mime="application/json"
            )


        # 원본 텍스트
        with tab3:

            st.subheader("Original Text")

            st.text_area(
                "PDF 원본 텍스트",
                value=text,
                height=400,
                disabled=True
            )


        # 전처리 텍스트
        with tab4:

            st.subheader("Processed Text")

            st.text_area(
                "전처리 결과",
                value=cleaned_text,
                height=400,
                disabled=True
            )

else:
    st.session_state["analysis_result"] = None

    st.warning("PDF 파일을 먼저 업로드해 주세요.")


# ========================================
# 7. 하단 정보
# ========================================

st.divider()

st.caption(
    "DocMind AI v0.1.0 | "
    "Enterprise Document Intelligence | "
    "Powered by Python"
)
