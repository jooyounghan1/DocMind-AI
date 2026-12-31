import os 
import json
import faiss
import numpy as np

from embedding import EmbeddingEngine


class FaissRetriever:

    def __init__(self):
        self.engine = EmbeddingEngine()
        self.documents = []
        self.index = None

    def add_documents(self, documents):

        self.documents = list(documents)
        self.index = None

        if not self.documents:
            return

        vectors = self.engine.encode(self.documents)

        vectors = np.array(
            vectors,
            dtype=np.float32
        )

        faiss.normalize_L2(vectors)

        dimension = vectors.shape[1]

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(vectors)

    def search(self, query, top_k=3, min_score=0.5):

        if self.index is None or top_k <= 0:
            return []

        if not query.strip():
            return []

        query_vector = self.engine.encode([query])

        query_vector = np.array(
            query_vector,
            dtype=np.float32
        )

        faiss.normalize_L2(query_vector)

        top_k = min(top_k, len(self.documents))

        scores, indices = self.index.search(
            query_vector,
            top_k
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index < 0:
                continue

            if score < min_score:
                continue
            
            results.append({
                "index": int(index),
                "text": self.documents[index],
                "score": float(score)
            })

        return results

    def save(self, folder="vector_store"):

        if self.index is None:
            raise ValueError("저장할 인덱스가 없습니다.")

        os.makedirs(folder, exist_ok=True)

        index_path = os.path.join(
            folder, "index.faiss"
        )

        documents_path = os.path.join(
            folder, "documents.json"
        )

        faiss.write_index(
            self.index,
            index_path
        )

        with open(
            documents_path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.documents,
                f,
                ensure_ascii=False,
                indent=4
            )

        print("인덱스 저장 완료!")

    def load(self, folder="vector_store"):

        index_path = os.path.join(
            folder, "index.faiss"
        )

        documents_path = os.path.join(
            folder, "documents.json"
        )

        if not os.path.exists(index_path):
            raise FileNotFoundError(index_path)

        if not os.path.exists(documents_path):
            raise FileNotFoundError(documents_path)

        index = faiss.read_index(index_path)

        with open(
            documents_path,
            "r",
            encoding="utf-8"
        ) as f:

            documents = json.load(f)

        if index.ntotal != len(documents):
            raise ValueError(
                "벡터 개수와 문서 개수가 일치하지 않습니다."
            )

        self.index = index
        self.documents = documents

        print("인덱스 불러오기 완료!")