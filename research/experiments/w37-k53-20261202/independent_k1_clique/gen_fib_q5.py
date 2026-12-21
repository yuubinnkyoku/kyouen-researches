import itertools
q=5
def canon(v):
    for x in v:
        if x%q:
            inv=pow(int(x),-1,q); return tuple((inv*y)%q for y in v)
    raise ValueError
pts=sorted({canon(v) for v in itertools.product(range(q),repeat=4) if any(v)})
B=lambda x,y:(x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%q
H=[j for j in range(len(pts)) if j!=0 and B(pts[0],pts[j])!=0]
fib={}
for lab,pi in enumerate(H):
    x=pts[pi]; inv=pow(x[2],-1,q)
    fib.setdefault(((x[0]*inv)%q,(x[1]*inv)%q),[]).append(lab)
order=[]
for u in sorted(fib):
    order += fib[u]
nl={o:i for i,o in enumerate(order)}
edges=[tuple(int(z) for z in ln.split()) for ln in open("H_q5.txt").read().split("\n")[1:] if ln.strip()]
with open("H_q5_fib.txt","w") as f:
    f.write(f"{len(order)} {len(edges)}\n")
    for a,b in edges: f.write(f"{nl[a]} {nl[b]}\n")
print("q5 fibres", len(fib), "sizes", sorted({len(v) for v in fib.values()}))
