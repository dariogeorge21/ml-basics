import pandas as pd


def run_manipulation_demo():
    print("--- Pandas: Data Manipulation ---")

    data = {
        "Name": ["Alice", "Bob", "Charlie", "David"],
        "Score": [85, 92, np.nan, 88]  # Introducing a missing value using numpy
    }
    import numpy as np  # Needed just for the NaN value above

    df = pd.DataFrame(data)

    # Handling missing data
    df_cleaned = df.fillna(0)  # Replace NaN with 0
    print("Filled Missing Data:")
    print(df_cleaned)

    # Filtering data
    high_scorers = df_cleaned[df_cleaned["Score"] > 85]
    print("\nFiltered (Score > 85):")
    print(high_scorers, "\n")