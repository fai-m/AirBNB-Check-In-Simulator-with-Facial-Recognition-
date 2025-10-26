#Library needed to perform the dot product calculation of the two vectors
import numpy as np

#This function calculates the cosine similarity between two inputted vectors
def cosine_similarity_test(a, b):
    similarity = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))  # The exact same calculation as in the program
    # Showing the progress of each calculation
    print(f"Vector A: {a}")
    print(f"Vector B: {b}")
    print(f"Dot Product: {np.dot(a, b)}")
    print(f"Norm A: {np.linalg.norm(a)}")
    print(f"Norm B: {np.linalg.norm(b)}")
    print(f"Cosine Similarity: {similarity:.3f}")

    return similarity


# Manually defining small test vectors which can be used in a manual calculation
test_vectors = [
    (np.array([1, 0, 0]), np.array([1, 0, 0])),  # Expected similarity: 1.000
    (np.array([1, 0, 0]), np.array([-1, 0, 0])),  # Expected similarity: -1.000
    (np.array([1, 2, 3]), np.array([1, 2, 3])),  # Expected similarity: 1.000
    (np.array([1, 0, 0]), np.array([0, 1, 0])),  # Expected similarity: 0.000
]

# Running the calculations
for v1, v2 in test_vectors:
    print("\nTesting Cosine Similarity Calculation:")
    cosine_similarity_test(v1, v2)
