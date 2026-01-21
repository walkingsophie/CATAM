import numpy as np
import matplotlib.pyplot as plt
import matplotlib

def pr(x):
    if x == 1:
        return p
    if x == 0:
        return 1-p

def binary(x): #Convert x into an array of its binary digits
    return np.array([int(i) for i in bin(x)[2:].zfill(n)])

def f(x): #Define f(x) using the formula calculated
    binval = binary(int(x*2**n))
    prob=0
    for i in range(n):
        prod = 1-p
        for j in range(i):
            prod*=pr(binval[j])
        if binval[i]==0:
            prod=0
        prob += prod
    return prob

p = 3/4
n = 11

x = np.linspace(0,1, num=2**n+1)
y = np.array([])

for elem in x:
    y=np.append(y,f(elem))
    
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('F(x)')
plt.xlim(0, 1)
plt.ylim(0, 1)
plt.show()

