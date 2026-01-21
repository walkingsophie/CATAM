import numpy as np
import math
import matplotlib.pyplot as plt
import matplotlib

def f(t,y,delta): ##Returns value of f
    return [y[1],-(delta**3)*y[1]*(y[0]**2)-y[0]+math.sin(t)]

def rk4(step_count, h, f, delta): ##Returns list of values of the steps of the RK4 Method
    y = [[0,0]]
    for step in range(step_count):
        k1=np.multiply(h,f(h*step,y[step],delta))
        k2=np.multiply(h,f(h*step+h/2,y[step]+k1/2,delta))
        k3=np.multiply(h,f(h*step+h/2,y[step]+k2/2,delta))
        k4=np.multiply(h,f(h*step+h,y[step]+k3,delta))
        y.append(y[step]+1/6*(k1+2*k2+2*k3+k4))
    return y


h=1/1000
step_count=60*1000
delta=1

x = np.linspace(0,h*step_count, num=step_count+1)
Y_RK4_025=np.array(rk4(step_count, h, f, 0.25))
Y_RK4_05=np.array(rk4(step_count, h, f, 0.5))
Y_RK4_1=np.array(rk4(step_count, h, f, 1))
Y_RK4_20=np.array(rk4(step_count, h, f, 20))
plt.plot(x, Y_RK4_025[:,0],label="Delta=0.25",alpha=0.5)
plt.plot(x, Y_RK4_05[:,0],label="Delta=0.5",alpha=0.5)
plt.plot(x, Y_RK4_1[:,0],label="Delta=1",alpha=0.5)
plt.plot(x, Y_RK4_20[:,0],label="Delta=20",alpha=0.5)


plt.legend()
plt.xlabel('t')
plt.ylabel('y')
plt.xlim(0, h*step_count)
plt.show()

