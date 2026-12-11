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

# --- Delta == 1024*a^4*G の記号検証（3 変数 (S0,a,b) 空間）---
# G = s^2 p^2 + 8 s^2 p - 4 p^2 - s^4, s = a+b, p = ab
# S0 依存の完全消滅（係数辞書の完全一致として機械検証）
from fractions import Fraction
def m3(i=0, j=0, k=0, c=Fraction(1)):
    return {(i,j,k): Fraction(c)}
A = m3(j=1); B = m3(k=1)
S = p_add(A, B); P = p_mul(A, B)
S2 = p_pow(S, 2); P2 = p_pow(P, 2)
G = p_sub(p_add(p_mul(S2, P2), p_scale(p_mul(S2, P), 8)), p_add(p_scale(P2, 4), p_pow(S, 4)))
target = p_scale(p_mul(p_pow(A, 4), G), 1024)
same = (dict(target) == dict(Delta))
print("Delta == 1024*a^4*G symbolically (exact dict equality):", same)
print("Delta terms:", len(Delta), "target terms:", len(target))
if not same:
    dk = set(Delta); tk = set(target)
    diff = [(k, Delta.get(k, Fraction(0)), target.get(k, Fraction(0))) for k in dk | tk if Delta.get(k, Fraction(0)) != target.get(k, Fraction(0))]
    print("mismatch count:", len(diff), "sample:", diff[:8])
    raise SystemExit(1)
def peval3(p, aa, bb):
    return sum(v * Fraction(aa)**j * Fraction(bb)**k for (i, j, k), v in p.items())
print("G(1,1) =", peval3(G, 1, 1), "(= 16 = 4^2)")
print("G(2,1) =", peval3(G, 2, 1), "(非平方)")
print("G(2,2) =", peval3(G, 2, 2), "(非平方)")
print("G(3,1) =", peval3(G, 3, 1), "(非平方)")
print("Delta(S0=1,a=1,b=1) =", sum(v * 1**i * 1**j * 1**k for (i,j,k), v in Delta.items()), "(= 16384 = 128^2)")
print("DELTA-G VERIFY: ALL PASS" if same else "FAIL")
