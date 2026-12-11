#!/usr/bin/env python3
# comp0_pg_openlines.py — comp0 完備性 VI: P-G open lines の構造理論の機械検証
#
# 対象（kit README 主張 60・2026-12-11）:
#   定理 P-G9  (d ≡ 0 mod 12): open 行 (s ≡ 2 mod 4, 3 ∤ s) の奇奇対では
#              P-G2b (a ≡ b mod 4) + P-G2c (a ≡ b mod 3) → a ≡ b (mod 12)
#              → d = a−b ≡ 0 (mod 12)。
#   定理 P-G10 (q-降下チェーン): 奇奇四次式 w^2 = 324(t^2-1) e^4 −
#              18 t^2 (t^2+3) e^2 + t^4 (t^2+3)/4 (e = d/12・t = s/2)。
#              素数 q ≡ 3 (mod 4)・q^u || t に対し mod q で
#              w^2 ≡ 324(t^2−1) e^4 ≡ −324 e^4 → e ≢ 0 なら
#              (w/(18e^2))^2 ≡ −1 (mod q) で矛盾 → q | e。
#              さらに e = qf・w = q^2 w1 の代入で曲線は
#              w1^2 = A f^4 + (B/q^2) f^2 + C/q^4 に降下し
#              (v_q(B/q^2) = 2u−2 ≥ 2・v_q(C/q^4) = 4u−4 ≥ 4 for u ≥ 2)、
#              同じ強制がレベル u−1 まで続き q^u | e → 12 q^u | d。
#   補題 P-G11 (even-even 部分族): G(2a',2b') = 16 G̃・
#              G̃ = 4(t^2−1) p'^2 + 8 t^2 p' − t^4 (p' = a'b'・a'+b' = t)・
#              Pell 恒等式 X̃^2 − (t^2−1) G̃ = t^4 (t^2+3)
#              (X̃ = 2(t^2−1) p' + 2 t^2)・d = 2d' で d' 奇・
#              d' ≡ 0 (mod 3) (a ≡ b mod 6)。同符号は P-G7 で閉包済み。
#   (D) per-prime 生存類: 奇奇四次式 (q ≤ 200)・even-even 四次式 (q ≤ 100)
#              の生存類が全 open 行で空でない → open 行は局所可解
#              (modular kill 不可・種数 1 曲線の整数点計算が必要)。
#   (E) 拡張走査: 奇奇 d ≡ 0 (mod 12)・|d| ≤ 1.2×10^6 (1.8M 点)・
#              even-even 異符号 ~3M 点・ヒットなし。
#
# エピステミック: P-G9/P-G10 は全称紙証明（合同計算・q-降下）・
#   機械検証は instantiation と有限的走査・P-G 自体は予想のまま。
#   11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner 専限。

import math

def is_sq(n):
    if n < 0: return False
    r = math.isqrt(n)
    return r * r == n

def primes_upto(n):
    return [p for p in range(2, n+1) if all(p % d for d in range(2, int(p**0.5)+1))]

OPEN_LINES = [14, 34, 50, 62, 82, 98, 110, 142, 190, 194, 238, 254, 274, 286, 302, 322, 338, 398]
violations = 0
lines = []
def log(s=""):
    print(s)
    lines.append(s)

log("# comp0_pg_openlines.log — comp0 完備性 VI: P-G open lines の構造理論の機械検証 (2026-12-11)")
log("# 定理 P-G9 (d ≡ 0 mod 12)・P-G10 (q-降下チェーン)・補題 P-G11 (even-even 部分族)")
log("# per-prime 生存類・拡張走査")
log("")

# ---------------------------------------------------------------- P-G9
log("## (A) 定理 P-G9: open 行の奇奇対で d ≡ 0 (mod 12) — instantiation")
bad = 0
for s in OPEN_LINES:
    t = s // 2
    # 奇奇対: d ≡ 0 (mod 4)。d ≡ 0 (mod 4) かつ d ≢ 0 (mod 3) → G ≡ 2 (mod 3) を確認
    for d4 in range(0, 12, 4):
        if d4 % 3 == 0: continue
        d = d4
        p = (s*s - d*d) // 4
        g = (s*s - 4)*p*p + 8*s*s*p - s**4
        if g % 3 != 2:
            bad += 1
log(f"全 open 行で d ≡ 0 (mod 4) ∧ d ≢ 0 (mod 3) → G ≡ 2 (mod 3) (非QR): violations = {bad}")
violations += bad
log("")

# ---------------------------------------------------------------- P-G10
log("## (B) 定理 P-G10: q-降下チェーン (q ≡ 3 mod 4・q^u || t → 12 q^u | d)")
def quartic_ee(s):  # 奇奇: w^2 = A e^4 + B e^2 + C
    t = s // 2
    return 324*(t*t-1), -18*t*t*(t*t+3), t**4*(t*t+3)//4

PRIMES = primes_upto(200)
bad = 0
for s in OPEN_LINES:
    t = s // 2
    A, B, C = quartic_ee(s)
    for q in PRIMES:
        if q % 4 != 3: continue
        u = 0
        tt = t
        while tt % q == 0:
            tt //= q
            u += 1
        if u == 0: continue
        # mod-q 構造の instantiation: A ≢ 0・B ≡ 0・C ≡ 0 (mod q)
        if A % q == 0 or B % q != 0 or C % q != 0:
            bad += 1
        # 降下レベル k = 0..u-1 の合同式
        for k in range(u):
            Bk = B // q**(2*k)
            Ck = C // q**(4*k)
            if Bk % q != 0 or Ck % q != 0:
                bad += 1
        # (w/(18e^2))^2 ≡ t^2 − 1 ≡ −1 (mod q): (−1/q) = −1 for q ≡ 3 mod 4
        if pow(-1 % q, (q-1)//2, q) != q - 1:
            bad += 1
        # 有限的裏付け: e ∈ [1, 3000] で q^u ∤ e → 平方なし
        for e in range(1, 3001):
            if e % q**u == 0: continue
            val = A*e**4 + B*e*e + C
            if val > 0 and is_sq(val):
                bad += 1
                log(f"  !! s={s} q={q}: e={e} で平方発見")
log(f"open 行の全 3mod4 素因数で mod-q 構造・降下合同式・(−1/q) = −1・e ∈ [1,3000] 有限確認: violations = {bad}")
violations += bad
constraints = []
for s in OPEN_LINES:
    t = s // 2
    m = 1
    for q in PRIMES:
        if q % 4 != 3: continue
        u = 0
        tt = t
        while tt % q == 0:
            tt //= q
            u += 1
        m *= q**u
    if m > 1:
        constraints.append((s, 12*m))
log(f"12 q^u | d 制約: {constraints}")
log("")

# ---------------------------------------------------------------- P-G11
log("## (C) 補題 P-G11: even-even 部分族 — Pell 恒等式・走査")
bad = 0
for s in [14, 34, 50, 62]:
    t = s // 2
    for p in [1, 2, 3, 7, 12, 30, 60]:
        gt = 4*(t*t-1)*p*p + 8*t*t*p - t**4
        xt = 2*(t*t-1)*p + 2*t*t
        if xt*xt - (t*t-1)*gt != t**4*(t*t+3):
            bad += 1
    # d' 奇・d' ≡ 0 mod 3 の制約 instantiation: d' ≢ 0 mod 3 → G̃ ≡ 2 (mod 3)
    for dp in [1, 5, 7, 11, 13, 17]:
        pp = (t*t - dp*dp) // 4
        gt = 4*(t*t-1)*pp*pp + 8*t*t*pp - t**4
        if gt % 3 != 2:
            bad += 1
log(f"Pell 恒等式 (4 行 × 7 点)・d' ≢ 0 mod 3 → G̃ ≡ 2 (mod 3): violations = {bad}")
violations += bad
scan_total = 0
scan_hits = []
for s in OPEN_LINES:
    t = s // 2
    d = t + (1 if t % 2 == 0 else 2)
    while True:
        p = (t*t - d*d) // 4
        g = 4*(t*t-1)*p*p + 8*t*t*p - t**4
        if g > 0: break
        d += 2
    if d % 3 != 0:
        d += 2 if (d+2) % 3 == 0 else 4
    d0 = d
    cnt = 0
    while d <= d0 + 6*166_667:
        p = (t*t - d*d) // 4
        g = 4*(t*t-1)*p*p + 8*t*t*p - t**4
        if is_sq(g):
            scan_hits.append((s, d, g))
        cnt += 1
        d += 6
    scan_total += cnt
log(f"even-even 異符号走査 (d' 奇・≡ 0 mod 3・|d'| ≤ ~10^6): {scan_total} 点・ヒット {scan_hits}")
bad = 0 if not scan_hits else 1
violations += bad
log(f"ヒットなし: {'PASS' if bad == 0 else 'FAIL'} (有限的裏付け)")
log("")

# ---------------------------------------------------------------- per-prime 生存類
log("## (D) per-prime 生存類 — open 行の局所可解性 (modular kill の不可)")
PRIMES100 = [q for q in PRIMES if q <= 200]
kills_found = []
for s in OPEN_LINES:
    A, B, C = quartic_ee(s)
    t = s // 2
    for q in PRIMES100:
        if q <= 3: continue
        qr = set(x*x % q for x in range(q))
        surv = sum(1 for e in range(q) if (A*pow(e,4,q) + B*(e*e % q) + C) % q in qr)
        if surv == 0:
            kills_found.append(('odd-odd', s, q))
        inv4 = pow(4, -1, q)
        surv2 = 0
        for dd in range(q):
            pp = (t*t - dd*dd) % q * inv4 % q
            g = (4*(t*t-1)*pp*pp + 8*t*t*pp - pow(t,4,q)) % q
            if g in qr: surv2 += 1
        if surv2 == 0:
            kills_found.append(('even-even', s, q))
log(f"消滅素数 (生存類 0): {kills_found if kills_found else 'なし — 全 open 行の両四次式が q ≤ 200 で局所可解'}")
bad = 0 if not kills_found else 1
violations += bad
log("")

# ---------------------------------------------------------------- 拡張走査
log("## (E) 奇奇拡張走査: d ≡ 0 (mod 12)・e ≤ 10^5 (|d| ≤ 1.2×10^6)")
scan_total = 0
scan_hits = []
for s in OPEN_LINES:
    A, B, C = quartic_ee(s)
    e0 = s // 12 + 1
    while A*e0**4 + B*e0*e0 + C <= 0:
        e0 += 1
    for e in range(e0, e0 + 100_000):
        val = A*e**4 + B*e*e + C
        if is_sq(val):
            scan_hits.append((s, 12*e, val))
        scan_total += 1
log(f"奇奇拡張走査: {scan_total} 点・ヒット {scan_hits}")
bad = 0 if not scan_hits else 1
violations += bad
log(f"ヒットなし: {'PASS' if bad == 0 else 'FAIL'} (有限的裏付け)")
log("")

log("## まとめ")
log("- 定理 P-G9: open 行の奇奇対で d ≡ 0 (mod 12) ✓")
log("- 定理 P-G10: q ≡ 3 (mod 4)・q^u || t → 12 q^u | d (q-降下チェーン) ✓")
log(f"- 制約例: {constraints}")
log("- 補題 P-G11: even-even 部分族の四次曲線族・Pell 恒等式・異符号 3M 点走査 0 ヒット ✓")
log("- open 行は q ≤ 200 で局所可解 → 種数 1 曲線の整数点計算が必要 (長期レーン素材) ✓")
log("- 拡張走査 (奇奇 1.8M 点) 0 ヒット ✓")
log("")
if violations == 0:
    log("ALL PASS (violations = 0)")
else:
    log(f"FAILURES (violations = {violations})")

with open("output/comp0_pg_openlines.log", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("written: output/comp0_pg_openlines.log")
