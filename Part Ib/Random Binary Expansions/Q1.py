import numpy as np
import matplotlib.pyplot as plt
import matplotlib

p = 2/3
n = 30
N = 2**10
numbers = np.array([])

rng = np.random.default_rng()

for i in range(N): #Generate N numbers 
    number = 0
    randomness = rng.random(n)
    for digitindex in range(n):
        if randomness[digitindex]<p:
            number+=2**(-digitindex-1)
    numbers=np.append(numbers,number)

numbers=np.sort(numbers)

x = np.linspace(0,1, num=N)
y = np.searchsorted(numbers,x)/N
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('F(x)')
plt.xlim(0, 1)
plt.ylim(0, 1)
plt.show()
