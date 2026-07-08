import pandas as pd


def run_structures_demo():
    print("--- Pandas: Data Structures ---")

    # Series (1D)
    ages = pd.Series([25, 30, 35], index=["Alice", "Bob", "Charlie"])
    print("Pandas Series:")
    print(ages)

    # DataFrame (2D)
    data = {
        "Name": ["Alice", "Bob", "Charlie"],
        "Role": ["Dev", "Designer", "Manager"],
        "Salary": [80000, 75000, 90000]
    }
    df = pd.DataFrame(data)
    print("\nPandas DataFrame:")
    print(df, "\n")