import os 
import hashlib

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