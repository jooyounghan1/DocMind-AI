import json

def create_metadata(chunks, source, chunk_size, overlap):

    metadata_list = []

    for i, chunk in enumerate(chunks, start=1):

        metadata = {
            "chunk_id": i,
            "source": source,
            "text": chunk,
            "length": len(chunk),
            "chunk_size":chunk_size,
            "overlap": overlap
        }

        metadata_list.append(metadata)

    return metadata_list

def save_metadata(metadata_list, file_path):

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            metadata_list,
            file,
            ensure_ascii=False,
            indent=4
        )
    save_metadata(
        result,
        "data/chunks.json"
    )


if __name__ == "__main__":

    chunks = ["Python", "AI", "RAG"]

    result = create_metadata(
        chunks,
        "sample.pdf"
    )

    for item in result:
        print(item)
