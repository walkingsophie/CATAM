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
p=int(input("Enter base to find quadratic non-residue in: "))  
i=1
while legendre_Q2(i,p) != -1:
    i+=1
print(i)
