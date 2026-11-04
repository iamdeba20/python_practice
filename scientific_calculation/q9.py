import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar

def f(x):
    return x**2 -4*x +5

result=minimize_scalar(f)
x=np.linspace(0,5,100)
y=f(x)
plt.plot(x,y,label="f(x)=x**2 -4x +5")
plt.xlabel("xaxis")
plt.ylabel("yaxis")
plt.legend()
plt.show()
print(result)