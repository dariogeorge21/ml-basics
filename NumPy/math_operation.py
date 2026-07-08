import numpy as np


def run_math_demo():
    print("--- NumPy: Math Operations ---")

    a = np.array([10, 20, 30])
    b = np.array([1, 2, 3])

    # Vectorized Addition
    print(f"Addition ({a} + {b}): {a + b}")

    # Dot Product
    dot_product = np.dot(a, b)
    print(f"Dot Product: {dot_product}\n")