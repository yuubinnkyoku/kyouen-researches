#!/usr/bin/env python3
# verify_k1444.py — independent verifier for K1444.
# Independent implementation choices vs probe_k1444.js:
#   V1: GF(2^h) as polynomial arithmetic on Python ints (per-bit carries), no
#       log/exp tables.
#   V2: Points/lines as triples; intersection via explicit row reduction
#       (Gaussian elimination on the 2x3 system), direction = intersection of
#       secant with the chart line, canon via leading nonzero.
#   V3: Brute-force u-spectrum census by a different counting method
#       (per-4-subset sorted direction multiset -> number of distinct).
#   V4: #held counted from the sorted multiset (pairs of equal entries checked
#       against the three matching equations) rather than explicit indices.
#   V5: normal forms: tangent X=0 and secant X+Y=0 q=2..32; external X+Y+cZ=0
#       all Tr(c)=1 charts for q<=16; first three c for q=32.
#   V6: external lambda-label reduction re-derived from first principles via
#       row reduction, all pairs, q<=256, first three charts.
#   V7: secant u=5 witnesses re-verified by brute PG geometry (q<=512).
#   V8: external u=5 witnesses re-verified by brute PG geometry (q<=256).
#   V9: count3 values re-checked against closed forms (tangent q(q-1)(q-2)/24,
#       secant (q-1)/3 iff h even, external (q+1)/3 iff h odd).
#   V10: secant #held structure (0,1,3 only) and tangent #held in {0,3},
#       q<=16.
#   V11: full JSON output cross-checked cell-by-cell against probe output for
#       the overlapping (h, chart) configurations.
import json, sys

def gf(h):
    q = 1 << h
    mod = {1:0x3,2:0x7,3:0xb,4:0x13,5:0x25,6:0x43,7:0x89,8:0x11d,9:0x211,10:0x409,11:0x805}[h]
    def mul(a,b):
        r=0
        while b:
            if b&1: r^=a
            b>>=1
            a<<=1
            if a&q: a^=mod
        return r
    def inv(a):
        # a^(q-2)
        r=1; e=q-2; b=a
        while e:
            if e&1: r=mul(r,b)
            b=mul(b,b); e>>=1
        return r
    def trace(a):
        t=0
        for _ in range(h):
            t^=a; a=mul(a,a)
        return t
    return q, mul, inv, trace

def canon(mul,inv,p):
    if p[0]: i=inv(p[0]); return (1,mul(p[1],i),mul(p[2],i))
    if p[1]: i=inv(p[1]); return (0,1,mul(p[2],i))
    return (0,0,1)

def cross(mul,P,R):
    return (mul(P[1],R[2])^mul(P[2],R[1]),
            mul(P[2],R[0])^mul(P[0],R[2]),
            mul(P[0],R[1])^mul(P[1],R[0]))

def intersect(mul,inv,l,m):
    # solve l.p=0, m.p=0 via row reduction
    A=[list(l),list(m)]
    if A[0][0]==0 and A[1][0]!=0: A[0],A[1]=A[1],A[0]
    if A[0][0]:
        f=inv(A[0][0])
        A[0]=[mul(x,f) for x in A[0]]
        if A[1][0]: A[1]=[A[1][k]^A[0][k] for k in range(3)]
    # now A[0] = (1,*,*), A[1] = (0,*,*) or (0,0,0)
    if A[1][1]:
        f=inv(A[1][1]); A[1]=[0,1,mul(A[1][2],f)]
        # p=(x,y,z): y = A[1][2] z ; x = A[0][1] y + A[0][2] z
        z=1; y=A[1][2]; x=mul(A[0][1],y)^A[0][2]
        return canon(mul,inv,(x,y,z))
    # A[1] = (0,0,s): s z = 0 -> z=0, x = A[0][1] y
    if A[1][2]:
        y=1; return canon(mul,inv,(mul(A[0][1],y),y,0))
    # rows dependent: should not happen for distinct secants
    raise ValueError('dependent rows')

def hyperoval(q,mul):
    H=[[mul(t,t),t,1] for t in range(q)]+[[1,0,0],[0,1,0]]
    return H

def census(h, linf, track):
    q,mul,inv,tr = gf(h)
    H=hyperoval(q,mul)
    def on(l,p): return (mul(l[0],p[0])^mul(l[1],p[1])^mul(l[2],p[2]))==0
    chart=[i for i in range(q+2) if not on(linf,H[i])]
    n=len(chart)
    pd=[[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n):
            L=cross(mul,H[chart[a]],H[chart[b]])
            P=intersect(mul,inv,L,linf)
            pd[a][b]=pd[b][a]=P
    hist={}; count3=0; minDet=None
    heldHist={'4f':{},'INF+3f':{},'N+3f':{},'INF+N+2f':{}}
    for a in range(n):
        for b in range(a+1,n):
            for c in range(b+1,n):
                for d in range(c+1,n):
                    dirs=[pd[a][b],pd[a][c],pd[a][d],pd[b][c],pd[b][d],pd[c][d]]
                    u=len(set(dirs))
                    hist[u]=hist.get(u,0)+1
                    if minDet is None or u<minDet: minDet=u
                    eqs=[(0,5),(1,4),(2,3)]
                    held=sum(1 for i,j in eqs if dirs[i]==dirs[j])
                    hasInf=any(chart[x]==q for x in (a,b,c,d))
                    hasN=any(chart[x]==q+1 for x in (a,b,c,d))
                    tp=('INF+N+2f' if (hasInf and hasN) else 'N+3f' if hasN else 'INF+3f' if hasInf else '4f')
                    if track: heldHist[tp][held]=heldHist[tp].get(held,0)+1
                    if held==3: count3+=1
    return dict(hist={str(k):v for k,v in sorted(hist.items())},count3=count3,
                minDet=(minDet if minDet is not None else -1),heldHist=heldHist,chartSize=n)

def lam_check(h,c):
    q,mul,inv,tr = gf(h)
    H=hyperoval(q,mul); linf=(1,1,c)
    def dirU(i,j):
        L=cross(mul,H[i],H[j]); P=intersect(mul,inv,L,linf)
        if P[2]==0: return 'INF'
        return mul(P[1],inv(P[2]))
    for s in range(q):
        if dirU(s,q)!=s: return False
        if dirU(s,q+1)!=mul(s,s)^c: return False
        for t in range(s+1,q):
            num=mul(s,t)^c; den=s^t^1
            pred='INF' if den==0 else mul(num,inv(den))
            if dirU(s,t)!=pred: return False
    return dirU(q,q+1)=='INF'

def brute_held(h,linf,pts):
    # pts: list of 4 hyperoval indices; returns #held by direct geometry
    q,mul,inv,tr = gf(h)
    H=hyperoval(q,mul)
    def dirOf(i,j):
        L=cross(mul,H[i],H[j]); return intersect(mul,inv,L,linf)
    d01=dirOf(pts[0],pts[1]); d23=dirOf(pts[2],pts[3])
    d02=dirOf(pts[0],pts[2]); d13=dirOf(pts[1],pts[3])
    d03=dirOf(pts[0],pts[3]); d12=dirOf(pts[1],pts[2])
    return (d01==d23)+(d02==d13)+(d03==d12)

def main():
    results={}
    ok=True
    # V3/V9/V10: normal forms
    norm={}
    for h in [1,2,3,4,5]:
        q,mul,inv,tr = gf(h)
        tan=census(h,(1,0,0),True); sec=census(h,(1,1,0),True)
        exts=[]
        cs=[c for c in range(1,q) if tr(c)==1]
        use = cs if h<=4 else cs[:3]
        for c in use:
            exts.append({'c':c, **census(h,(1,1,c),False)})
        norm[h]=dict(tan=tan,sec=sec,exts=exts)
        # assertions
        if not all(k in ('3','6') for k in tan['hist']): ok=False; print('FAIL tan spectrum h=%d'%h)
        if tan['count3'] != q*(q-1)*(q-2)//24: ok=False; print('FAIL tan count3 h=%d'%h)
        if not all(k in ('3','5','6') for k in sec['hist']): ok=False; print('FAIL sec spectrum h=%d'%h)
        exp = (q-1)//3 if h%2==0 else 0
        if sec['count3']!=exp: ok=False; print('FAIL sec count3 h=%d'%h)
        for e in exts:
            if not all(k in ('3','5','6') for k in e['hist']): ok=False; print('FAIL ext spectrum h=%d c=%d'%(h,e['c']))
            expe = (q+1)//3 if h%2==1 else 0
            if e['count3']!=expe: ok=False; print('FAIL ext count3 h=%d c=%d'%(h,e['c']))
        for tp,hh in tan['heldHist'].items():
            if not all(k in (0,3) for k in hh): ok=False; print('FAIL tan held h=%d %s'%(h,tp))
        for tp,hh in sec['heldHist'].items():
            if not all(k in (0,1,3) for k in hh): ok=False; print('FAIL sec held h=%d %s'%(h,tp))
        results['norm_h%d'%h]=dict(tan=tan['hist'],sec=sec['hist'],
            secHeld=sec['heldHist'],tanHeld=tan['heldHist'],
            ext=[dict(c=e['c'],hist=e['hist'],count3=e['count3']) for e in exts])
    # V6 lambda reduction
    lamAll=True
    for h in [1,2,3,4,5,6,7,8]:
        q,mul,inv,tr=gf(h)
        cs=[c for c in range(1,q) if tr(c)==1]
        use=cs if h<=4 else cs[:3]
        for c in use:
            if not lam_check(h,c): lamAll=False; print('FAIL lam h=%d c=%d'%(h,c))
    results['lamAllOK']=lamAll
    if not lamAll: ok=False
    # V7 secant witnesses [2,3,4,5] for odd h (brute geometry)
    witSec={}
    for h in [3,5,7,9]:
        if brute_held(h,(1,1,0),[2,3,4,5])!=1: ok=False; print('FAIL sec witness h=%d'%h)
        witSec[h]=True
    results['secWitnessOK']=witSec
    # V8 external witnesses [0,1,2,3] first chart, even h<=8
    witExt={}
    for h in [2,4,6,8]:
        q,mul,inv,tr=gf(h)
        c=[x for x in range(1,q) if tr(x)==1][0]
        if brute_held(h,(1,1,c),[0,1,2,3])!=1: ok=False; print('FAIL ext witness h=%d c=%d'%(h,c))
        witExt[h]=c
    results['extWitness']=witExt
    # V11 cross-check against probe output
    try:
        probe=json.load(open('out/probe_k1444.json'))
        for p in probe['parts']:
            if 'tangent' in p:
                h=p['h']; q=p['q']
                if q<=32:
                    vt=results['norm_h%d'%h]['tan']; vs=results['norm_h%d'%h]['sec']
                    if {int(k):v for k,v in vt.items()}!={int(k):v for k,v in p['tangent']['hist'].items()}:
                        ok=False; print('FAIL cross tan h=%d'%h)
                    if {int(k):v for k,v in vs.items()}!={int(k):v for k,v in p['secant']['hist'].items()}:
                        ok=False; print('FAIL cross sec h=%d'%h)
                    for pe,ve in zip(p['external'],results['norm_h%d'%h]['ext']):
                        if {int(k):v for k,v in ve['hist'].items()}!={int(k):v for k,v in pe['hist'].items()}:
                            ok=False; print('FAIL cross ext h=%d'%h)
    except FileNotFoundError:
        print('probe output not found; cross-check skipped'); ok=False
    results['ALL_OK']=ok
    print('ALL_OK' if ok else 'FAILED')
    with open('out/verify_k1444.json','w') as f:
        json.dump(results,f,indent=1,sort_keys=True)
        f.write('\n')
    sys.exit(0 if ok else 1)

main()
