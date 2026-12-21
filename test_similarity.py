import numpy as np

from similarity import cosine_similarity


a = np.array([1, 0])
b = np.array([1, 0])
c = np.array([0, 1])
d = np.array([-1, 0])
zero = np.array([0, 0])


assert np.isclose(
    cosine_similarity(a, b), 1.0
)

assert np.isclose(
    cosine_similarity(a, c), 0.0
)

assert np.isclose(
    cosine_similarity(a, d), -1.0
)

assert cosine_similarity(a, zero) == 0.0

print("모든 Similarity 테스트 통과!")