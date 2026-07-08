import matplotlib.pyplot as plt


def run_subplots():
    print("--- Matplotlib: Generating Subplots ---")

    categories = ['A', 'B', 'C']
    values = [10, 25, 15]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    # Bar Chart
    ax1.bar(categories, values, color=['red', 'green', 'blue'])
    ax1.set_title("Bar Chart")

    # Scatter Plot
    ax2.scatter([1, 2, 3], [5, 1, 9], color='purple')
    ax2.set_title("Scatter Plot")

    plt.tight_layout()
    plt.show()
    print("Subplots closed.\n")