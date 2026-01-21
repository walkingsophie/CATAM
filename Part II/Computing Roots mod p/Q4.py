p=65537
a=int(input("Enter value of a: "))
a_squares = []
generator=3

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
r_i = []
for k in range(16):
    r=0
    for i in range(len(r_i)):
        r += r_i[i]*2**i
    base = modpower(generator,r,p)
    predicted = modpower(base,2**(15-k),p)
    actual = modpower(a,2**(15-k),p)
    if actual==predicted:
        r_i.append(0)
    else:
        r_i.append(1)
    
r=0
for i in range(len(r_i)):
    r += r_i[i]*2**i
print(modpower(generator,int(r/2),p))
