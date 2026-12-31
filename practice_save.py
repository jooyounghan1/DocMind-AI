from faiss_retriever import FaissRetriever

documents = [
    "연차 휴가는 연간 15일입니다.",
    "급여는 매월 25일 지급됩니다.",
    "재택근무는 주 2회 가능합니다.",
    "직원은 매년 보안 교육을 받아야 합니다.",
    "출장비는 회사에서 지원합니다."
]

retriever = FaissRetriever()

retriever.add_documents(documents)

folder = input("저장할 폴더 이름:")

retriever.save(folder=folder)

print("저장된 벡터 개수:", retriever.index.ntotal)