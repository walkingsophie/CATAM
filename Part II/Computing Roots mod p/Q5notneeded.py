import math
def legendre_Q2(a,n):
    if a==n:
        return 0
    if a==1:
        return 1
    if (a>n):
        return legendre_Q2(a%n,n)
    elif a%2==0:
        if n%8 == 1 or n%8 == 7:
            return legendre_Q2(a//2,n)
        elif n%8 == 3 or n%8 == 5:
            return -legendre_Q2(a//2,n)
        else:
            return 0
    return legendre_Q2(n,a)*(-1)**((n-1)*(a-1)//4)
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
def decompose(p):
    p=p-1
    a=0
    while p%2==0:
        p = p // 2
        a+=1
    return a,p
def findsqrt(a,b,s,power,p):
    if legendre_Q2(a,p) == 1:
        apow=modpower(a,s,p)
        for i in range(2**power):
            bpow=modpower(b,i,p)
            if bpow==apow:
                r=i
        return((modpower(b,r/2,p)*modpower(a,p-1-(s-1)/2,p))%p)
    else:
        return 0
        
p=10708729  
n=1
power,s=decompose(p)
while legendre_Q2(n,p) != -1:
    n+=1
print(n, "is a quadradic non-residue mod", p)
b=modpower(n,s,p)
for a in range(1,21):
    sqrta=findsqrt(a,b,s,power,p)
    print(a,sqrta,modpower(sqrta,2,p))
        
