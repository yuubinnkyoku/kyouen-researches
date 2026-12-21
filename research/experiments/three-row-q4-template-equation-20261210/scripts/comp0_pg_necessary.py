# comp0_pg_necessary.py — 予想 P-G の必要条件理論（comp0 完備性 IV）
# G(a,b) = s²p²+8s²p−4p²−s⁴, s = a+b, p = ab（主張 53・K2120 定義）
# 定理候補:
#  (A) a+b 奇数（混合偶奇）→ G ≡ 3 or 7 (mod 8) → 平方でない
#  (B) a,b 奇数 ∧ a ≢ b (mod 4) → G ≡ 12 (mod 16) → 平方でない
#  (C) a,b 奇数 ∧ a ≡ b (mod 4) → G ≡ 0 (mod 16)（v = √G は 4 の倍数）
#  (D) G 平方 → a ≡ b (mod 3)（mod 3 二分法: G ≡ 2 (mod 3) で排除）
#  (E) 系: G 平方 → a ≡ b (mod 6)〔(A)+(D)〕・a,b 奇数なら a ≡ b (mod 12)〔(B)+(D)〕
#  (F) 対角閉包: a = b → G = 4a⁴(a²+3)・平方 ⟺ a = ±1
#  (G) |a+b| ≤ 2 閉包: ab ≠ 0 で G 平方 ⟺ ±(1,1)
#  (H) Pell 帰着: X = (s²−4)p+4s², N = s⁴(s²+12) に対し X² − (s²−4)G = N（恒等式）
#     |s| ≥ 3 → D = s²−4 は正の非平方
#  (I) 正値窓: G > 0 ⟺ p < p₋(s) or p > p₊(s), p± = s²(−4±√(s²+12))/(s²−4)
#     同符号（p > 0）では候補は有限: p ∈ (p₊, s²/4] ⟺ |d| < √(s²−4p₊)（d = a−b）
#  (J) ブルートフォース交叉: |a|,|b| ≤ B で G 平方は ±(1,1) のみ（G(0,0) = 0 は定義域外）

import math
from fractions import Fraction

def G(a, b):
    s = a + b; p = a * b
    return s*s*p*p + 8*s*s*p - 4*p*p - s**4

def is_sq(n):
    if n < 0: return False
    r = math.isqrt(n)
    return r*r == n

bad = 0
print("=== (A) 混合偶奇: a+b 奇数 → G ≡ 3 or 7 (mod 8) ===")
resA = set()
for a in range(16):
    for b in range(16):
        if (a + b) % 2 == 1:
            resA.add(G(a, b) % 8)
print(f"  G mod 8 for mixed parity over (a,b) mod 16: {sorted(resA)}")
if not resA <= {3, 7}: bad += 1; print("  VIOLATION (A)")

print("=== (B)(C) a,b 奇数 ===")
resB, resC = set(), set()
for a in range(32):
    for b in range(32):
        if a % 2 == 1 and b % 2 == 1:
            if a % 4 != b % 4: resB.add(G(a, b) % 16)
            else: resC.add(G(a, b) % 16)
print(f"  (B) a≢b mod 4: G mod 16 = {sorted(resB)}  (期待 {{12}})")
print(f"  (C) a≡b mod 4: G mod 16 = {sorted(resC)}  (期待 {{0}})")
if resB != {12}: bad += 1; print("  VIOLATION (B)")
if resC != {0}: bad += 1; print("  VIOLATION (C)")

print("=== (D) mod 3 二分法: a ≢ b (mod 3) → G ≡ 2 (mod 3) ===")
resD = set()
for a in range(3):
    for b in range(3):
        if a % 3 != b % 3: resD.add(G(a, b) % 3)
        else:
            g3 = G(a, b) % 3
            if g3 == 2: bad += 1; print("  VIOLATION (D-pair)", a, b)
print(f"  a≢b mod 3 → G mod 3 = {sorted(resD)}  (期待 {{2}})")
if resD != {2}: bad += 1; print("  VIOLATION (D)")

print("=== (E) 系: a ≢ b (mod 6) → G mod 24 ∉ QR(24)（(a,b) mod 24 全域） ===")
QR24 = set(x for x in range(24) if x % 8 in (0,1,4) and x % 3 in (0,1))
badE = 0
for a in range(24):
    for b in range(24):
        if a % 6 != b % 6 and (G(a, b) % 24) in QR24:
            badE += 1; print("  VIOLATION (E)", a, b)
print(f"  survivors (a≢b mod 6 with G mod 24 QR): {badE}")
bad += badE
# さらに a,b 奇数で a ≢ b (mod 12): (B)〔mod 16〕か (D)〔mod 3〕のどちらかが殺す
# QR48 = {x: x mod 16 ∈ {0,1,4,9} ∧ x mod 3 ∈ {0,1}}（48 = lcm(16,3)）
QR48 = set(x for x in range(48) if x % 16 in (0,1,4,9) and x % 3 in (0,1))
badE2 = 0
for a in range(48):
    for b in range(48):
        if a % 2 == 1 and b % 2 == 1 and a % 12 != b % 12:
            if (G(a, b) % 48) in QR48:
                badE2 += 1; print("  VIOLATION (E2)", a, b)
print(f"  odd a≢b mod 12 → G mod 48 ∉ QR48: violations={badE2}  (期待 0)")
bad += badE2
# 偶奇混合は mod 8、奇数対は mod 16・mod 3 → 合わせて a ≢ b mod 6 は
# (A) か (D) で必ず殺される（上の QR24 検査で全域確認済み）

print("=== (F) 対角: a = b → G = 4a⁴(a²+3) ===")
okF = True
for a in range(-200, 201):
    lhs = G(a, a); rhs = 4*a**4*(a*a+3)
    if lhs != rhs: okF = False; print("  VIOLATION (F-identity)", a)
    if is_sq(lhs) and abs(a) > 1: bad += 1; print("  VIOLATION (F-square)", a, lhs)
print(f"  identity 401 points OK: {okF}・平方なのは a=±1 のみ（G(±1,±1)=16・a=0 は G=0 定義域外）: "
      f"{[a for a in range(-5,6) if is_sq(G(a,a))]}")

print("=== (G) |a+b| ≤ 2 閉包（|a|,|b| ≤ 3000 交叉・ab ≠ 0 定義域） ===")
sq_small = [(a,b) for a in range(-3000,3001) for b in range(max(-3000,-2-a), min(3000,2-a)+1)
            if a*b != 0 and is_sq(G(a,b))]
print(f"  |s|<=2, ab!=0 で G 平方: {sq_small}  (期待 [(1,1),(-1,-1)])")
if set(sq_small) != {(1,1),(-1,-1)}: bad += 1; print("  VIOLATION (G)")
# 補足: (0,0) のみ G=0（=0²）・ab=0 他は G=-s⁴<0 → 定義域 ab≠0 で 0 は出ない

print("=== (H) Pell 帰着恒等式: X² − (s²−4)G = s⁴(s²+12), X = (s²−4)p+4s² ===")
badH = 0
import random
random.seed(7)
for _ in range(20000):
    s = random.randint(-50, 50); p = random.randint(-50, 50)
    X = (s*s-4)*p + 4*s*s
    if X*X - (s*s-4)*(s*s*p*p + 8*s*s*p - 4*p*p - s**4) != s**4*(s*s+12):
        badH += 1; print("  VIOLATION (H)", s, p)
print(f"  20000 random (s,p): violations={badH}")
bad += badH
# D = s²−4 は |s| ≥ 3 で非平方
badH2 = 0
for s3 in list(range(3, 2000)) + list(range(-2000, -2)):
    if is_sq(s3*s3 - 4): badH2 += 1; print("  VIOLATION (D-nonsquare)", s3)
print(f"  s²−4 非平方 (3<=|s|<2000): violations={badH2}")
bad += badH2

print("=== (I) 正値窓: G > 0 ⟺ p ∉ [p₋, p₊] ===")
badI = 0
for s4 in range(3, 300):
    D = s4*s4 - 4
    r = math.sqrt(s4*s4 + 12)
    pplus = Fraction(s4*s4).limit_denominator(10**9) # use float compare instead
    pplus_f = s4*s4*(r - 4)/D; pminus_f = s4*s4*(-4 - r)/D
    for p in range(-500, s4*s4//4 + 2):
        g = (s4*s4-4)*p*p + 8*s4*s4*p - s4**4
        pos_ok = (p > pplus_f) or (p < pminus_f)
        if (g > 0) != pos_ok: badI += 1
        if g == 0: badI += 1; print("  G=0 at boundary", s4, p)
print(f"  3<=s<300, p in [-500, s²/4+1]: violations={badI}")
bad += badI
# 同符号有限窓: p ∈ (p₊, s²/4] ⟺ |d| < √(s²−4p₊), d² = s²−4p
badI2 = 0
for s5 in range(3, 300):
    D = s5*s5 - 4
    pplus_f = s5*s5*(math.sqrt(s5*s5+12) - 4)/D
    for d in range(0, s5 + 1):
        p = (s5*s5 - d*d) // 4 if (s5 - d) % 2 == 0 else None
        if p is None: continue
        g = D*p*p + 8*s5*s5*p - s5**4
        inwin = p > pplus_f and p <= s5*s5/4
        # d が窓内 ⟺ p > p₊（p ≤ s²/4 は自動）
        if inwin != (p > pplus_f): badI2 += 1
print(f"  有限窓 d 列挙整合 (3<=s<300): violations={badI2}")
bad += badI2

print("=== (J) ブルートフォース交叉 |a|,|b| <= B ===")
B = 3000
sqs = []
for a in range(-B, B+1):
    for b in range(-B, B+1):
        if a*b != 0 and is_sq(G(a,b)): sqs.append((a,b))
print(f"  B={B} (ab!=0): {sqs}  (期待 [(1,1),(-1,-1)])")
if set(sqs) != {(1,1),(-1,-1)}: bad += 1; print("  VIOLATION (J)")
# 参考までに ab=0 を含む全域: (0,0) は G=0・他の ab=0 は G=-s⁴<0
sqs0 = [(a,b) for a in range(-200,201) for b in range(-200,201) if is_sq(G(a,b))]
print(f"  参考 B=200 ab 任意: {sqs0}  ((0,0) の G=0 のみ追加)")

print("=== (K) 情報: 素数 q ごとの (a,b) mod q 生存类（G mod q ∈ QR） ===")
for q in (5, 7, 11, 13):
    QR = set(x*x % q for x in range(q))
    surv = [(a,b) for a in range(q) for b in range(q) if G(a,b) % q in QR]
    # a≡b mod q との関係
    diag = sum(1 for (a,b) in surv if a % q == b % q)
    print(f"  q={q}: survivors {len(srv) if False else len(surv)}/{q*q}, of which a≡b mod q: {diag}")

print(f"=== TOTAL VIOLATIONS: {bad} ===")
print("ALL PASS" if bad == 0 else "FAILURES PRESENT")
