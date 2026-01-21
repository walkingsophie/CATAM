import numpy as np
import math
import matplotlib.pyplot as plt
import matplotlib

def f(t,y,gamma,omega): ##Returns value of f
    return [y[1],-gamma*y[1]-y[0]+math.sin(omega*t)]

def anal(t,gamma,omega): ##Returns value of analytic solution
    return math.exp(-gamma/2*t)*((omega*gamma)/(omega**2*gamma**2+(omega**2-1)**2)*math.cos(math.sqrt(4-gamma**2)*t/2)+(2*(omega**2-1)+gamma**2)/(omega**2*gamma**2+(omega**2-1)**2)*(omega)/(math.sqrt(4-gamma**2))*math.sin(math.sqrt(4-gamma**2)*t/2))-(gamma*omega)/(omega**2*gamma**2+(omega**2-1)**2)*math.cos(omega*t)+(1-omega**2)/(omega**2*gamma**2+(omega**2-1)**2)*math.sin(omega*t)

def rk4(step_count, h, f, gamma, omega): ##Returns list of values of the steps of the RK4 Method
    y = [[0,0]]
    for step in range(step_count):
        k1=np.multiply(h,f(h*step,y[step],gamma,omega))
        k2=np.multiply(h,f(h*step+h/2,y[step]+k1/2,gamma,omega))
        k3=np.multiply(h,f(h*step+h/2,y[step]+k2/2,gamma,omega))
        k4=np.multiply(h,f(h*step+h,y[step]+k3,gamma,omega))
        y.append(y[step]+1/6*(k1+2*k2+2*k3+k4))
    return y

h=float(input("Enter h: "))
step_count=int(input("Enter step count: "))

def Question6():
    gamma=float(input("Enter gamma: "))
    omega=float(input("Enter omega: "))
    #omega=math.sqrt(3)
    Y_RK4=rk4(step_count, h, f, gamma, omega)
    for n in range(step_count+1):
        print(n*h,Y_RK4[n][0],anal(n*h,gamma,omega),Y_RK4[n][0]-anal(n*h,gamma,omega))

def Question7():
    omega=float(input("Enter omega: "))
    x = np.linspace(0,h*step_count, num=step_count+1)
    Y_RK4_025=np.array(rk4(step_count, h, f, 0.25, omega))
    Y_RK4_05=np.array(rk4(step_count, h, f, 0.5, omega))
    Y_RK4_1=np.array(rk4(step_count, h, f, 1, omega))
    Y_RK4_19=np.array(rk4(step_count, h, f, 1.9, omega))
    plt.plot(x, Y_RK4_025[:,0],label="Gamma=0.25",alpha=0.5)
    plt.plot(x, Y_RK4_05[:,0],label="Gamma=0.5",alpha=0.5)
    plt.plot(x, Y_RK4_1[:,0],label="Gamma=1",alpha=0.5)
    plt.plot(x, Y_RK4_19[:,0],label="Gamma=1.9",alpha=0.5)
    plt.legend()
    plt.xlabel('t')
    plt.ylabel('y')
    plt.xlim(0, h*step_count)
    plt.show()


question_no=input("Enter Question Number (6 or 7): ")
if question_no=="6":
    Question6()
if question_no=="7":
    Question7()

