import numpy as np


def cosine_similarity(vector1, vector2):

    dot_product = np.dot(
        vector1,
        vector2
    )

    norm1 = np.linalg.norm(vector1)

    norm2 = np.linalg.norm(vector2)

    if norm1 == 0 or norm2 == 0:

        return 0.0

    similarity = dot_product / (
        norm1 * norm2
    )

    return float(similarity)