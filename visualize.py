# visualize.py

import matplotlib.pyplot as plt
from nsga2 import nsga2


def plot_pareto():
    pareto = nsga2()

    f1 = [p[1] for p in pareto]
    f2 = [p[2] for p in pareto]

    plt.figure()
    plt.scatter(f1, f2)
    plt.xlabel("Objective 1")
    plt.ylabel("Objective 2")
    plt.title("Pareto Front (NSGA-II)")
    plt.grid()

    plt.savefig("pareto_plot.png")
    plt.show()


if __name__ == "__main__":
    plot_pareto()
