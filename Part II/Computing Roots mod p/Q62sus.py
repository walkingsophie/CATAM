import math
from numpy.polynomial import polynomial
from itertools import repeat
from math import comb

def modpower(a,exponent,p):
    remainder=a
    prod=1
    while exponent>0:
        if exponent%2==1:
            prod=(prod*remainder)%p
            remainder=(remainder**2)%p
            exponent = (exponent-1)//2
        elif exponent%2==0:
            remainder=(remainder**2)%p
            exponent = exponent//2
    return prod

def divmod(a,b,p):
    return a*pow(b, -1, p)%p

def normalise(a):
    while a[-1] == 0:
        a.pop()
        if a == []:
            return [0]
    return a

def poly_remainder(a,b,p):
    a = normalise(a)
    b = normalise(b)
    r=a
    d=len(b)
    c=b[-1]
    while len(r) >= d and r != [0]:
        s = divmod(r[-1],c,p)
        sb = ([0]*(len(r)-d))+[(s*i)%p for i in b]
        r = [(ri - sbi)%p for ri, sbi in zip(r, sb)]
        r = normalise(r)
    return(r)

def poly_gcd(a,b,p):
    r = poly_remainder(a,b,p)
    print(a,b)
    if r == [0]:
        c=b[-1]
        return [divmod(i,c,p) for i in b]
    else:
        return poly_gcd(b,r,p)


a=2
p=7
b=[0]*(p+1)
b[1]=-1
b[p]=1
print(poly_gcd([-2,0,1],b,p))
    
    
