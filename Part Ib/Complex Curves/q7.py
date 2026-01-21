import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import math
import cmath

#Define f,g,z
def f(z):
    return z**3+z**2+complex(5,-4)*z+complex(1,-8)
vf = np.vectorize(f)
def g(z):
    return z**3 + z
vg = np.vectorize(g)
def h(z):
    return z**2 + 2*z + 1
vh = np.vectorize(h)
def polar(r,theta):
    return complex(r*math.cos(theta), r*math.sin(theta))
vpolar = np.vectorize(polar)

#Define curvature of image of a circular domain under a function
def curvature(domain,vfunc,n):
    spacing = 2*math.pi/n
    grad = np.gradient(vfunc(domain),spacing)
    ggrad = np.gradient(grad,spacing)
    curv =(grad.real*ggrad.imag-grad.imag*ggrad.real)/(abs(grad)**3)
    return curv

#Calculate total curvatures for values of r for a function and return it as an array
def cumulcurv(vfunc,init, fin, n):
    nt=1000
    r = np.linspace(init, fin, n)
    curv = np.zeros(n)
    for i in range(n):
        theta=np.linspace(0, 2*math.pi, num=nt+1)
        spacing = 2*math.pi/nt
        domain=vpolar(r[i],theta)
        arclength=abs(np.gradient(vfunc(domain)))
        curv[i]=sum(arclength*curvature(domain,vfunc,nt))
    return curv

question = input("Input f, g or h to decide which function to graph: ")
if question == "f":
    vfunc=vf
elif question == "g":
    vfunc=vg
elif question == "h":
    vfunc=vh
init=0.001
fin=3
n=500
y = cumulcurv(vfunc,init, fin, n)
r = np.linspace(init, fin, n)
plt.plot(r, y)
plt.xlabel('r')
plt.ylabel('Total curvature')
plt.show()

