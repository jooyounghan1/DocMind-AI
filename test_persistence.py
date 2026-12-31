import os
import tempfile
import numpy as np

from faiss_retriever import FaissRetriever

documents = [
    "연차 휴가는 연간 15일입니다.",
    "급여는 매월 25일 지급됩니다.",
    "재택근무는 주 2회 가능합니다."
]

retriever = FaissRetriever()
retriever.add_documents(documents)

query = documents[0]

before = retriever.search(
    query,
    top_k=3,
    min_score=-1.0
)

with tempfile.TemporaryDirectory() as folder:

    retriever.save(folder)

    # 테스트 1. FAISS 파일 생성 확인
    assert os.path.exists(
        os.path.join(folder, "index.faiss")
    )

    # 테스트 2. JSON 파일 생성 확인
    assert os.path.exists(
        os.path.join(folder, "documents.json")
    )

    # 새로운 검색 객체 생성
    loaded = FaissRetriever()
    loaded.load(folder)

    # 테스트 3. 벡터 개수 확인
    assert loaded.index.ntotal == 3

    # 테스트 4. 원본 문서 일치 확인
    assert loaded.documents == documents

    # 테스트 5. 벡터 차원 확인
    assert loaded.index.d == retriever.index.d

    after = loaded.search(
        query,
        top_k=3,
        min_score=-1.0
    )

    # 테스트 6. 검색 결과 일치 확인
    assert [r["text"] for r in before] == [
        r["text"] for r in after
    ]

    # 테스트 7. 유사도 점수 일치 확인
    assert np.allclose(
        [r["score"] for r in before],
        [r["score"] for r in after],
        atol=1e-5
    )

# 테스트 8. 존재하지 않는 파일 예외 처리
with tempfile.TemporaryDirectory() as folder:
    try:
        loaded.load(folder)

    except FileNotFoundError:
        pass

    else:
        raise AssertionError("예외 처리 실패")

print("모든 Persistence 테스트 통과!")