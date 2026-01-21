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

def f(x,n): #Define f(x) using the formula calculated with n binary digits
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

n = 15
p = 3/4
c = 9/16

x = np.linspace(-2**(-4),+2**(-4), num=2**(n-4)+1)
y = np.array([])

for elem in x:
    y=np.append(y,((f(c+elem,n)-f(c,n))/(elem)))
    
plt.plot(x, y)
plt.xlabel('$\delta$')
plt.ylabel('$(F(c+\delta)-F(c))/\delta$')
plt.xlim(-2**(-4), +2**(-4))
plt.ylim(0, 3)
plt.show()
