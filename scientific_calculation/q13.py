import numpy as np
import matplotlib.pyplot as plt
x =np .linspace(0,10,50)
y1=x**2
y2=np.sqrt(x)
fig,axis=plt.subplots()
axis.plot(x,y1,label="y1=x**2")
axis.plot(x,y2,label="y2=np.sqrt(x)")
axis.legend()
plt.show()