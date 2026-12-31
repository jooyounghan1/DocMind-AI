import tempfile
from pathlib import Path

from document_manager import DocumentManager

with tempfile.TemporaryDirectory() as folder:

    manager = DocumentManager(folder)

    id_a = manager.generate_document_id(b"hello")
    id_b = manager.generate_document_id(b"hello")
    id_c = manager.generate_document_id(b"world")

    # 테스트 1. 문서 ID 길이
    assert len(id_a) == 64

    # 테스트 2. 동일 문서
    assert id_a == id_b

    # 테스트 3. 서로 다른 문서
    assert id_a != id_c

    # 테스트 4. 저장된 인덱스 없음
    assert not manager.has_saved_index(id_a)

    document_folder = Path(
        manager.get_document_folder(id_a)
    )

    document_folder.mkdir()

    # 테스트 5. FAISS 파일만 존재
    (document_folder / "index.faiss").touch()

    assert not manager.has_saved_index(id_a)

    # 테스트 6. 두 파일 모두 존재
    (document_folder / "documents.json").touch()

    assert manager.has_saved_index(id_a)

print("모든 DocumentManager 테스트 통과!")