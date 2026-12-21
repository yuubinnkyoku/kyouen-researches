# elim_p002_p110.py — 0等対 {0,0,2}/{2,2,0} と {1,1,0}/{1,1,2} の記号消去エンジン
#
# 記号: S0=0 正規化（平行移動不変）。行 h0={x0,-x0}, h1={y0,y1}, h2={z0,z1}。
#   S1=s, S2=w, dy=m, dz=n（すべて !=0、0等対: s!=0, w!=0, w!=s）。
#   y0=(s+m)/2, y1=(s-m)/2, z0=(w+n)/2, z1=(w-n)/2。
#
# 211 条件（正しい補題1、brute_comp0.js と同一・直接導出済み）:
#   E0(y,z):  z^2 - 2y^2 + x0^2 + 2 = 0          [S0=0; double h0, singles y@h1,z@h2]
#   E1(x,z):  x^2 + z^2 - s(x+z) + (s^2-m^2)/2 + 2 = 0    [double h1, singles x@h0,z@h2]
#   E2(x,y):  x^2 - w x + 2w y - 2y^2 - (w^2-n^2)/4 + 2 = 0 [double h2, singles x@h0,y@h1]
#
# {0,0,2} 系统: E0(y0,z0), E0(y1,z1)（完全マッチング、補題A）+ E2(x_c,y_d)
#   (i)  E0差:  n*w - 2*m*s = 0  → w = 2ms/n
#   (ii) E0(y0,z0): x0^2 = R = (s+m)^2/2 - (2ms+n^2)^2/(4n^2) - 2
#   (iii) E2: ε x0 を (iii) に代入: x0^2 - w x0*(±) ... → 線形化 wx0 = R+K,
#         K = w(s+ηm) - (s+ηm)^2/2 - (w^2-n^2)/4 + 2
#   → 4n^2 スケール: (R4+K4)^2 = 16 m^2 s^2 R4
#      R4 = 2n^2(s+m)^2 - (2ms+n^2)^2 - 8n^2
#      K4 = 8msn(s+ηm) - 2n^2(s+ηm)^2 - 4m^2s^2 + n^4 + 8n^2
#
# {1,1,0} 系统: E1(x0,z0), E1(-x0,z1)（マッチング、交差は n→-n で同値）+ E0(y_c,z_d)
#   (i') E1差:  2s x0 = n(w-s)
#   (ii') E1(x0,z0): m^2 = s^2 + 2x0^2 + 2z0^2 - 2s(x0+z0) + 4
#   (iii') E0: z_d^2 - 2y_c^2 + x0^2 + 2 = 0, y_c=(s+σm)/2, z_d∈{z0,z1}
#   消去: (iii') から 2y_c^2 = z_d^2+x0^2+2、m^2=(2y_c-s)^2 を (ii') に代入:
#     z_d^2 - 2 s y_c = z0^2 - s x0 - s z0   … (*')
#   z_d=z0: 2y_c = x0+z0 → (iii') → (z0-x0)^2 + 4 = 0 （実解なし）
#   z_d=z1: 2s y_c = -nw + s(x0+z0) = -nw + w(n+s)/2 = w(s-n)/2
#     → (iii') を 8s^2 倍: 2s^2(w-n)^2 - w^2(s-n)^2 + 2n^2(w-s)^2 + 16s^2 = 0
#     = (w-2s)^2 n^2 + 2sw(w-2s) n + s^2(w^2+16) = 0、判別式 = -64 s^2 (w-2s)^2

from fractions import Fraction
from collections import defaultdict

# ===== 多項式エンジン: 変数 (s, m, n) → dict {(i,j,k): Fraction} =====
def padd(a, b):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, Fraction(0)) + v
    return {k: v for k, v in r.items() if v}
def psub(a, b): return padd(a, {k: -v for k, v in b.items()})
def pmul(a, b):
    r = {}
    for (i,j,k), ca in a.items():
        for (p,q,r_), cb in b.items():
            key = (i+p, j+q, k+r_)
            r[key] = r.get(key, Fraction(0)) + ca*cb
    return {k: v for k, v in r.items() if v}
def pscale(a, c):
    if c == 0: return {}
    return {k: v*Fraction(c) for k, v in a.items()}
def ppow(a, e):
    r = {(0,0,0): Fraction(1)}
    for _ in range(e): r = pmul(r, a)
    return r
def peval(a, s, m, n):
    t = Fraction(0)
    for (i,j,k), v in a.items(): t += v * Fraction(s)**i * Fraction(m)**j * Fraction(n)**k
    return t

S = {(1,0,0): Fraction(1)}; M = {(0,1,0): Fraction(1)}; N = {(0,0,1): Fraction(1)}

# ===== {0,0,2} の P_η =====
def build_p002(eta):
    # R4 = 2n^2(s+m)^2 - (2ms+n^2)^2 - 8n^2
    R4 = psub(psub(pscale(pmul(ppow(N,2), ppow(padd(S,M),2)), 2),
                   ppow(padd(pscale(pmul(S,M),2), ppow(N,2)), 2)),
              pscale(ppow(N,2), 8))
    # K4 = 8msn(s+ηm) - 2n^2(s+ηm)^2 - 4m^2s^2 + n^4 + 8n^2
    se = padd(S, pscale(M, eta))
    K4 = pscale(pmul(pmul(pmul(S,M), N), se), 8)
    K4 = psub(K4, pscale(pmul(ppow(N,2), ppow(se,2)), 2))
    K4 = psub(K4, pscale(pmul(ppow(M,2), ppow(S,2)), 4))
    K4 = padd(K4, ppow(N,4))
    K4 = padd(K4, pscale(ppow(N,2), 8))
    # P = (R4+K4)^2 - 16 m^2 s^2 R4
    P = psub(ppow(padd(R4, K4), 2), pscale(pmul(pmul(ppow(M,2), ppow(S,2)), R4), 16))
    return R4, K4, P

# ===== {1,1,0} の EqZ1（z_d=z1 ケース）: 検算用 =====
# 2s^2(w-n)^2 - w^2(s-n)^2 + 2n^2(w-s)^2 + 16s^2, w は残変数 → 4変数 (s,m,n,w)
def build_eqz1():
    # 変数 (s, n, w) で作る（m は出現しない）
    S4 = {(1,0,0): Fraction(1)}; N4 = {(0,1,0): Fraction(1)}; W = {(0,0,1): Fraction(1)}
    def mul(a,b):
        r = {}
        for (i,j,k),ca in a.items():
            for (p,q,r_),cb in b.items():
                key=(i+p,j+q,k+r_); r[key]=r.get(key,Fraction(0))+ca*cb
        return {k:v for k,v in r.items() if v}
    def pow_(a,e):
        r={(0,0,0):Fraction(1)}
        for _ in range(e): r=mul(r,a)
        return r
    def add(*ps):
        r={}
        for p in ps:
            for k,v in p.items(): r[k]=r.get(k,Fraction(0))+v
        return {k:v for k,v in r.items() if v}
    def sc(a,c): return {k:v*Fraction(c) for k,v in a.items()} if c else {}
    t1 = pow_(psub(W,N4),2); t2 = pow_(psub(S4,N4),2); t3 = pow_(psub(W,S4),2)
    return add(sc(mul(pow_(S4,2),t1),2), sc(mul(pow_(W,2),t2),-1), sc(mul(pow_(N4,2),t3),2), sc(pow_(S4,2),16))

if __name__ == "__main__":
    for eta in (1,-1):
        R4, K4, P = build_p002(eta)
        print(f"=== eta={eta}: R4 terms={len(R4)} K4 terms={len(K4)} P terms={len(P)} ===")
        # P の s 次数
        by_s = defaultdict(dict)
        for (i,j,k), v in P.items(): by_s[i][(j,k)] = v
        print("deg_s(P) =", max(by_s))
        for d in sorted(by_s, reverse=True):
            print(f"  s^{d}: {len(by_s[d])} terms in (m,n), maxdeg_mn={max(j+k for (j,k) in by_s[d])}")

# ===== 二次式抽出と判別式（(m,n) 2変数エンジン: key (j,k)）=====
def q2_add(a,b):
    r=dict(a)
    for k,v in b.items(): r[k]=r.get(k,Fraction(0))+v
    return {k:v for k,v in r.items() if v}
def q2_sub(a,b): return q2_add(a,{k:-v for k,v in b.items()})
def q2_mul(a,b):
    r={}
    for (j,k),ca in a.items():
        for (p,q),cb in b.items():
            key=(j+p,k+q); r[key]=r.get(key,Fraction(0))+ca*cb
    return {k:v for k,v in r.items() if v}
def q2_pow(a,e):
    r={(0,0):Fraction(1)}
    for _ in range(e): r=q2_mul(r,a)
    return r
def q2_scale(a,c): return {k:v*Fraction(c) for k,v in a.items()} if c else {}

def quad_of(P):
    a,b,c={},{},{}
    for (i,j,k),v in P.items():
        if i==4: a[(j,k)]=a.get((j,k),Fraction(0))+v
        elif i==3: b[(j,k)]=b.get((j,k),Fraction(0))+v
        elif i==2: c[(j,k)]=c.get((j,k),Fraction(0))+v
        else: raise ValueError(f"unexpected s^{i} term")
    return a,b,c

for eta in (1,-1):
    R4,K4,P = build_p002(eta)
    a,b,c = quad_of(P)
    print(f"=== eta={eta}: Q(s) = a s^2 + b s + c ===")
    for nm,p in (("a",a),("b",b),("c",c)):
        print(f"  {nm}: {sorted(p.items())}")
    disc = q2_sub(q2_pow(b,2), q2_scale(q2_mul(a,c),4))
    print(f"  disc: {sorted(disc.items())}")
    # disc の因数分解調査: 数値評価
    import math
    def ev(p,m,n): return sum(v*m**j*n**k for (j,k),v in p.items())
    # disc が常に負か: いくつかの点で評価
    vals=[]
    for m in range(-4,5):
        for n in range(-4,5):
            if m==0 or n==0: continue
            vals.append((m,n,ev(disc,m,n)))
    print("  disc samples:", vals[:16])

# ===== 検証: P = s^2 * Q の直接照合 + Q != 0 の数値スキャン =====
if True:
    import itertools
    def pev(p, s, m, n):
        t = Fraction(0)
        for (i,j,k), v in p.items(): t += v * Fraction(s)**i * Fraction(m)**j * Fraction(n)**k
        return t
    bad = 0; cnt = 0
    for eta in (1,-1):
        R4, K4, P = build_p002(eta)
        a = {(j,k): v for (i,j,k),v in P.items() if i==4}
        b = {(j,k): v for (i,j,k),v in P.items() if i==3}
        c = {(j,k): v for (i,j,k),v in P.items() if i==2}
        def ev(p,m,n): return sum(v*m**j*n**k for (j,k),v in p.items())
        for s in range(-5,6):
            for m in range(-4,5):
                for n in range(-4,5):
                    if m==0 or n==0: continue
                    cnt += 1
                    Pval = pev(P, s, m, n)
                    Qval = (ev(a,m,n)*s*s + eta*(-64)*m*m*n*(n-m)*(n-2*m)*s + ev(c,m,n))
                    # b = eta*(-64) m^2 n (n-m)(n-2m) であることも確認
                    assert ev(b,m,n) == eta*(-64)*m*m*n*(n-m)*(n-2*m), (eta,m,n,ev(b,m,n))
                    if Pval != s*s*Qval: bad += 1; print("P != s^2 Q at", eta,s,m,n)
                    if Qval == 0: bad += 1; print("Q == 0 at", eta,s,m,n)
    print(f"[check] P=s^2*Q and Q!=0: {cnt} points x 2 eta, violations={bad}")
    # {1,1,0} EqZ1 係数確認: 2s^2(w-n)^2 - w^2(s-n)^2 + 2n^2(w-s)^2 + 16s^2 = (w-2s)^2 n^2 + 2sw(w-2s) n + s^2(w^2+16)
    eq = build_eqz1()
    def ev4(p, s, n, w): return sum(v*s**i*n**j*w**k for (i,j,k),v in p.items())
    bad2 = 0; cnt2 = 0
    for s in range(-5,6):
        for n in range(-4,5):
            for w in range(-4,5):
                cnt2 += 1
                lhs = ev4(eq, s, n, w)
                rhs = (w-2*s)**2*n*n + 2*s*w*(w-2*s)*n + s*s*(w*w+16)
                if lhs != rhs: bad2 += 1; print("EqZ1 mismatch", s,n,w,lhs,rhs)
    print(f"[check] EqZ1 factorization: {cnt2} points, violations={bad2}")

# ===== 中間ステップの記号検証 =====
# (A) {1,1,0} z_d=z1: 2s y_c = z1^2 - z0^2 + s x0 + s z0 = w(s-n)/2
#     x0 = n(w-s)/(2s), z0=(w+n)/2, z1=(w-n)/2 → 4s*(両辺) を整数で
bad3 = 0
for s in range(-6,7):
    for n in range(-5,6):
        for w in range(-5,6):
            if s == 0: continue
            from fractions import Fraction as F
            x0 = F(n*(w-s), 2*s)
            # z1^2 - z0^2 = (z1-z0)(z1+z0) = -n*w （整数）: z1=(w-n)/2, z0=(w+n)/2
            lhs2 = -n*w + s*x0 + s*(w+n)*F(1,2)
            rhs = F(w*(s-n), 2)
            if lhs2 != rhs: bad3 += 1; print("A mismatch", s,n,w,lhs2,rhs)
print(f"[check] (A) 2s*y_c = w(s-n)/2: {13*11*11} pts, violations={bad3}")

# (B) {1,1,0} z_d=z1: (iii') ⟺ EqZ1 — 8s^2 倍の恒等確認（分数なし）
bad4 = 0
for s in range(-6,7):
    for n in range(-5,6):
        for w in range(-5,6):
            # EqZ1 = 2s^2(w-n)^2 - w^2(s-n)^2 + 2n^2(w-s)^2 + 16s^2
            eq = 2*s*s*(w-n)**2 - w*w*(s-n)**2 + 2*n*n*(w-s)**2 + 16*s*s
            fac = (w-2*s)**2*n*n + 2*s*w*(w-2*s)*n + s*s*(w*w+16)
            if eq != fac: bad4 += 1; print("B mismatch", s,n,w,eq,fac)
print(f"[check] (B) EqZ1 two forms: {13*11*11} pts, violations={bad4}")

# (C) {0,0,2}: E2 条件の x_c=εx0 による線形化 wx0 = R+K → 平方 → P。
#     R4, K4 の定義が (ii)/(iii) と一致することを数値クラスで直接確認:
#     ランダム (s,m,n,x0,w) について R4/(4n^2) = 2y0^2 - z0^2 - 2（=x0^2 の候補）
#     K4/(4n^2) = w(s+ηm) - (s+ηm)^2/2 - (w^2-n^2)/4 + 2 を検証
import random
random.seed(1)
bad5 = 0
for _ in range(20000):
    s = random.randint(-6,6); m = random.randint(-6,6); n = random.randint(-6,6)
    if s==0 or m==0 or n==0: continue
    from fractions import Fraction as F
    w = F(2*m*s, n)
    y0 = F(s+m,2); z0 = F(2*m*s+n*n, 2*n)
    R = 2*y0*y0 - z0*z0 - 2
    R4val = 2*n*n*(s+m)**2 - (2*m*s+n*n)**2 - 8*n*n
    if F(R4val, 4*n*n) != R: bad5 += 1; print("C R4 mismatch", s,m,n)
    for eta in (1,-1):
        yd = F(s+eta*m, 2)
        K = w*(s+eta*m) - F((s+eta*m)**2,2) - F(w*w-n*n,4) + 2
        K4val = 8*m*s*n*(s+eta*m) - 2*n*n*(s+eta*m)**2 - 4*m*m*s*s + n**4 + 8*n*n
        if F(K4val, 4*n*n) != K: bad5 += 1; print("C K4 mismatch", eta,s,m,n)
print(f"[check] (C) R4/K4 definitions: 20000 random pts x 2 eta, violations={bad5}")
