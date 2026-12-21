import itertools, os
Q=7
def canon(v):
    for c in v:
        if c%Q:
            inv=pow(c,-1,Q); return tuple((x*inv)%Q for x in v)
pts=sorted({canon(v) for v in itertools.product(range(Q),repeat=4) if any(v)})
def B(x,y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%Q
def lt(p,q):
    out={q}
    for t in range(Q):
        v=tuple((p[i]+t*q[i])%Q for i in range(4))
        if any(v): out.add(canon(v))
    return frozenset(out)
lines=sorted({lt(pts[i],pts[j]) for i in range(400) for j in range(i+1,400) if B(pts[i],pts[j])==0}, key=lambda s: tuple(sorted(s)))
lid={L:k for k,L in enumerate(lines)}
print('lines',len(lines))
