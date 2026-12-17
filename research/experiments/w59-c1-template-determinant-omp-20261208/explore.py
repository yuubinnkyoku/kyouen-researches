import itertools, sys

def det4(pts):
    x0,y0=pts[0]; q0=x0*x0+y0*y0
    rows=[(x-x0,y-y0,x*x+y*y-q0) for x,y in pts[1:]]
    (a,b,c),(d,e,f),(g,h,i)=rows
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def clause_quads(k,W):
    """map clause -> list of (heights,signs) quadruples giving it"""
    H=list(range(0,W+1))
    if k>W: H=H+[k]
    out={}
    for quad in itertools.combinations(H,4):
        mags=[2*w+1 for w in quad]
        for signs in itertools.product((1,-1),repeat=4):
            if sum(s*m for s,m in zip(signs,mags))!=0: continue
            lits=[(w,s) for w,s in zip(quad,signs) if w!=k]
            if not lits: continue
            cl=tuple(sorted(-(w+1) if s>0 else (w+1) for w,s in lits))
            out.setdefault(cl,[]).append((quad,signs))
    return out

def ts_of(p,quad,signs):
    h=(p-1)//2
    return [h+1+w if s>0 else h-w for w,s in zip(quad,signs)]

p=2207;k=41;W=15
qs=clause_quads(k,W)
print("k",k,"W",W,"clauses",len(qs))
h=(p-1)//2
bad=0
for cl,quads in qs.items():
    ds=[]
    for quad,signs in quads:
        ts=ts_of(p,quad,signs)
        pts=[(t,t*t%p) for t in ts]
        D=det4(pts)
        if D!=0: ds.append((quad,signs,D))
    if ds and all(D%p==0 for _,_,D in ds):
        bad+=1
        if bad<5: print("clause",cl,"det",[ (q,s,D,D//p) for q,s,D in ds][:2])
print("clauses with NO exact edge but mod-p-zero:",bad)
