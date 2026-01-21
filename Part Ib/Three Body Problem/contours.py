import numpy as np
import matplotlib.pyplot as plt
import matplotlib

mu=float(input("Enter a value for mu: "))

def Om(x,y):
    return -1/2*mu*((x+1-mu)**2+y**2)-1/2*(1-mu)*((x-mu)**2+y**2)-mu/((x+1-mu)**2+y**2)**(1/2)-(1-mu)/((x-mu)**2+y**2)**(1/2)

v_Om = np.vectorize(Om)    

x, y = np.meshgrid(np.linspace(-2, 2, 100),np.linspace(-2, 2, 100))
n = int(input("Enter the number of contour lines (recommended 1000): "))
fig, ax = plt.subplots(1)
ax.contour(x, y, v_Om(x, y), n, vmin=-10)
plt.show()
