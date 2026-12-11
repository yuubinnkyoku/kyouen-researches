# elim_comp0_configs.py — 0等対 comp0 パターン {0,0,2}/{2,2,0}/{1,1,0}/{1,1,2} の記号消去（v2）
#
# 定理 EQ4（本スクリプトの検証対象）: 3×m 行フル（K1671 規約）で行和が
# 両々 distinct（0 等対）の (2,2,2) union は、ダブル行パターン型 {2,1,0} の
# comp0 被覆三重項を宿さない（ℝ 上・全称）。
#   {0,0,2}（と鏡映 {2,2,0}）: Case y_d=y0 → (y0−z0)²+1=0（和二乗矛盾）
#     Case y_d=y1 → (dz−2dy)²S1²+2dz(dz−dy)(dz−2dy)S1+dz²[(dz−dy)²+4]=0
#       判別式 −16dz²(dz−2dy)² ≤ 0・A ≥ 0・C > 0 → 実解なし
#   {1,1,0}（と鏡映 {1,1,2}）: (y_c,z_d)=(y0,z0)/(y1,z0) → (y_c−z0)²+1=0
#     (y0,z1)/(y1,z1) → R = S1²[½(S1²±dyS1+dz(dz±dy))²+2(S1−dz)²] = 0
#       → S1=dz ∧ 第1平方=0 → S1=dz=∓dy（退化）→ x0²=−z1²−2<0 → 実解なし
#
# 規約（K2120 補題 1〔訂正版〕・主張 53 と同一）:
#   行 h0={x0,x1}(和 S0), h1={y0,y1}(和 S1), h2={z0,z1}(和 S2)。並進で S0=0。
#   dy=y0−y1, dz=z0−z1; y0=(S1+dy)/2, z0=(S2+dz)/2, v=y0y1, w=z0z1, u=x0x1。
#   x0+x1=0 → x1=−x0, u=−x0²。211 条件（S0=0）:
#     E0 (行0ダブル, singles y@h1,z@h2): z² − 2y² − u + 2 = 0
#     E1 (行1ダブル, singles x@h0,z@h2): z² − S1 z + x² − S1 x + 2v + 2 = 0
#     E2 (行2ダブル, singles x@h0,y@h1): x² − S2 x + 2 S2 y − 2 y² − w + 2 = 0
#
# 完全マッチング補題（{0,0,2}: A,B 行0ダブル）: A,B のシングルが行1で一致すれば
#   E0 の z 二次式（根和 = S0 = 0）より S2 = 0 = S0 で矛盾、行2で一致すれば
#   y² の対称性より S1 = 0 = S0 で矛盾 → シングルは完全マッチング。
#   WLOG（z ラベル交換）A=(y0,z0), B=(y1,z1)。
#   （{1,1,0}: A,B 行1ダブル、同様に根和論法で S2=S1 / S0=S1 矛盾 → 完全
#   マッチング、WLOG A=(x0,z0), B=(x1,z1)。）
#
# 検証内容:
#   Part 1: det4（4点共円行列式）⟺ E0/E1/E2 の数値交叉確認（独立・幾何側）
#   Part 2: {0,0,2} Case A/B の全還元ステップの多項式恒等式
#   Part 3: {1,1,0} Case 1–4 の全還元ステップの多項式恒等式（SOS 因数分解込み）
#   Part 4: 退化ケース（S1=dz）の直接計算 → x0² = −z1²−2 < 0
#   Part 5: 数値スポットチェック（恒等式の両側を独立評価）

from fractions import Fraction
from collections import defaultdict
import random
import itertools

VARS = ["S1", "S2", "dy", "dz"]
VIDX = {v: i for i, v in enumerate(VARS)}

def mono(**kw):
    return {tuple(kw.get(v, 0) for v in VARS): Fraction(1)}

def const(c):
    if c == 0: return {}
    return {tuple([0]*len(VARS)): Fraction(c)}

def padd(p, q):
    r = defaultdict(Fraction)
    for k, v in p.items(): r[k] += v
    for k, v in q.items(): r[k] += v
    return {k: v for k, v in r.items() if v != 0}

def psub(p, q):
    r = defaultdict(Fraction)
    for k, v in p.items(): r[k] += v
    for k, v in q.items(): r[k] -= v
    return {k: v for k, v in r.items() if v != 0}

def pmul(p, q):
    r = defaultdict(Fraction)
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            key = tuple(a+b for a, b in zip(k1, k2))
            r[key] += v1*v2
    return {k: v for k, v in r.items() if v != 0}

def pscale(p, c):
    c = Fraction(c)
    if c == 0: return {}
    return {k: v*c for k, v in p.items()}

def ppow(p, n):
    r = const(1)
    for _ in range(n): r = pmul(r, p)
    return r

def pdiv(p, q):
    (qk, qc), = q.items()
    r = {}
    for k, v in p.items():
        nk = tuple(a-b for a, b in zip(k, qk))
        assert all(e >= 0 for e in nk), f"negative exponent: {nk}"
        r[nk] = v/qc
    return r

def psub_var_rat(p, var, num, den):
    """var → num/den の代入。戻り値は p·den^D（D = var の最高次数）。
    den ≠ 0 の仮定下で p = 0 ⟺ 戻り値 = 0。"""
    i = VIDX[var]
    D = max((k[i] for k in p), default=0)
    r = const(0)
    for k, v in p.items():
        d = k[i]
        kk = list(k); kk[i] = 0; kk = tuple(kk)
        term = pmul(ppow(num, d), ppow(den, D-d))
        term = pmul(term, {kk: Fraction(1)})
        term = pscale(term, v)
        r = padd(r, term)
    return r

def peval(p, **vals):
    tot = Fraction(0)
    for k, v in p.items():
        t = v
        for var, e in zip(VARS, k):
            t *= Fraction(vals[var])**e
        tot += t
    return tot

def pstr(p, maxlen=600):
    terms = []
    for k, v in sorted(p.items(), reverse=True):
        if v == 0: continue
        mstr = "*".join((VARS[i] + (f"^{k[i]}" if k[i] > 1 else "")) for i, e in enumerate(k) if e)
        if not mstr: terms.append(str(v))
        else: terms.append(f"{v}*{mstr}" if v != 1 else mstr)
    s = " + ".join(terms) if terms else "0"
    return s[:maxlen]

def is_zero(p): return not p

checks = []
def check(name, poly):
    ok = is_zero(poly)
    checks.append((name, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
    if not ok:
        print("   residual:", pstr(poly))
    return ok

# ---------- 基本量（S0=0 正規化）----------
S1 = mono(S1=1); S2 = mono(S2=1); DY = mono(dy=1); DZ = mono(dz=1)
TWO = const(2)

y0 = pdiv(padd(S1, DY), TWO)
y1 = psub(pdiv(S1, TWO), pdiv(DY, TWO))
z0 = pdiv(padd(S2, DZ), TWO)
z1 = psub(pdiv(S2, TWO), pdiv(DZ, TWO))
v_ = pdiv(psub(ppow(S1, 2), ppow(DY, 2)), const(4))
w_ = pdiv(psub(ppow(S2, 2), ppow(DZ, 2)), const(4))

# ============================================================
# Part 1: det4 ⟺ E0/E1/E2 の数値交叉確認（幾何との接続・独立実装）
# ============================================================
print("== Part 1: det4 cross-check (geometry <-> algebra) ==")

def det4(p1, p2, p3, p4):
    pts = [p1, p2, p3, p4]
    M = [[x, y, x*x+y*y, 1] for (x, y) in pts]
    det = 0
    for perm in itertools.permutations(range(4)):
        # parity of perm
        vis = [False]*4; s = 1
        for i in range(4):
            if not vis[i]:
                j, l = i, 0
                while not vis[j]:
                    vis[j] = True; j = perm[j]; l += 1
                s *= (-1)**(l-1)
        prod = 1
        for i in range(4): prod *= M[i][perm[i]]
        det += s*prod
    return det

rng = random.Random(20261211)
n_mismatch = 0
n_valid = 0
for _ in range(3000):
    p, q, x, y = (rng.randint(-8, 8) for _ in range(4))
    if p == q: continue  # 行は2点からなる（異なる点）。p=q は det4 が自明に0
    n_valid += 1
    S0 = p+q; pq = p*q
    e0 = y*y - S0*y + 2*S0*x - 2*x*x - pq + 2
    if (e0 == 0) != (det4((p,0),(q,0),(x,1),(y,2)) == 0):
        n_mismatch += 1
check(f"P1: E0(0,1,2) ⟺ det4, {n_valid} random nondegenerate points (mismatch {n_mismatch})",
      const(0) if n_mismatch == 0 else const(1))

n_mismatch = 0
n_valid = 0
for _ in range(3000):
    x, y, yp, z = (rng.randint(-8, 8) for _ in range(4))
    if y == yp: continue
    n_valid += 1
    S1v = y+yp; v = y*yp
    e1 = z*z - S1v*z + x*x - S1v*x + 2*v + 2
    if (e1 == 0) != (det4((x,0),(y,1),(yp,1),(z,2)) == 0):
        n_mismatch += 1
check(f"P1: E1(1,0,2) ⟺ det4, {n_valid} random nondegenerate points (mismatch {n_mismatch})",
      const(0) if n_mismatch == 0 else const(1))

n_mismatch = 0
n_valid = 0
for _ in range(3000):
    x, y, z, zp = (rng.randint(-8, 8) for _ in range(4))
    if z == zp: continue
    n_valid += 1
    S2v = z+zp; w = z*zp
    e2 = x*x - S2v*x + 2*S2v*y - 2*y*y - w + 2
    if (e2 == 0) != (det4((x,0),(y,1),(z,2),(zp,2)) == 0):
        n_mismatch += 1
check(f"P1: E2(2,0,1) ⟺ det4, {n_valid} random nondegenerate points (mismatch {n_mismatch})",
      const(0) if n_mismatch == 0 else const(1))

# ============================================================
# Part 2: {0,0,2} — A,B 行0ダブル（完全マッチング WLOG (y0,z0),(y1,z1)）、
#         C 行2ダブル（singles x_c∈{x0,−x0}, y_d∈{y0,y1}）
#   E0(y0,z0)=0 → u = z0²−2y0²+2 → x0² = 2y0²−z0²−2   [β0]
#   M1: dz·S2 = 2dy·S1（E0(y1,z1)−E0(y0,z0) の差）
#   E2(C) の x_c² を x0² で置換 → S2·x_c = X（線形化）→ X² = S2²·x0²
# ============================================================
print("\n== Part 2: {0,0,2} ==")
# --- Case A (y_d = y0): X_A = 2S2y0 − w − z0² ---
X_A = psub(psub(pmul(pmul(TWO, S2), y0), w_), ppow(z0, 2))
lhs_A = psub(ppow(X_A, 2), pmul(ppow(S2, 2), psub(psub(pmul(TWO, ppow(y0, 2)), ppow(z0, 2)), const(2))))
rhs_A = pmul(pmul(TWO, ppow(S2, 2)), padd(ppow(psub(y0, z0), 2), const(1)))
check("002-A: X_A² − S2²(2y0²−z0²−2) == 2S2²[(y0−z0)²+1]", psub(lhs_A, rhs_A))

# --- Case B (y_d = y1): X_B = 2dyS1 + S2(S1−dy) − S2(S2+dz)/2 ---
X_B_def = padd(pmul(pmul(TWO, DY), S1),
               psub(pmul(S2, psub(S1, DY)), pmul(pdiv(S2, TWO), padd(S2, DZ))))
X_B_E2 = psub(padd(psub(pmul(TWO, ppow(y0, 2)), ppow(z0, 2)),
                   psub(pmul(pmul(TWO, S2), y1), pmul(TWO, ppow(y1, 2)))), w_)
check("002-B: X_B two representations agree", psub(X_B_def, X_B_E2))
constraint_B = psub(ppow(X_B_def, 2), pmul(ppow(S2, 2), psub(psub(pmul(TWO, ppow(y0, 2)), ppow(z0, 2)), const(2))))
cleared_B = psub_var_rat(constraint_B, "S2", pmul(pmul(TWO, DY), S1), DZ)
# quadB = (dz−2dy)²S1² + 2dz(dz−dy)(dz−2dy)S1 + dz²((dz−dy)²+4)
quadB = pmul(ppow(psub(DZ, pmul(TWO, DY)), 2), ppow(S1, 2))
quadB = padd(quadB, pmul(pmul(pmul(pmul(const(2), DZ), psub(DZ, DY)), psub(DZ, pmul(TWO, DY))), S1))
quadB = padd(quadB, pmul(ppow(DZ, 2), padd(ppow(psub(DZ, DY), 2), const(4))))
rhs_B = pmul(pmul(const(2), pmul(ppow(DY, 2), ppow(S1, 2))), quadB)
check("002-B: dz⁴·constraint|_{S2=2dyS1/dz} == 2dy²S1²·quadB", psub(cleared_B, rhs_B))
Aq = ppow(psub(DZ, pmul(TWO, DY)), 2)
Bq = pmul(pmul(pmul(const(2), DZ), psub(DZ, DY)), psub(DZ, pmul(TWO, DY)))
Cq = pmul(ppow(DZ, 2), padd(ppow(psub(DZ, DY), 2), const(4)))
check("002-B: disc(quadB) == −16dz²(dz−2dy)²",
      padd(psub(ppow(Bq, 2), pmul(const(4), pmul(Aq, Cq))),
           pmul(const(16), pmul(ppow(DZ, 2), ppow(psub(DZ, pmul(TWO, DY)), 2)))))
# 退化 dz=2dy: quadB == 4dy²(dy²+4)
check("002-B: quadB|_{dz=2dy} == 4dy²(dy²+4)",
      psub(psub_var_rat(quadB, "dz", pmul(TWO, DY), const(1)),
           pmul(const(4), pmul(ppow(DY, 2), padd(ppow(DY, 2), const(4))))))

# ============================================================
# Part 3: {1,1,0} — A,B 行1ダブル（完全マッチング WLOG (x0,z0),(x1,z1)）、
#         C 行0ダブル（singles y_c∈{y0,y1}, z_d∈{z0,z1}）
#   (i'): dz(S2−S1) = 2S1·x0   [E1(x1,z1)−E1(x0,z0)=0, x1=−x0]
#   (α) E1(x0,z0)=0, (β) E0(C): x0² = 2y_c²−z_d²−2
#   → S1·x0 = W := z0²−S1z0+2y_c²−z_d²+2v   [(α) に (β) を代入して線形化]
#   → W² = S1²(2y_c²−z_d²−2)                [(β) を再代入]
#   → dz(S2−S1) = 2W                        [(i') と結合] → 2[F]+[F'] = 0
# ============================================================
print("\n== Part 3: {1,1,0} ==")

def W_of(yc, zd):
    return padd(psub(ppow(z0, 2), pmul(S1, z0)),
                psub(padd(pmul(TWO, ppow(yc, 2)), pmul(TWO, v_)), ppow(zd, 2)))

def Fp_of(yc, zd):
    """[F'] = S2²−2S1S2+dz²+8y_c²−4z_d²+8v（[F]: dz(S2−S1)=2W と同値）"""
    return padd(psub(ppow(S2, 2), pmul(pmul(TWO, S1), S2)),
                padd(padd(ppow(DZ, 2), psub(pmul(const(8), ppow(yc, 2)), pmul(const(4), ppow(zd, 2)))),
                     pmul(const(8), v_)))

# [F] == dz(S2−S1)−2W。2[F] + [F'] == 0（×2 展開で移項しただけ）
for nm, (yc, zd) in [("110-1", (y0, z0)), ("110-2", (y1, z0)), ("110-3", (y0, z1)), ("110-4", (y1, z1))]:
    F_ = psub(pmul(DZ, psub(S2, S1)), pmul(TWO, W_of(yc, zd)))
    check(f"{nm}: 2[F]+[F'] == 0  ([F]=dz(S2−S1)−2W, [F']=S2²−2S1S2+dz²+8y_c²−4z_d²+8v)",
          padd(pmul(F_, TWO), Fp_of(yc, zd)))

# Case 1 (y_c,z_d)=(y0,z0): W = S1(2y0−z0)
W1 = W_of(y0, z0)
check("110-1: W(y0,z0) == S1(2y0−z0)", psub(W1, pmul(S1, psub(pmul(TWO, y0), z0))))
constraint1 = psub(ppow(W1, 2), pmul(ppow(S1, 2), psub(psub(pmul(TWO, ppow(y0, 2)), ppow(z0, 2)), const(2))))
check("110-1: W1²−S1²(2y0²−z0²−2) == 2S1²[(y0−z0)²+1]",
      psub(constraint1, pmul(pmul(TWO, ppow(S1, 2)), padd(ppow(psub(y0, z0), 2), const(1)))))

# Case 2 (y_c,z_d)=(y1,z0): W = S1(2y1−z0)
W2 = W_of(y1, z0)
check("110-2: W(y1,z0) == S1(2y1−z0)", psub(W2, pmul(S1, psub(pmul(TWO, y1), z0))))
constraint2 = psub(ppow(W2, 2), pmul(ppow(S1, 2), psub(psub(pmul(TWO, ppow(y1, 2)), ppow(z0, 2)), const(2))))
check("110-2: W2²−S1²(2y1²−z0²−2) == 2S1²[(y1−z0)²+1]",
      psub(constraint2, pmul(pmul(TWO, ppow(S1, 2)), padd(ppow(psub(y1, z0), 2), const(1)))))

# Case 3 (y_c,z_d)=(y0,z1): [F'3]: S2(dz−S1)+2S1(S1+dy)=0
F3_claim = padd(pmul(S2, psub(DZ, S1)), pmul(pmul(TWO, S1), padd(S1, DY)))
check("110-3: [F'](y0,z1) == 2[S2(dz−S1)+2S1(S1+dy)]", psub(Fp_of(y0, z1), pmul(TWO, F3_claim)))
# Case 4 (y_c,z_d)=(y1,z1): [F'4]: S2(dz−S1)+2S1(S1−dy)=0
F4_claim = padd(pmul(S2, psub(DZ, S1)), pmul(pmul(TWO, S1), psub(S1, DY)))
check("110-4: [F'](y1,z1) == 2[S2(dz−S1)+2S1(S1−dy)]", psub(Fp_of(y1, z1), pmul(TWO, F4_claim)))

# Case 3 の消去: S2 → 2S1(S1+dy)/(S1−dz) を constraint3 に代入 → R3 = S1²·Q3
W3 = W_of(y0, z1)
constraint3 = psub(ppow(W3, 2), pmul(ppow(S1, 2), psub(psub(pmul(TWO, ppow(y0, 2)), ppow(z1, 2)), const(2))))
R3 = psub_var_rat(constraint3, "S2", pmul(pmul(TWO, S1), padd(S1, DY)), psub(S1, DZ))
# Q3 := ½(S1²+dyS1+dz(dy+dz))² + 2(S1−dz)²
Q3 = padd(pdiv(ppow(padd(ppow(S1, 2), padd(pmul(DY, S1), pmul(DZ, padd(DY, DZ)))), 2), TWO),
          pmul(TWO, ppow(psub(S1, DZ), 2)))
claim_R3 = pmul(ppow(S1, 2), Q3)
check("110-3: R3 == S1²·Q3,  Q3 = ½(S1²+dyS1+dz(dy+dz))²+2(S1−dz)²", psub(R3, claim_R3))

# Case 4 の消去: S2 → 2S1(S1−dy)/(S1−dz) を constraint4 に代入 → R4 = S1²·Q4
W4 = W_of(y1, z1)
constraint4 = psub(ppow(W4, 2), pmul(ppow(S1, 2), psub(psub(pmul(TWO, ppow(y1, 2)), ppow(z1, 2)), const(2))))
R4 = psub_var_rat(constraint4, "S2", pmul(pmul(TWO, S1), psub(S1, DY)), psub(S1, DZ))
# Q4 := ½(S1²−dyS1+dz(dz−dy))² + 2(S1−dz)²
Q4 = padd(pdiv(ppow(padd(psub(ppow(S1, 2), pmul(DY, S1)), pmul(DZ, psub(DZ, DY))), 2), TWO),
          pmul(TWO, ppow(psub(S1, DZ), 2)))
claim_R4 = pmul(ppow(S1, 2), Q4)
check("110-4: R4 == S1²·Q4,  Q4 = ½(S1²−dyS1+dz(dz−dy))²+2(S1−dz)²", psub(R4, claim_R4))

# R4 == R3(−dy) の対称性（y0↔y1 鏡映）
R3_neg = {}
for k, val in R3.items():
    kk = list(k); e = kk[VIDX["dy"]]
    R3_neg[tuple(kk)] = val * (Fraction(-1)**e)
check("110-4: R4 == R3(−dy)（y0↔y1 対称性）", psub(R4, R3_neg))

# ============================================================
# Part 4: 退化ケース S1 = dz（[F'3]/[F'4] の S2 係数が消える場合）
#   Case 3: S1=dz ∧ [F'3]=0 → S1=−dy。このとき constraint3 == 2S1²(z1²+1)
#     （z1=(S2−S1)/2）。特に β: x0² = −z1²−2 < 0 → 実解なし。
#   Case 4: S1=dz ∧ [F'4]=0 → S1=+dy。constraint4 == 2S1²(z1²+1)。
# ============================================================
print("\n== Part 4: degenerate S1=dz ==")

def subst_lin(p, dy_sign, dz_to_S1=True):
    """dy → dy_sign·S1, dz → S1 の代入（S2 は自由）。戻り値は (S1,S2) の多項式。"""
    r = defaultdict(Fraction)
    for k, val in p.items():
        a, b, c, d = k
        key = (a + c + d, b, 0, 0)
        r[key] += val * (Fraction(-1)**c if dy_sign == -1 else Fraction(1))
    return {k: v for k, v in r.items() if v != 0}

z1sq_p1 = padd(pdiv(ppow(psub(S2, S1), 2), const(4)), const(1))
claim_deg = pmul(pmul(TWO, ppow(S1, 2)), z1sq_p1)
check("110-3-deg: constraint3|_{dy=−S1,dz=S1} == 2S1²(z1²+1)",
      psub(subst_lin(constraint3, -1), claim_deg))
check("110-4-deg: constraint4|_{dy=+S1,dz=S1} == 2S1²(z1²+1)",
      psub(subst_lin(constraint4, +1), claim_deg))

# ============================================================
# Part 5: 数値スポットチェック（恒等式の両側を独立評価して一致確認）
# ============================================================
print("\n== Part 5: numeric spot checks ==")
def numcheck(name, p, q):
    bad = 0
    for _ in range(200):
        vals = {var: Fraction(rng.randint(-20, 20), rng.randint(1, 5)) for var in VARS}
        if peval(p, **vals) != peval(q, **vals):
            bad += 1
            print("  mismatch at", vals)
            break
    check(f"P5: {name}", const(0) if bad == 0 else const(1))

numcheck("002-A identity", lhs_A, rhs_A)
numcheck("002-B cleared identity", cleared_B, rhs_B)
numcheck("110-1 constraint identity", constraint1,
         pmul(pmul(TWO, ppow(S1, 2)), padd(ppow(psub(y0, z0), 2), const(1))))
numcheck("110-3 R3 == S1²·Q3", R3, claim_R3)
numcheck("110-4 R4 == S1²·Q4", R4, claim_R4)
numcheck("110-3-deg", subst_lin(constraint3, -1), claim_deg)
numcheck("110-4-deg", subst_lin(constraint4, +1), claim_deg)

# (α)+(β) → S1x0 = W の線形化ステップの数値検証:
#   α' := (α)|_{x0²→(2y_c²−z_d²−2)} == W − S1·x0（x0 も乱数で評価）
bad = 0
for _ in range(500):
    S1n = Fraction(rng.randint(-10, 10)); S2n = Fraction(rng.randint(-10, 10))
    dyn = Fraction(rng.randint(-10, 10)); dzn = Fraction(rng.randint(-10, 10))
    x0n = Fraction(rng.randint(-10, 10))
    y0n = (S1n+dyn)/2; y1n = (S1n-dyn)/2
    z0n = (S2n+dzn)/2; z1n = (S2n-dzn)/2
    vn = y0n*y1n
    for (ycn, zdn) in [(y0n, z0n), (y1n, z0n), (y0n, z1n), (y1n, z1n)]:
        alpha_prime = z0n*z0n - S1n*z0n + (2*ycn*ycn - zdn*zdn - 2) - S1n*x0n + 2*vn + 2
        Wn = z0n*z0n - S1n*z0n + 2*ycn*ycn - zdn*zdn + 2*vn
        if alpha_prime != Wn - S1n*x0n:
            bad += 1
            print(f"  alpha' mismatch: S1={S1n} dy={dyn} dz={dzn}")
            break
    if bad: break
check(f"P5: (α)+(β) ⟹ S1x0=W の線形化（α' == W−S1x0, {bad} mismatches)",
      const(0) if bad == 0 else const(1))

print("\n=== SUMMARY ===")
npass = sum(1 for _, o in checks if o)
print(f"{npass}/{len(checks)} checks " + ("ALL PASS" if npass == len(checks) else "SOME FAILED"))
