import os 
import hashlib
import json

from pdf_parser import extract_pdf_text
from preprocessing import clean_text
from chunking import split_text
from faiss_retriever import FaissRetriever

class DocumentManager:

    def __init__(self, base_folder="vector_store"):
        self.base_folder = base_folder

        os.makedirs(
            self.base_folder,
            exist_ok=True
        )        

    def generate_document_id(self, file_bytes):

        return hashlib.sha256(
            file_bytes
        ).hexdigest()

    def get_document_folder(self, document_id):

        return os.path.join(
            self.base_folder,
            document_id
        )

    def has_saved_index(self, document_id):

        folder = self.get_document_folder(
            document_id
        )

        index_path = os.path.join(
            folder,
            "index.faiss"
        )

        documents_path = os.path.join(
            folder,
            "documents.json"
        )

        return(
            os.path.isfile(index_path)
            and os.path.isfile(documents_path)
        )

    def get_metadata_path(self, document_id):
        folder = self.get_document_folder(document_id)

        return os.path.join(folder, "metadata.json")

    def process_document(self, pdf_bytes, filename):

        document_id = self.generate_document_id(pdf_bytes)

        folder = self.get_document_folder(document_id)

        metadata_path = self.get_metadata_path(document_id)

        retriever = FaissRetriever()

        # 기존 인덱스가 있는 경우
        if (
            self.has_saved_index(document_id)
            and os.path.isfile(metadata_path)
        ):
            retriever.load(folder)

            with open(metadata_path, "r", encoding="utf-8") as f:
                metadata = json.load(f)

            metadata["filename"] = filename

            return retriever, metadata, True

        # 새로운 PDF인 경우
        text, page_count = extract_pdf_text(pdf_bytes)

        cleaned_text = clean_text(text)

        # 페이지 번호 표시를 제외한 실제 텍스트 확인
        import re

        content = re.sub(
            r"\[\d+페이지\]", "", cleaned_text
        ).strip()

        if not content:
            raise ValueError("PDF에서 텍스트를 추출할 수 없습니다.")

        chunks = split_text(
            cleaned_text,
            chunk_size=300,
            overlap=50
        )

        retriever.add_documents(chunks)

        retriever.save(folder)

        metadata = {
            "document_id": document_id,
            "filename": filename,
            "page_count": page_count,
            "chunk_count": len(chunks),
            "chunk_size": 300,
            "overlap": 50
        }

        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(
                metadata,
                f,
                ensure_ascii=False,
                indent=4
            )

        return retriever, metadata, False