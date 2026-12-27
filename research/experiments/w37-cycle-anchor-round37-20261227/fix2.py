p='scratch/cycle-anchor-round37/solve_anchor.py'
s=open(p,encoding='utf-8').read()
old="""for i in range(n):
    for j in range(i+1,n):
        dist=min(j-i,n-(j-i))
        isadj=max(i,j)-min(i,j)==1 or {i,j}=={0,n-1}
        assert bool((adj[anch[i]]>>anch[j])&1)==isadj,(a.anchor,i,j)
"""
new="""# encoded keys store sorted vertex tuples; verify induced graph is a single cycle C_n
AS=0
for l in anch: AS|=1<<l
degs=[(adj[l]&AS).bit_count() for l in anch]
edges=sum(degs)//2
assert all(d==2 for d in degs) and edges==n,(a.anchor,anch,degs,edges)
# connected + all degree2 => C_n (simple n=4 or5)
seen={anch[0]}; stack=[anch[0]]
while stack:
    u=stack.pop()
    for v in anch:
        if v!=u and ((adj[u]>>v)&1) and v not in seen: seen.add(v); stack.append(v)
assert len(seen)==n
"""
assert old in s
s=s.replace(old,new)
open(p,'w',encoding='utf-8').write(s)
