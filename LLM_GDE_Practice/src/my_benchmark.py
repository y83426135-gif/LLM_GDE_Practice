import numpy as np


def sphere(x):
    x = np.asarray(x)
    return np.sum(x**2)


def rastrigin(x):
    x = np.asarray(x)
    d = len(x)
    return 10 * d + np.sum(x**2 - 10 * np.cos(2 * np.pi * x))


if __name__ == "__main__":
    x0 = np.zeros(10)
    x1 = np.ones(10)

    print("sphere(0) =", sphere(x0))
    print("sphere(1) =", sphere(x1))
    print("rastrigin(0) =", rastrigin(x0))
    print("rastrigin(1) =", rastrigin(x1))
