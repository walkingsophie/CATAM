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
    if r == [0]:
        c=b[-1]
        return [divmod(i,c,p) for i in b]
    else:
        return poly_gcd(b,r,p)

def poly_xnmx_gcd(n,b,p):
    b = normalise(b)
    d = len(b)
    a = list(repeat(0, d))
    a[d-1]=1
    n-=(d-1)
    while True:
        if n%1000000==0:
            print("Turning polynomial into product of linear factors,",n,"operations left")
        a = poly_remainder(a,b,p)
        while n>0 and n != 2 and len(a)<d:
            a.insert(0,0)
            n-=1
        if n==2:
            a.insert(0,p-1)
            a.insert(0,0)
            n=0
        if n<=0:
            return poly_gcd(a,b,p)

def poly_xnm1_gcd(n,b,p):
    b = normalise(b)
    d = len(b)
    a = list(repeat(0, d))
    a[d-1]=1
    n-=(d-1)
    while True:
        if n%1000000==0:
            print("Attempting factorisation,",n,"operations left")
        a = poly_remainder(a,b,p)
        while n>1 and len(a)<d:
            a.insert(0,0)
            n-=1
        if n==1:
            a.insert(0,p-1)
            n=0
        if n<=0:
            return poly_gcd(a,b,p)

def poly_add_v(a,v,p):
    b=[]
    for i in range(len(a)):
        k=0
        for j in range(len(a)-i):
            k+=comb(j+i,i)*(v**(j))*(a[j+i])
            k%=p
        b.append(k)
    return b

def remove_factor(a,factor,p):
    out=[]
    last=0
    a = list(reversed(a))
    for elem in a:
        out.append((elem+last)%p)
        last=(((elem+last)*factor)%p)
    if out[-1]!=0:
        print("If you are seeing this, something has gone wrong with the program")
    out.pop()
    out = list(reversed(out))
    return(out)

def input_poly():
    return [int(x) for x in input("Enter coefficients of the polynomial in order of increasing power separated by spaces: ").split()]

p = int(input("Enter p: "))
qno=input("Which Question do you wish to do? (6, 7, or 8): ")
if qno == "6":
    a = [int(x) for x in input("Enter coefficients of the first polynomial in order of increasing power separated by spaces: ").split()]
    b = [int(x) for x in input("Enter coefficients of the second polynomial in order of increasing power separated by spaces: ").split()]
    gcd = poly_gcd(a,b,p)
    print('+'.join('{1}*x^{0}'.format(*k) for k in enumerate(gcd)))
elif qno == "7":
    a = [-int(input("Enter integer to take the square root of: ")),0,1]
    linear_poly = poly_xnmx_gcd(p,a,p)
    v=0
    while len(linear_poly)>2:
        linear_poly=poly_add_v(linear_poly,v,p)
        half_fac = poly_xnm1_gcd(int((p-1)/2),linear_poly,p)
        if half_fac != [1]:
            linear_poly=half_fac
        linear_poly=poly_add_v(linear_poly,-v,p)
        v+=1
    print(p-linear_poly[0],"is a square root of",-a[0],"mod",p)
elif qno == "8":
    rootlist=[]
    a = input_poly()
    full_lin=poly_xnmx_gcd(p,a,p)
    while len(full_lin)>2:
        v=0
        linear_poly=full_lin
        while len(linear_poly)>2:
            linear_poly=poly_add_v(linear_poly,v,p)
            half_fac = poly_xnm1_gcd(int((p-1)/2),linear_poly,p)
            if half_fac != [1]:
                linear_poly=half_fac
            linear_poly=poly_add_v(linear_poly,-v,p)
            v+=1
        print(p-linear_poly[0],"is a root")
        rootlist.append(p-linear_poly[0])
        full_lin=remove_factor(full_lin,-linear_poly[0],p)
    if len(full_lin) == 0:
        print("No roots")
    else:
        print(p-full_lin[0],"is a root")
        rootlist.append(-full_lin[0])
        print("Root list:", rootlist)
    

