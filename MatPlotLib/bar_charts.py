import matplotlib.pyplot as plt

def bar_chart():
    subjects = ["Python", "Java", "C++"]

    students = [120, 80, 50]

    plt.bar(subjects, students)

    plt.show()