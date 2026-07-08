import matplotlib.pyplot as plt


def run_basic_plot():
    print("--- Matplotlib: Generating Basic Plot ---")
    print("Check your taskbar for the plot window!")

    x = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]

    plt.figure(figsize=(6, 4))
    plt.plot(x, y, marker='o', linestyle='-', color='b', label='Growth')
    plt.title("Basic Line Plot")
    plt.xlabel("Time")
    plt.ylabel("Value")
    plt.legend()
    plt.grid(True)

    # plt.show() halts execution until the window is closed
    plt.show()
    print("Basic plot closed.\n")