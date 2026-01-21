import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import scipy.integrate
import scipy.optimize
import math

n=1000

#Defining omega and its partial derivatives
def Om(x,y):
    return -1/2*mu*((x+1-mu)**2+y**2)-1/2*(1-mu)*((x-mu)**2+y**2)-mu/((x+1-mu)**2+y**2)**(1/2)-(1-mu)/((x-mu)**2+y**2)**(1/2)
def Omx(x,y):
    return (-mu**2+mu*x+mu)/(((x+1-mu)**2+y**2)**(3/2))+(mu**2-mu*x-mu+x)/(((x-mu)**2+y**2)**(3/2))-x
def Omy(x,y):
    return (mu*y)/(((x+1-mu)**2+y**2)**(3/2))+(-mu*y+y)/(((x-mu)**2+y**2)**(3/2))-y
#Defining f and J
def f(t, y):
    return np.array([y[2],y[3],2*y[3]-Omx(y[0],y[1]),-2*y[2]-Omy(y[0],y[1])])
def J(y):
    return 1/2*y[2]**2+1/2*y[3]**2+Om(y[0],y[1])
# Omx restricted to the x axis
def Omxx(x):
    return Omx(x,0)

question = input("Enter 3 for question 3, or L for plotting Lagrange points: ")
if question == "3":
    v = float(input("Enter initial velocity: "))
    mu=0.5
    initial = np.array([0.2,0,0,v])
    time = 15
    
if question == "L":
    mu = float(input("Enter the value of mu: "))
    lagrange = input("Enter which lagrange point to start at (1-5): ")
    nudge = float(input("Enter initial nudge speed (recommended: 0.0001): "))
    #Finding Lagrange points
    if lagrange == "1":
        initial = np.array([scipy.optimize.brentq(Omxx,mu-1+10**-6,mu-10**-6),0,0,nudge])
    elif lagrange == "2":
        initial = np.array([scipy.optimize.brentq(Omxx,mu+10**-6,mu+1),0,0,nudge])
    elif lagrange == "3":
        initial = np.array([scipy.optimize.brentq(Omxx,mu-3,mu-1-10**-6),0,0,nudge])
    elif lagrange == "4":
        initial = np.array([mu-1/2,math.sqrt(3)/2,0,nudge])
    elif lagrange == "5":
        initial = np.array([mu-1/2,-math.sqrt(3)/2,0,nudge])
    time=float(input("Enter the amount of time the calculation should run for (recommended 15): "))
    
jyn = input("Do you wish to print the initial and final values of J? (y/n): ")
if jyn == "y":
    print(J(initial))
j_limit=J(initial)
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
    jbyn = input("Do you wish to plot the boundary of the allowed region? (y/n): ")
    if jbyn == "y":
        v_Om = np.vectorize(Om)
        x, y = np.meshgrid(np.linspace(-2, 2, 100),np.linspace(-2, 2, 100))
        plt.contour(x, y, v_Om(x, y), [j_limit])
plt.legend()
plt.show()


