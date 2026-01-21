import math
import random
ransomseed = int(input("Input randomness seed (integer): "))
random.seed(ransomseed)
def bernoulli(p):
    if random.random() < p:
        return 1
    else:
        return 0

def reachable(edges,matching,u):
    V = set()
    W = {u}
    W_old = set()
    parents = dict()
    while W != W_old:
        W_old = W.copy()
        for i in W:
            for j in range(2*n):
                if edges[i][j] == 1 and not ((i,j) in matching):
                    V.add(j)
                    if j not in parents:
                         parents[j]=i
        for i in V:
            for j in range(2*n):
                if (i,j) in matching:
                    W.add(j)
                    if j not in parents:
                        parents[j]=i
    return V, parents, len(W)
    

def find_matching(n,p):
    #edge initailisation
    edges = [[bernoulli(p) for i in range(2*n)] for j in range(2*n)]
    for i in range(2*n):
        for j in range(2*n):
            if (i-j)%2 == 0:
                edges[i][j]=0
            if i>j:
                edges[i][j]=edges[j][i]

    matching = set()
    B = set()

    for i in range(0,2*n,2):
        V, parents, w = reachable(edges,matching,i)
        if V - B == set():
            return False, w
            
        else:
            for j in V - B:
                pointer = j
                path = set()
                while pointer != i:
                    k = parents[pointer]
                    path.add((pointer,k))
                    path.add((k,pointer))
                    pointer = k
                matching = set(matching).symmetric_difference(path)
                B.add(j)
                break
    return True, n
question=input("Enter which question to do (5 or 6): ")
if question=="5":
    n=60
    for i in range(7):
        p = 0.05*(i+1)
        print("The value of p being tested is","%.2f" % p)
        matchcount=0
        total=0
        for k in range(20):
            match, size = find_matching(n,p)
            if match:
                matchcount +=1
            else:
                total += size
        if matchcount != 20:
            average = total/(20-matchcount)
            print("The average size of the blocking set is", average)
        print("The number of matches found is", matchcount)
        

    for i in range(7):
        p = (0.1+0.3*i)*math.log(n)/n
        j = (0.1+0.3*i)
        print("The value of p being tested is "+"%.1f" % j+"*log(n)/n")
        matchcount=0
        total=0
        for k in range(20):
            match, size = find_matching(n,p)
            if match:
                matchcount +=1
            else:
                total += size
        if matchcount != 20:
            average = total/(20-matchcount)
            print("The average size of the blocking set is", average)
        print("The number of matches found is", matchcount)
if question=="6":
    n=40
    p=float(input("Enter value of p probability: "))
    r=int(input("Enter number of graphs to test: "))
    matchcount=0
    for i in range(r):
        if i%100==0 and i!=0:
            print(i,"graphs tested")
        match, size = find_matching(n,p)
        if match:
                matchcount +=1
    print("The number of matches found is", matchcount)
