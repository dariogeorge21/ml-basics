import matplotlib.pyplot as plt

def histogram_plot():
    marks = [60, 65, 70, 75, 80, 80, 90, 95]

    plt.hist(marks, bins=5)

    plt.show()