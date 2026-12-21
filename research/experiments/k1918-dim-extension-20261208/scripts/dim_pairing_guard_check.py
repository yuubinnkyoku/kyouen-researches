#!/usr/bin/env python3
"""dim_pairing_guard_check.py — K1922の2つの補助検証。

P1 ペアリング戦略の否定的検証:
   後手ペアリング戦略が成立する十分条件は、点対合σ（不動点なし・禁止族を保存）で
   「禁止4点組が対{p,σ(p)}を含む」ことがないこと（本文のcase分析）。
   (2,2,m) (m=2..6) の7つの等長対合（x/y/xy/xz/yz-flip・antipodal・z-halfturn）
   すべてについて危険組を全数計算し、すべて非零であることを確認する。

P2 3新盤のguardセンサス（(2,2,4)・(2,3,3)・(2,2,5)）:
   全極大安全集合の各空点について b・τ・G を計算し、
   |G|∈{0,1,3}・τ=1⟺G≠∅（K1918二分法）を検証。
   size×ρ クロス集計・|G|ヒストグラム・ρ=2/ρ=3証人を記録。
"""
import itertools, json
from fractions import Fraction

def cross3(a,b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def sub(a,b): return [a[i]-b[i] for i in range(3)]
def det3(a,b,c): return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))
def coplanar4(p1,p2,p3,p4): return det3(sub(p2,p1),sub(p3,p1),sub(p4,p1))==0
def collinear3(p1,p2,p3): return all(x==0 for x in cross3(sub(p2,p1),sub(p3,p1)))
def collinear4(p1,p2,p3,p4):
    u=sub(p2,p1)
    return all(x==0 for x in cross3(u,sub(p3,p1))) and all(x==0 for x in cross3(u,sub(p4,p1)))
def concyclic4(p1,p2,p3,p4):
    if not coplanar4(p1,p2,p3,p4): return False
    pts=[p1,p2,p3,p4]
    for i in range(4):
        if collinear3(pts[i],pts[(i+1)%4],pts[(i+2)%4]): return False
    u=sub(p2,p1); v=sub(p3,p1)
    uu=sum(x*x for x in u); vv=sum(x*x for x in v); uv=sum(u[i]*v[i] for i in range(3))
    det=uu*vv-uv*uv
    a=(uu*vv/2-uv*vv/2)/det; b=(uu*vv/2-uv*uu/2)/det
    o=[p1[i]+a*u[i]+b*v[i] for i in range(3)]
    def d2(q): return sum((q[i]-o[i])**2 for i in range(3))
    return d2(p4)==d2(p1)
def forbidden_quad(p1,p2,p3,p4): return collinear4(p1,p2,p3,p4) or concyclic4(p1,p2,p3,p4)

# ---------- P1: ペアリング検証 ----------
SIGMAS = {
    'x-flip':     lambda p,m: (1-p[0], p[1], p[2]),
    'y-flip':     lambda p,m: (p[0], 1-p[1], p[2]),
    'xy-flip':    lambda p,m: (1-p[0], 1-p[1], p[2]),
    'xz-flip':    lambda p,m: (1-p[0], p[1], m-1-p[2]),
    'yz-flip':    lambda p,m: (p[0], 1-p[1], m-1-p[2]),
    'antipodal':  lambda p,m: (1-p[0], 1-p[1], m-1-p[2]),
    'z-halfturn': lambda p,m: (p[0], p[1], (p[2]+m//2) % m),
}
def pairing_check(m):
    pts=[(x,y,z) for x in range(2) for y in range(2) for z in range(m)]
    res={}
    for name,s in SIGMAS.items():
        if name=='z-halfturn' and m%2: continue
        img={p:s(p,m) for p in pts}
        assert all(img[img[p]]==p for p in pts) and all(img[p]!=p for p in pts)
        dangerous=[]
        for Q in itertools.combinations(pts,4):
            if forbidden_quad(*Q):
                Qs=set(Q)
                if any(img[p] in Qs for p in Q): dangerous.append([list(q) for q in Q])
        res[name]={'dangerous_quads':len(dangerous),'example':dangerous[0] if dangerous else None}
    return res

# ---------- P2: guardセンサス ----------
def guard_census(pts):
    n=len(pts)
    idx={p:i for i,p in enumerate(pts)}
    forb_sets=set(); forb_masks=[]
    for q in itertools.combinations(pts,4):
        if forbidden_quad(*q):
            forb_sets.add(frozenset(q))
            mm=0
            for p in q: mm|=1<<idx[p]
            forb_masks.append(mm)
    N=1<<n
    unsafe=bytearray(N)
    for fm in forb_masks:
        free_bits=[i for i in range(n) if not (fm>>i)&1]
        for sub in range(1<<(n-4)):
            mask=fm; k=sub; j=0
            while k:
                if k&1: mask|=1<<free_bits[j]
                k>>=1; j+=1
            unsafe[mask]=1
    maximal=[]
    for mk in range(N):
        if unsafe[mk]: continue
        if any(not unsafe[mk|(1<<i)] for i in range(n) if not (mk>>i)&1):
            continue
        maximal.append(mk)
    cross={}; G_hist={}; dich_ok=True; wit2={}; wit3={}
    for mk in maximal:
        S=frozenset(pts[i] for i in range(n) if (mk>>i)&1)
        s=len(S); rho=0
        for p in pts:
            if p in S: continue
            triples=[T for T in itertools.combinations(sorted(S),3) if frozenset((p,)+T) in forb_sets]
            if not triples: continue
            G=set(triples[0])
            for T in triples: G&=set(T)
            if len(G) not in (0,1,3): dich_ok=False
            stones=sorted(set(x for T in triples for x in T))
            tau=None
            for r in range(1,len(stones)+1):
                if any(all(set(hs)&set(T) for T in triples) for hs in itertools.combinations(stones,r)):
                    tau=r; break
            if tau==1 and len(G)==0: dich_ok=False
            if tau>1 and len(G)>0: dich_ok=False
            G_hist[len(G)]=G_hist.get(len(G),0)+1
            if tau and tau>rho: rho=tau
            if tau==3 and s not in wit3:
                wit3[s]={'S':sorted(map(list,S)),'p':list(p),'b':len(triples),
                         'triples':[list(map(list,T)) for T in triples]}
            if rho==2 and (s,2) not in wit2:
                wit2[(s,2)]={'S':sorted(map(list,S)),'p':list(p)}
        cross[(s,rho)]=cross.get((s,rho),0)+1
    return {'maximal_sets':len(maximal),
            'size_x_rho':{f'{k[0]},{k[1]}':v for k,v in sorted(cross.items())},
            'G_hist':{str(k):v for k,v in sorted(G_hist.items())},
            'dichotomy_pass':dich_ok,
            'rho2_witnesses':{f'size{k[0]}':v for k,v in sorted(wit2.items())},
            'rho3_witnesses':{f'size{k}':v for k,v in sorted(wit3.items())}}

out={'pairing':{f'm={m}':pairing_check(m) for m in [2,3,4,5,6]},
     'guard':{
        'box_2_2_4':guard_census([(x,y,z) for x in range(2) for y in range(2) for z in range(4)]),
        'box_2_3_3':guard_census([(x,y,z) for x in range(2) for y in range(3) for z in range(3)]),
        'box_2_2_5':guard_census([(x,y,z) for x in range(2) for y in range(2) for z in range(5)]),
     }}
with open('/tmp/dim_pairing_guard.json','w') as f:
    json.dump(out,f,indent=1)
print('pairing m=2..6 all sigmas dangerous:',
      all(v['dangerous_quads']>0 for mm in out['pairing'].values() for v in mm.values()))
for k,v in out['guard'].items():
    print(k,'dichotomy_pass=',v['dichotomy_pass'],'size_x_rho=',v['size_x_rho'])
print('rho3 witnesses:',{k:True for k in out['guard']['box_2_2_5']['rho3_witnesses']})
print('DONE')
