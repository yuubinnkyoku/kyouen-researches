import time, random
from sympy import Matrix, QQ

def randmat(n, seed=0):
    rng = random.Random(seed)
    return [[rng.randint(0,1) for _ in range(n)] for _ in range(n)]

for n in (30, 60):
    M = randmat(n)
    t=time.time(); r = Matrix(M).rank(); print("n=",n,"sympy rank",r,"secs",round(time.time()-t,3))

# sanity: sympy rank of small known matrix
print(Matrix([[1,2],[2,4]]).rank())
