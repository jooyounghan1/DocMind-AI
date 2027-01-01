import tempfile
from pathlib import Path

import pymupdf

from document_manager import DocumentManager


# 테스트용 PDF 생성
with pymupdf.open() as pdf:
    page = pdf.new_page()

    page.insert_text(
        (72, 72),
        "Employees receive 15 days of annual leave."
    )

    pdf_bytes = pdf.tobytes()


with tempfile.TemporaryDirectory() as folder:

    manager = DocumentManager(folder)

    # 테스트 1. 새로운 PDF 처리
    retriever, metadata, cached = manager.process_document(
        pdf_bytes,
        "test.pdf"
    )

    assert cached is False

    # 테스트 2. 메타데이터 검증
    assert metadata["page_count"] == 1
    assert metadata["chunk_count"] > 0
    assert metadata["filename"] == "test.pdf"

    # 테스트 3. 벡터 개수 검증
    assert retriever.index.ntotal == metadata["chunk_count"]

    # 테스트 4. 저장 파일 검증
    document_id = metadata["document_id"]

    document_folder = Path(
        manager.get_document_folder(document_id)
    )

    assert (document_folder / "index.faiss").is_file()
    assert (document_folder / "documents.json").is_file()
    assert (document_folder / "metadata.json").is_file()

    # 테스트 5. 동일한 PDF 재사용
    loaded, loaded_metadata, cached = manager.process_document(
        pdf_bytes,
        "test.pdf"
    )

    assert cached is True

    # 테스트 6. 저장 전후 데이터 비교
    assert loaded.documents == retriever.documents
    assert loaded.index.ntotal == retriever.index.ntotal

    # 테스트 7. 파일 이름 변경 후 재사용
    _, renamed_metadata, cached = manager.process_document(
        pdf_bytes,
        "renamed.pdf"
    )

    assert cached is True
    assert renamed_metadata["document_id"] == document_id
    assert renamed_metadata["filename"] == "renamed.pdf"

    # 테스트 8. 실제 의미 기반 검색
    results = loaded.search(
        "How many days of annual leave?",
        top_k=1,
        min_score=0.3
    )

    assert len(results) == 1
    assert "15 days" in results[0]["text"]

    # 테스트 9. 텍스트 없는 PDF 처리
    with pymupdf.open() as empty_pdf:
        empty_pdf.new_page()
        empty_bytes = empty_pdf.tobytes()

    try:
        manager.process_document(
            empty_bytes,
            "empty.pdf"
        )
    except ValueError:
        pass
    else:
        raise AssertionError("빈 PDF 예외 처리 실패")


print("모든 PDF Manager 통합 테스트 통과!")