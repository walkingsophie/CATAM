import random
ransomseed = int(input("Input randomness seed (integer): "))
random.seed(ransomseed)
def legendre_Q1(a,p):
    remainder=a
    exponent = (p-1)//2
    prod=1
    while exponent>0:
        if exponent%2==1:
            prod=(prod*remainder)%p
            remainder=(remainder**2)%p
            exponent = (exponent-1)//2
        elif exponent%2==0:
            remainder=(remainder**2)%p
            exponent = exponent//2
    if prod == p-1:
        prod = -1
    return prod
p=10708729 
random_counter=0
first_hundred_counter=0
for i in range(100):
    randint=random.randrange(p)
    if legendre_Q1(randint,p)== 1:
        random_counter+=1
    if legendre_Q1(i+1,p)== 1:
        first_hundred_counter+=1
print(random_counter, "out of the 100 random values are quadratic residues")
print(first_hundred_counter, "out of the first 100 values are quadratic residues")

