import sys, os, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
ev={j:pr for pr,js in M.E_var.items() for j in js}
mmv={j:ab for ab,j in M.MM_var.items()}
def typ(j):
    if j in M.pvar: return 'PAIR'
    if j in ev: return 'Eo' if ev[j] not in M.O6 else 'E0'
    if j in mmv: return 'MM'
    if j in M.ZVars: return 'Z'
    if j in M.svars: return 'S'
    return '?'
# point classes
pairq={}
for q,p in enumerate(M.pairs):
    for x in p['d2_points']: pairq[x]=q
deg={p:sum(1 for j in range(372) if p in M.h1[j] or p in M.h2[j]) for p in range(400)}
MMp=set(p for p in M.D2 if deg[p]==7)
OTp=set(p for p in M.D2 if deg[p]==8 and p not in pairq)
D6p=set(p for p in M.D2 if deg[p]==6)
D1=set(M.D1); PAIRp=set(pairq)
classes={'D1':D1,'pair':PAIRp,'MMp':MMp,'OTp':OTp,'D6p':D6p}
dem={'D1':1,'pair':2,'MMp':2,'OTp':2,'D6p':2}
for t in ['PAIR','S','E0','Eo','MM','Z']:
    c=collections.Counter()
    for j in range(372):
        if typ(j)!=t: continue
        for cn,ps in classes.items():
            n=sum(1 for p in ps if p in M.h1[j] or p in M.h2[j])
            if n: c[(cn,n)]+=1
    print(t,'point-class counts per line:',dict(c))

# generate line-local identity for each line j and each point class C: sum eqs over pts = h1[j]capC union h2[j]capC
idents=[]
for j in range(372):
    for cn,ps in classes.items():
        pts=sorted(ps & (set(M.h1[j])|set(M.h2[j])))
        if not pts: continue
        w=collections.Counter()
        for p in pts:
            for l in range(372):
                if p in M.h1[l] or p in M.h2[l]: w[l]+=1
        rhs=sum(dem[cn] for p in pts)
        assert w[j]==len(pts), (j,cn,w[j],len(pts))
        # pattern by type/weight
        pat=collections.Counter()
        for l,wt in w.items():
            if l==j: continue
            pat[(typ(l),wt)]+=1
        idents.append(dict(j=j,jtype=typ(j),pointclass=cn,npts=len(pts),pts=pts,rhs=rhs,w={str(k):v for k,v in sorted(w.items())},pattern=sorted(pat.items())))
# summarize distinct (jtype,pointclass,npts,pattern)
summ=collections.Counter(tuple((i['jtype'],i['pointclass'],i['npts'],tuple(i['pattern']))) for i in idents)
print('\nDistinct line-local identity families:',len(summ))
for key,n in sorted(summ.items(),key=lambda kv:(kv[0][0],kv[0][1],-kv[0][2])):
    print(n,'x',dict(jtype=key[0],pointclass=key[1],npts=key[2]),'pattern',dict(key[3]))
# save all
json.dump(idents,open(os.path.join(HERE,'line_local_identities.json'),'w'),indent=1)
print('total identities',len(idents))
