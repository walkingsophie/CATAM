import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import scipy.integrate
import math

n=1000
mu=0.5

#Defining omega and its partial derivatives for Q2
def Omr(x,y):
    return -1/(2*((x-mu)**2+y**2)**(1/2))
def Omrx(x,y):
    return (x-mu)/(2*((x-mu)**2+y**2)**(3/2))
def Omry(x,y):
    return y/(2*((x-mu)**2+y**2)**(3/2))

#Defining f and J for Q2
def f(t, y):
    return np.array([y[2],y[3],2*y[3]-Omrx(y[0],y[1]),-2*y[2]-Omry(y[0],y[1])])
def J(y):
    return 1/2*y[2]**2+1/2*y[3]**2+Omr(y[0],y[1])

r=float(input("Enter the radius a of orbit: "))
time=float(input("Enter the amount of time the calculation should run for (recommended 20): "))
v=-r+r*math.sqrt(1/(2*r**3)+1)
print("The initial speed is " + str(v))
initial = np.array([mu+r,0,0,v])
jyn = input("Do you wish to print the initial and final values of J? (y/n): ")
if jyn == "y":
    print(J(initial))
x = np.linspace(0,time, num=n)
sol = scipy.integrate.solve_ivp(f,[0,time],initial,t_eval=x,method="DOP853") #Solve the DE
if jyn == "y":
    print(J(sol.y[:,n-1]))

#Plotting
Js=np.apply_along_axis(J, 0, sol.y)
t12 = input("Do you wish to plot x against y (1), or x,y,J against time (2)? Please input 1 or 2: ")
if t12=="2":
    plt.plot(sol.t, sol.y[0], label='$x(t)$')
    plt.plot(sol.t, sol.y[1], label='$y(t)$')
    #plt.plot(sol.t, sol.y[2], label='$\dot{x}(t)$')
    #plt.plot(sol.t, sol.y[3], label='$\dot{y}(t)$')
    plt.plot(sol.t, Js, label=f'J')
    plt.xlabel('t')
elif t12=="1":
    plt.plot(sol.y[0], sol.y[1], label='position')
    plt.xlabel('x')
    plt.ylabel('y')
plt.legend()
plt.show()

