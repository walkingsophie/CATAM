import math

def f(x):
    return 2*x-3*math.sin(x)+5

upper = -3*math.pi/4
lower = -5*math.pi/4
iterations = 0

while upper-lower>0.5*10**-5:
    iterations += 1
    middle = (upper+lower)/2
    if f(middle) > 0:
        upper = middle
    else:
        lower = middle
    print(lower,upper)
print(middle, iterations)
