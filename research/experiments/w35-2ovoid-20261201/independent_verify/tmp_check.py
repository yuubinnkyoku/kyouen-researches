Q=5;N=4
g=[[4,2,1,1],[3,1,3,2],[3,1,4,1],[3,4,1,1]]
def B(x,y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%Q
def norm(v):
    for c in v:
        if c:
            inv=pow(c,Q-2,Q); return tuple((d*inv)%Q for d in v)
    raise ValueError
import itertools
pts=[]
for v in itertools.product(range(Q),repeat=N):
    for c in v:
        if c: pts.append(norm(v)); break
pts=sorted(set(pts)); IDX={p:i for i,p in enumerate(pts)}
def app(v): return tuple(sum(g[i][j]*v[j] for j in range(N))%Q for i in range(N))
perm=[IDX[norm(app(pts[p]))] for p in range(156)]
print("bijection:",sorted(perm)==list(range(156)))
cs=set(); bad=0
for i in range(156):
    for j in range(156):
        a_=B(pts[perm[i]],pts[perm[j]]); b_=B(pts[i],pts[j])
        if b_==0:
            if a_: bad+=1
        else: cs.add(a_*pow(b_,Q-2,Q)%Q)
print("ratios:",sorted(cs),"| zero violations:",bad)
