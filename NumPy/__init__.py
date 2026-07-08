import numpy as np


def run_creation_demo():
    print("--- NumPy: Array Creation ---")

    # 1D Array with arange
    range_array = np.arange(0, 10, 2)
    print(f"1D Arange:\n{range_array}")

    # 2D Array
    two_d_array = np.array([[1, 2, 3], [4, 5, 6]])
    print(f"\n2D Array (Shape {two_d_array.shape}):\n{two_d_array}")

    # 3D Array initialized with zeros
    three_d_zeros = np.zeros((2, 3, 3))
    print(f"\n3D Array Zeros (Shape {three_d_zeros.shape}):\n{three_d_zeros}\n")