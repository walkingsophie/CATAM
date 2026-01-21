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
        t = modpower(a,s,p)
        m = power
        r = modpower(a,(s+1)/2,p)
        while True:
            if t == 0:
                return 0
            if t == 1:
                return r
            k=t
            i=0
            while k != 1:
                k = (k**2)%p
                i+=1
            c=modpower(b,2**(m-i-1),p)
            m=i
            b=(c**2)%p
            t=(t*b)%p
            r=(r*c)%p

    else:
        return 0

p=int(input("What is the modulus p? "))  
n=1
while legendre_Q2(n,p) != -1:
    n+=1
print(n, "is a quadradic non-residue mod", p)
power,s=decompose(p)
b=modpower(n,s,p)
choice = input("To calculate all quadratic residues between 1 and 20, input 1. To find a specific square root, input 2. ")
if choice == "1":
    for a in range(1,21):
        sqrta=findsqrt(a,b,s,power,p)
        if sqrta != 0:
            print(a,"has square root",sqrta)
        else:
            print(a,"is a quadratic non-residue.")
elif choice == "2":
    a=int(input("What number do you wish to find the square root of? "))
    if a==0:
        print(0,"has square root",0)
    else:
        sqrta=findsqrt(a,b,s,power,p)
        if sqrta != 0:
            print(a,"has square root",sqrta)
        else:
            print(a,"is a quadratic non-residue.")
else:
    print("Invalid input")
        
