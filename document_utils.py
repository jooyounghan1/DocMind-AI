import hashlib

def generate_document_id(pdf_bytes):

    document_id = hashlib.sha256(
        pdf_bytes
    ).hexdigest()

    return document_id
