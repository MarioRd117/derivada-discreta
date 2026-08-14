import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return x**2

x = np.linspace(-10, 10, 1000)

def df(f):
    h=0.000001
    return (f(x + h) - f(x)) / h

y = f(x)
plt.plot(x, y, 'b')
plt.plot(x, df(f), 'r')
plt.grid()
plt.show()