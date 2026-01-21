import numpy as np
import math
import matplotlib.pyplot as plt
import matplotlib

def f(x,y): ##Returns value of f
    return -16*y+15*math.exp(-x)

def anal(x): ##Returns value of analytic solution
    return math.exp(-x)-math.exp(-16*x)

def euler(step_count, h, f): ##Returns list of values of the steps of the Euler Method
    y = [0]
    for step in range(step_count):
        y.append(y[step]+h*f(h*step,y[step]))
    return y

def rk4(step_count, h, f): ##Returns list of values of the steps of the RK4 Method
    y = [0]
    for step in range(step_count):
        k1=h*f(h*step,y[step])
        k2=h*f(h*step+h/2,y[step]+k1/2)
        k3=h*f(h*step+h/2,y[step]+k2/2)
        k4=h*f(h*step+h,y[step]+k3)
        y.append(y[step]+1/6*(k1+2*k2+2*k3+k4))
    return y

h=float(input("Enter h: "))
step_count=int(input("Enter step count: "))

##Precalculating array of values with the different methods
Y_euler = euler(step_count,h,f)
Y_RK4 = rk4(step_count,h,f)
x = np.linspace(0,h*step_count, num=step_count+1)
Y_anal = np.array([])
for elem in x:
    Y_anal=np.append(Y_anal,anal(elem))

def Question1(): 
    for n in range(step_count+1):
        print(n*h,Y_euler[n],anal(n*h),Y_euler[n]-anal(n*h))

def Question3(): 
    plt.plot(x, Y_euler,label="Euler",alpha=0.5)
    plt.plot(x, Y_anal,label="Analytic",alpha=0.8)
    plt.plot(x, Y_RK4,label="RK4",alpha=0.5)
    plt.xlim(0, h*step_count)
    plt.ylim(0, 1)
    plot("x","y")

def Question4():
    hlist=[]
    euler_errorlist=[]
    rk4_errorlist=[]
    for k in range(16):
        h=0.1/(2**k)
        step_count=2**k
        hlist.append(h)
        euler_errorlist.append(abs(euler(step_count,h,f)[-1]-anal(0.1)))
        rk4_errorlist.append(abs(rk4(step_count,h,f)[-1]-anal(0.1)))
    plt.xlabel('h')
    plt.ylabel('Error')
    plt.loglog(hlist, euler_errorlist,label="Euler")
    plt.loglog(hlist, rk4_errorlist,label="RK4")
    plt.gca().invert_xaxis()
    plot("h","Error")

def plot(x,y):
    plt.xlabel(x)
    plt.ylabel(y)
    plt.legend()
    plt.show()

question_no=input("Enter Question Number (1, 3 or 4): ")
if question_no=="1":
    Question1()
if question_no=="3":
    Question3()
if question_no=="4":
    print("The output of Question 4 is not effected by the values of h and step count.")
    Question4()
