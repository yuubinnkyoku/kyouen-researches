# elim_comp0_p111.py — 0等対 (2,2,2) union の comp0 パターン(1,1,1) の記号消去
#
# 行 h0={x,S0-x}, h1={y,S1-y}, h2={z,S2-z}、S1=S0+a, S2=S0+a+b (a,b,a+b != 0)。
# 補題Aより3円は互いに異なり、マッチングは完全:
#   A0 = {x,S0-x}(h0) + y(h1) + z(h2)
#   A1 = {y,S1-y}(h1) + x(h0) + (S2-z)(h2)
#   A2 = {z,S2-z}(h2) + (S0-x)(h0) + (S1-y)(h1)
# 211 条件（正しい補題1）:
#   E0: z^2 - S0 z + 2 S0 y - 2 y^2 - x(S0-x) + 2 = 0
#   E1: x^2 + (S2-z)^2 - S1 x - S1(S2-z) + 2y(S1-y) + 2 = 0
#   E2: (S0-x)^2 - S2(S0-x) + 2 S2 (S1-y) - 2(S1-y)^2 - z(S2-z) + 2 = 0
# E0-E1, E1-E2 は線形 → x,y を z で解き E0 に代入 → z の二次式 Q(z)=0。
# 判別式 Delta(S0,a,b) を計算し、整数解を探索・分類する。

from fractions import Fraction
from collections import defaultdict

# 多項式: 変数 (S0, a, b, z) → 係数 Fraction
def poly():
    return defaultdict(Fraction)

def p_add(p, q):
    r = poly()
    for k, v in p.items(): r[k] += v
    for k, v in q.items(): r[k] += v
    return {k: v for k, v in r.items() if v != 0}

def p_sub(p, q):
    r = poly()
    for k, v in p.items(): r[k] += v
    for k, v in q.items(): r[k] -= v
    return {k: v for k, v in r.items() if v != 0}

def p_mul(p, q):
    r = poly()
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            key = tuple(x + y for x, y in zip(k1, k2))
            r[key] += v1 * v2
    return {k: v for k, v in r.items() if v != 0}

def p_scale(p, c):
    if c == 0: return {}
    return {k: v * Fraction(c) for k, v in p.items()}

def mono(i=0, j=0, k=0, l=0, c=Fraction(1)):
    return {(i,j,k,l): Fraction(c)}

S0 = mono(i=1); A = mono(j=1); B = mono(k=1); Z = mono(l=1)
ONE = mono()

def p_pow(p, n):
    r = dict(ONE)
    for _ in range(n): r = p_mul(r, p)
    return r

# x_num = a^2(S0-b) - b^2(S0+b) + 2 b^2 z ; x = x_num / (2 a^2)
x_num = p_sub(p_mul(p_pow(A,2), p_sub(S0, B)), p_mul(p_pow(B,2), p_add(S0, B)))
x_num = p_add(x_num, p_scale(p_mul(p_pow(B,2), Z), 2))
# y_num = (a^2-2ab-b^2)S0 - 3a^2 b - 2 a b^2 - b^3 + 2(a+b)^2 z ; y = y_num / (4 a^2)
t = p_sub(p_sub(p_pow(A,2), p_scale(p_mul(A,B), 2)), p_pow(B,2))
y_num = p_mul(t, S0)
y_num = p_sub(y_num, p_scale(p_mul(p_pow(A,2), B), 3))
y_num = p_sub(y_num, p_scale(p_mul(A, p_pow(B,2)), 2))
y_num = p_sub(y_num, p_pow(B,3))
ab2 = p_pow(p_add(A, B), 2)
y_num = p_add(y_num, p_scale(p_mul(ab2, Z), 2))

# Q(z) = 4 x_num^2 - 2 y_num^2 + 16 a^4 z^2 - 8 a^2 S0 x_num + 8 a^2 S0 y_num - 16 a^4 S0 z + 32 a^4
Q = p_sub(p_scale(p_pow(x_num, 2), 4), p_scale(p_pow(y_num, 2), 2))
Q = p_add(Q, p_scale(p_mul(p_pow(A,4), p_pow(Z,2)), 16))
Q = p_sub(Q, p_scale(p_mul(p_mul(p_pow(A,2), S0), x_num), 8))
Q = p_add(Q, p_scale(p_mul(p_mul(p_pow(A,2), S0), y_num), 8))
Q = p_sub(Q, p_scale(p_mul(p_mul(p_pow(A,4), S0), Z), 16))
Q = p_add(Q, p_scale(p_pow(A,4), 32))

def coeffs_by_z(Q):
    A2 = poly(); A1 = poly(); A0c = poly()
    for (i,j,k,l), v in Q.items():
        if l == 2: A2[(i,j,k)] += v
        elif l == 1: A1[(i,j,k)] += v
        elif l == 0: A0c[(i,j,k)] += v
        else: raise ValueError
    return {k:v for k,v in A2.items() if v!=0}, {k:v for k,v in A1.items() if v!=0}, {k:v for k,v in A0c.items() if v!=0}

Ac, Bc, Cc = coeffs_by_z(Q)
print("deg(z^2) terms:", len(Ac), "deg(z) terms:", len(Bc), "const terms:", len(Cc))

# Delta = B^2 - 4 A C
Delta = p_sub(p_mul(Bc, Bc), p_scale(p_mul(Ac, Cc), 4))
print("Delta terms:", len(Delta))
# Delta の構造調査: 各変数への次数
degs = defaultdict(int)
for (i,j,k), v in Delta.items():
    degs[(i,j,k)] = 1
maxS = max(i for (i,j,k) in Delta)
maxa = max(j for (i,j,k) in Delta)
maxb = max(k for (i,j,k) in Delta)
print(f"Delta degree: S0^{maxS} a^{maxa} b^{maxb}")

def peval(p, s0, aa, bb):
    tot = Fraction(0)
    for (i,j,k), v in p.items():
        tot += v * Fraction(s0)**i * Fraction(aa)**j * Fraction(bb)**k
    return tot

# Delta の因数分解調査: 数値評価して構造を見る
# まず span-2 (S0,a,b)=(1,1,1) で Delta が平方であることを確認
d = peval(Delta, 1, 1, 1)
print("Delta(1,1,1) =", d, "= (", d.numerator**0.5 if d>0 else "-", ")^2?" )

# z の解も出す: z = (-B ± sqrt(Delta)) / (2A)
import math

def isqrt_frac(fr):
    if fr < 0: return None
    n, dd = fr.numerator, fr.denominator
    rn, rd = math.isqrt(n), math.isqrt(dd)
    if rn*rn == n and rd*rd == dd: return Fraction(rn, rd)
    return None

def solve_at(s0, aa, bb):
    a2 = peval(Ac, s0, aa, bb); b1 = peval(Bc, s0, aa, bb); c0 = peval(Cc, s0, aa, bb)
    if a2 == 0:
        return []
    disc = b1*b1 - 4*a2*c0
    r = isqrt_frac(disc)
    if r is None: return []
    out = []
    for sgn in (1, -1):
        num = -b1 + sgn*r
        if num % (2*a2) == 0:
            out.append(num / (2*a2))
    return out

def xn(s0, aa, bb, z):
    return (aa*aa*(s0-bb) - bb*bb*(s0+bb) + 2*bb*bb*z)
def xd(aa): return 2*aa*aa
def yn(s0, aa, bb, z):
    return ((aa*aa-2*aa*bb-bb*bb)*s0 - 3*aa*aa*bb - 2*aa*bb*bb - bb**3 + 2*(aa+bb)**2*z)
def yd(aa): return 4*aa*aa

def canonical(rows):
    variants = []
    def mk(f, rr):
        r = [sorted([f(v) for v in row]) for row in rr]
        mn = min(min(row) for row in r)
        return [[v-mn for v in row] for row in r]
    base = rows
    variants.append(mk(lambda v: v, base))
    variants.append(mk(lambda v: -v, base))
    flip = [base[2], base[1], base[0]]
    variants.append(mk(lambda v: v, flip))
    variants.append(mk(lambda v: -v, flip))
    variants.sort()
    return variants[0]

# 主探索: (S0, a, b) の整数範囲で解を列挙し、union を分類
LIMIT_S0 = 60
LIMIT_AB = 40
solutions = []
seen_can = {}
for s0 in range(-2*LIMIT_S0, 2*LIMIT_S0+1):
    for aa in range(-LIMIT_AB, LIMIT_AB+1):
        if aa == 0: continue
        for bb in range(-LIMIT_AB, LIMIT_AB+1):
            if bb == 0 or aa+bb == 0: continue
            S1 = s0+aa; S2 = s0+aa+bb
            # 行の2点が整数であるためには和と差の偶奇が揃う必要がある（後でチェック）
            for z in solve_at(s0, aa, bb):
                if (z*1000) != int(z*1000): continue
                z = Fraction(z) if not isinstance(z, Fraction) else z
                xf = Fraction(xn(s0,aa,bb,z), xd(aa))
                yf = Fraction(yn(s0,aa,bb,z), yd(aa))
                if xf.denominator != 1 or yf.denominator != 1: continue
                x = int(xf); y = int(yf); zz = int(z)
                row0 = (x, s0-x); row1 = (y, S1-y); row2 = (zz, S2-zz)
                if row0[0] == row0[1] or row1[0] == row1[1] or row2[0] == row2[1]:
                    continue  # 行内重複
                rows = [sorted(row0), sorted(row1), sorted(row2)]
                can = canonical(rows)
                if str(can) not in seen_can:
                    seen_can[str(can)] = (rows, (s0,aa,bb), (x,y,zz))
                solutions.append(((s0,aa,bb),(x,y,zz), rows))

print(f"\ninteger solutions found: {len(solutions)}")
uniq = {}
for (sums, xyz, rows) in solutions:
    key = str(canonical(rows))
    uniq[key] = (sums, xyz, rows)
print(f"unique unions: {len(uniq)}")
for key, (sums, xyz, rows) in sorted(uniq.items(), key=lambda kv: str(kv[1][2])):
    print("  rows", rows, "sums", sums, "xyz", xyz, "can", key)

# Delta の因数構造の手掛かり: b=1 に固定して S0,a の多項式として印刷
def print_poly(p, fixed=None, name="P"):
    terms = []
    for (i,j,k), v in sorted(p.items(), reverse=True):
        terms.append(f"{v}*S0^{i}*a^{j}*b^{k}")
    print(name, " = " + " + ".join(terms[:40]) + (" ..." if len(terms)>40 else ""))

print("\n--- Delta structure (first terms) ---")
print_poly(Delta, name="Delta")
