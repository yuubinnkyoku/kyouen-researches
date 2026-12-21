"""Certificate for the orbit-split reduction (lean version).
G0 = closure of the 31 transvection generators fixing p0, via Schreier tree.
For every third point y, exhibit a word in these generators fixing p0 and the
second point, mapping y to its orbit representative."""
from itertools import product
import json
q=5
def B(u,v): return (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2])%q
pts=[]
for a,b,c,d in product(range(q), repeat=4):
    v=[a,b,c,d]
    if all(x==0 for x in v): continue
    i=next(j for j in range(4) if v[j]!=0)
    inv=pow(v[i],q-2,q)
    pts.append(tuple((x*inv)%q for x in v))
pts=sorted(set(pts)); idx={p:i for i,p in enumerate(pts)}
def canon(w):
    ii=next(t for t in range(4) if w[t]!=0); inv=pow(w[ii],q-2,q)
    return tuple((x*inv)%q for x in w)
def mkgen(p):
    def f(v):
        b=B(v,p)
        return idx[canon(tuple((v[i]+b*p[i])%q for i in range(4)))]
    return f
permT=[[mkgen(pts[j])(pts[i]) for i in range(156)] for j in range(156)]
sg=[g for g in range(156) if permT[g][0]==0]
assert len(sg)==31
ID=tuple(range(156))
parent={ID:(None,None)}   # element -> (parent element, generator)
frontier=[ID]
while frontier:
    nf=[]
    for el in frontier:
        for g in sg:
            ne=tuple(permT[g][el[i]] for i in range(156))
            if ne not in parent:
                parent[ne]=(el,g); nf.append(ne)
    frontier=nf
G0=set(parent)
print("|G0| =",len(G0))
def word_of(e):
    w=[]
    while e!=ID:
        p,g=parent[e]; w.append(g); e=p
    return list(reversed(w))
def apply_word(w, v):
    x=v
    for g in w: x=permT[g][x]
    return x
c,n=6,1
Sc=[e for e in G0 if e[c]==c]
Sn=[e for e in G0 if e[n]==n]
print("|Stab(0,6)| =",len(Sc),"|Stab(0,1)| =",len(Sn))
def orbits(S,dom):
    seen=set();res=[]
    for i in dom:
        if i in seen: continue
        o={i};dq=[i]
        while dq:
            u=dq.pop()
            for e in S:
                if e[u] not in o: o.add(e[u]); dq.append(e[u])
        res.append(sorted(o));seen|=o
    return res
domA=[i for i in range(156) if i not in (0,6)]
domB=[i for i in range(156) if i not in (0,1)]
oA=orbits(Sc,domA); oB=orbits(Sn,domB)
print("orbit sizes A:",sorted(len(o) for o in oA),"B:",sorted(len(o) for o in oB))
repsA=[o[0] for o in oA]; repsB=[o[0] for o in oB]
print("repsA:",repsA); print("repsB:",repsB)
mA={};mB={}
for o in oA:
    for y in o: mA[y]=o[0]
for o in oB:
    for y in o: mB[y]=o[0]
certA={};certB={}
for y,rep in mA.items():
    e=next(e for e in Sc if e[y]==rep)
    w=word_of(e)
    assert apply_word(w,0)==0 and apply_word(w,c)==c and apply_word(w,y)==rep
    certA[y]={"rep":rep,"word":w}
for y,rep in mB.items():
    e=next(e for e in Sn if e[y]==rep)
    w=word_of(e)
    assert apply_word(w,0)==0 and apply_word(w,n)==n and apply_word(w,y)==rep
    certB[y]={"rep":rep,"word":w}
json.dump({"G0_size":len(G0),"stab06":len(Sc),"stab01":len(Sn),
           "repsA":repsA,"repsB":repsB,
           "sizesA":sorted(len(o) for o in oA),"sizesB":sorted(len(o) for o in oB),
           "certA":{str(k):v for k,v in certA.items()},
           "certB":{str(k):v for k,v in certB.items()}}, open("orbit_cert.json","w"))
print("cert OK: %d + %d witnesses, all verified in-loop" % (len(certA),len(certB)))
