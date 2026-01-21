import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import math
import cmath

#Defining functions and their derivatives
def f(z):
    return z**3+z**2+complex(5,-4)*z+complex(1,-8)
vf = np.vectorize(f)
def fd(z):
    return 3*z**2+2*z+complex(5,-4)
vfd = np.vectorize(fd)
def fdd(z):
    return 6*z+2
def g(z):
    return z**3 + z
vg = np.vectorize(g)
def gd(z):
    return 3*z**2+1
def h(z):
    return z**2 + 2*z + 1
vh = np.vectorize(h)
def hd(z):
    return 2*z + 2

#One step of newton's method
def newton(z,func,funcd):
    return z-func(z)/funcd(z)
#Polar coordinates to cartesian
def polar(r,theta):
    return complex(r*math.cos(theta), r*math.sin(theta))
vpolar = np.vectorize(polar)
#Finding roots using Newton's method
def findroots():
    z=complex(input("Please enter the initial complex number in the form (a+bj): "))
    dif=1
    while dif>10**-5:
        newz = newton(z,func,funcd)
        dif = abs(z-newz)
        z=newz
    print(z)
    print("r = " + str(abs(z)))
#Graph image of a circle
def circle(func,vfunc):
    c=complex(input("Please enter centre of circle in the form (a+bj): "))
    r=float(input("Please enter radius of the circle r: "))
    n=1000
    
    theta=np.linspace(0, 2*math.pi, num=n+1)
    image=vfunc(c+vpolar(r,theta))

    mintheta = 2*math.pi*np.argmin(abs(image))/n

    print("At the minimum, theta = " + str(mintheta))
    print("z = " + str(c+polar(r,mintheta)))
    print("Minimum absolute value of image of z " + str(abs(func(c+polar(r,mintheta)))))

    x = image.real
    y = image.imag

    plt.plot(x, y)

    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()

    
question = input("Input f, f', g or h to decide which function to work with: ")
if question == "f":
    func=f
    vfunc=vf
    funcd=fd
elif question == "f'":
    func=fd
    vfunc=vfd
    funcd=fdd
elif question == "g":
    func=g
    vfunc=vg
    funcd=gd
elif question == "h":
    func=h
    vfunc=vh
    funcd=hd
roots = input("Input 1 to run newton's algorithm to find roots of f, and 2 to graph the image of f for a circle on the complex plane: ")
if roots == "1":
    findroots()
elif roots == "2":
    circle(func,vfunc)

