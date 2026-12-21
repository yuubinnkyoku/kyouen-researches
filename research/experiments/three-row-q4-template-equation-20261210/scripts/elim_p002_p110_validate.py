# elim_p002_p110_validate.py — {0,0,2} / {1,1,0} 記号消去の数値検証
# 直接円判定（3点で円を決め4点目が載るか）と式の予測を大量比較する。
import math, random

def on_circle(pts):
    """pts: [(x,h),...] 4点が同一円上か（浮動小許容）
    円: x^2+y^2+u x+v y+w=0。点1を原点に取り線形2元で解く。"""
    (x1,y1),(x2,y2),(x3,y3),(x4,y4) = pts
    A1,B1 = x2-x1, y2-y1; C1 = -((x2*x2-x1*x1)+(y2*y2-y1*y1))
    A2,B2 = x3-x1, y3-y1; C2 = -((x3*x3-x1*x1)+(y3*y3-y1*y1))
    det = A1*B2 - A2*B1
    if abs(det) < 1e-12: return False
    u = (C1*B2 - C2*B1)/det
    v = (A1*C2 - A2*C1)/det
    w = -(x1*x1 + y1*y1 + u*x1 + v*y1)
    f4 = x4*x4 + y4*y4 + u*x4 + v*y4 + w
    return abs(f4) < 1e-7 * (1 + abs(x4) + abs(y4) + abs(u) + abs(v))

def concyclic4(a, b, c, d):
    return on_circle([a,b,c,d])

random.seed(20261211)
bad = 0; tot = 0

# ---- 検証1: E0/E1/E2 式と直接円判定の一致（ランダムクラス、S0=0 正規化せず一般 S0）----
# 一般 S0: 行0 = {(S0-dx)/2, (S0+dx)/2} 等。式（補題1）:
#   E0: z^2 - S0 z + 2 S0 y - 2 y^2 - x(S0-x) + 2 = 0   [double row0, singles y@1, z@2]
#   E1: x^2 + z^2 - S1 x - S1 z + 2 y(S1-y) + 2 = 0      [double row1, singles x@0, z@2]
#   E2: x^2 - S2 x + 2 S2 y - 2 y^2 - z(S2-z) + 2 = 0    [double row2, singles x@0, y@1]
for _ in range(20000):
    S0 = random.randint(-8,8); S1 = random.randint(-8,8); S2 = random.randint(-8,8)
    dx = 2*random.randint(1,6); dy = 2*random.randint(1,6); dz = 2*random.randint(1,6)
    # S-d の偶奇: 点が整数になるよう調整
    if (S0-dx)%2: dx += 1
    if (S1-dy)%2: dy += 1
    if (S2-dz)%2: dz += 1
    x0,x1_ = (S0+dx)/2,(S0-dx)/2
    y0,y1 = (S1+dy)/2,(S1-dy)/2
    z0,z1 = (S2+dz)/2,(S2-dz)/2
    rows = [(x0,0),(x1_,0)],[(y0,1),(y1,1)],[(z0,2),(z1,2)]
    P0 = x0*x1_; P1 = y0*y1; P2 = z0*z1
    # E0 atoms
    for yy in (y0,y1):
        for zz in (z0,z1):
            pred = (zz*zz - S0*zz + 2*S0*yy - 2*yy*yy - P0 + 2 == 0)
            direct = concyclic4((x0,0),(x1_,0),(yy,1),(zz,2))
            tot += 1
            if pred != direct: bad += 1; print("E0 mismatch", S0,S1,S2,dx,dy,dz,yy,zz)
    for xx in (x0,x1_):
        for zz in (z0,z1):
            pred = (xx*xx + zz*zz - S1*xx - S1*zz + 2*P1 + 2 == 0)
            direct = concyclic4((y0,1),(y1,1),(xx,0),(zz,2))
            tot += 1
            if pred != direct: bad += 1; print("E1 mismatch", S0,S1,S2,dx,dy,dz,xx,zz)
    for xx in (x0,x1_):
        for yy in (y0,y1):
            pred = (xx*xx - S2*xx + 2*S2*yy - 2*yy*yy - P2 + 2 == 0)
            direct = concyclic4((z0,2),(z1,2),(xx,0),(yy,1))
            tot += 1
            if pred != direct: bad += 1; print("E2 mismatch", S0,S1,S2,dx,dy,dz,xx,yy)

print(f"[1] lemma-1 formulas vs direct circle: {tot} checks, mismatches={bad}")

# ---- 検証2: {0,0,2} 消去の一貫性 ----
# (i) nw=2ms, (ii) x0^2=R を満たす実数クラス（R>0）を作り、E2 原子の有無を
#     直接判定と P=0（の平方付き必要条件）で比較。
# P/s^2 = Q(s) = a s^2 + b s + c,  a=32m^2(n-2m)^2, b=∓..., c=32m^2n^2[(m-n)^2+4]
# ここでは「E2 が存在すれば P=0 でなければならない」を検証する（対偶で消去を担保）。
sysbad = 0; systot = 0; found = 0
for _ in range(300000):
    s = random.randint(-6,6); m = random.randint(-6,6); n = random.randint(-6,6)
    if s==0 or m==0 or n==0: continue
    w = Fraction = 2*m*s/n
    if w == 0 or w == s: continue
    y0v = (s+m)/2; z0v = (w+n)/2
    R = 2*y0v*y0v - z0v*z0v - 2
    if R <= 0: continue
    x0v = math.sqrt(R)
    # クラス: row0 {±x0v}, row1 {(s±m)/2}, row2 {(w±n)/2}
    y1v = (s-m)/2; z1v = (w-n)/2
    P2p = z0v*z1v
    # E2 原子（double row2, singles x@0, y@1）直接判定
    has_e2 = False
    for xx in (x0v,-x0v):
        for yy in (y0v,y1v):
            if concyclic4((z0v,2),(z1v,2),(xx,0),(yy,1)): has_e2 = True
    # E0 ペアも直接確認（構成の検証）
    e0a = concyclic4((x0v,0),(-x0v,0),(y0v,1),(z0v,2))
    e0b = concyclic4((x0v,0),(-x0v,0),(y1v,1),(z1v,2))
    if not (e0a and e0b): sysbad += 1; print("E0 pair construction failed", s,m,n); continue
    systot += 1
    if has_e2:
        found += 1
        # P 判定（平方条件）: Q(s) != 0 なら矛盾 → 見つかったら表示
        for eta in (1,-1):
            a = 32*m*m*(n-2*m)**2
            b = (-64*m*m*n*(n-m)*(n-2*m)) * eta
            c = 32*m*m*n*n*((m-n)**2+4)
            Q = a*s*s + b*s + c
            if abs(Q) > 1e-6: sysbad += 1; print("E2 exists but Q!=0!", s,m,n,eta,Q)
print(f"[2] {0,0,2} consistency: {systot} classes (E0 pair ok), with-E2={found}, violations={sysbad}")
# 期待: found=0（実数上 E2 が一度も現れない）かつ violation=0

# ---- 検証3: {1,1,0} 消去の一貫性 ----
# (i') x0=n(w-s)/(2s), (ii') m^2=s^2+2x0^2+2z0^2-2s(x0+z0)+4, m 実
# E0 原子が存在すれば (z0-x0)^2=-4（z_d=z0）か EqZ1=0（z_d=z1）
i3tot = 0; i3found = 0; i3bad = 0
for _ in range(300000):
    s = random.randint(-6,6); w = random.randint(-6,6); n = random.randint(-6,6)
    if s==0 or w==0 or w==s or n==0: continue
    x0v = n*(w-s)/(2*s)
    if x0v == 0: continue
    z0v = (w+n)/2
    m2 = s*s + 2*x0v*x0v + 2*z0v*z0v - 2*s*(x0v+z0v) + 4
    if m2 <= 0: continue
    mv = math.sqrt(m2)
    for mv in (mv, -mv):
        y0v = (s+mv)/2; y1v = (s-mv)/2; z1v = (w-n)/2
        e1a = concyclic4((y0v,1),(y1v,1),(x0v,0),(z0v,2))
        e1b = concyclic4((y0v,1),(y1v,1),(-x0v,0),(z1v,2))
        if not (e1a and e1b): i3bad += 1; print("E1 pair construction failed", s,w,n,mv); continue
        i3tot += 1
        # E0 原子（double row0 {±x0v}, singles y@1, z@2）直接判定
        has_e0 = False
        for yy in (y0v,y1v):
            for zz in (z0v,z1v):
                if concyclic4((x0v,0),(-x0v,0),(yy,1),(zz,2)): has_e0 = True
        if has_e0:
            i3found += 1
            print("E0 found!", s,w,n,mv)
print(f"[3] {1,1,0} consistency: {i3tot} classes (E1 pair ok), with-E0={i3found}, construction failures={i3bad}")
# 期待: i3found=0
