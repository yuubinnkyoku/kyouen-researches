import itertools, json
q=7
def canon(v):
    for x in v:
        if x%q:
            inv=pow(int(x),-1,q); return tuple((inv*y)%q for y in v)
    raise ValueError
pts=sorted({canon(v) for v in itertools.product(range(q),repeat=4) if any(v)})
B=lambda x,y:(x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%q
chart={}
for i in range(len(pts)):
    x=pts[i]
    if i!=0 and x[2]!=0:
        inv=pow(x[2],-1,q); chart[i]=((x[3]*inv)%q,((x[0]*inv)%q,(x[1]*inv)%q))
Hpp=json.load(open("sub_map_q7.json"))["sub_to_board"]
order=sorted(range(len(Hpp)), key=lambda k:(chart[Hpp[k]][1], chart[Hpp[k]][0]))
nl={o:k for k,o in enumerate(order)}
edges=[tuple(int(z) for z in ln.split()) for ln in open("H_q7_sub.txt").read().split("\n")[1:] if ln.strip()]
with open("H_q7_sub_fib.txt","w") as f:
    f.write(f"{len(order)} {len(edges)}\n")
    for a,b in edges: f.write(f"{nl[a]} {nl[b]}\n")
print("H_q7_sub_fib written", len(order), len(edges))
