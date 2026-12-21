# third check: the witness is an independent set in the graph the solver was given
raw=open("H_q7.txt").read().split("\n")
n,m=[int(x) for x in raw[0].split()]
E=set()
for ln in raw[1:]:
    if ln.strip():
        a,b=[int(x) for x in ln.split()]; E.add((a,b) if a<b else (b,a))
w=[int(x) for x in open("witness_q7.txt").read().split()[1:]]
bad=[(a,b) for i,a in enumerate(w) for b in w[i+1:] if ((a,b) if a<b else (b,a)) in E]
print(f"H: n={n} m={m} |witness|={len(w)} H-edges inside witness={len(bad)}")
assert len(E)==m==8232 and len(bad)==0
# degrees
deg={}
for a,b in E: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
print("H degrees:", sorted(set(deg[i] for i in range(n))))
