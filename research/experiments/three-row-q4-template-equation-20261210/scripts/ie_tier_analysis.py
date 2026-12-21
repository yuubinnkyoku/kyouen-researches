#!/usr/bin/env python3
# ie_tier_analysis.py
# 3xm q=4 row-full model (K1671 convention): exact per-profile decomposition of
# the third-order IE term delta3 and the corrected asymptotic tier booking.
#
# Input (embedded, machine-extracted 2026-12-10 from the published
# q4_delta3_fast_consolidated.json of the K2066 kit, independently re-run
# m=4..12 with exact match):
#   - CLASS_COUNTS[profile_class][m] = number of atom-triples whose union
#     profile is a permutation of profile_class (sum over the 1-6 perm keys),
#     for m = 4..26.
#   - D3[m] = the published exact delta3 fraction for m = 4..26.
#
# Checks (all exact, Fraction arithmetic):
#   C1. weight-assembly identity (K2066 "weight assembly"): for every m,
#       delta3 = sum_v T(v) * prod_r C(m-u_r, 3-u_r) / C(m,3)^3 over ALL
#       profile classes. This re-derives the published exact delta3 from the
#       per-class counts alone, digit for digit.
#   C2. (0,3,3) closed form (K2066 Theorem B): T(0,3,3) = 3*C(m,3) exact,
#       contribution = 3/C(m,3) exact.
#   C3. (2,2,2)|comp3 closed form (K2066 Theorem A): chord triples counted by
#       sum_k N(k)^3 with N(k) = #{0<=a<b<m: a+b=k}; the (2,2,2) class count
#       MINUS comp3 equals the class-hosted triples (comp0/1/2). We verify
#       comp3 <= T(2,2,2) and the comp3 contribution formula against the
#       closed form (comp3 values are re-computed, not embedded).
#
# Tier analysis (empirical, m<=26):
#   T1. per-class exact contribution series and the indicators
#       contrib*m^3 (m^-3 tier) and contrib*m^4 (m^-4 tier);
#   T2. sliding-window least-squares fits contrib*m^3 = b + a/m
#       (b = apparent m^-3 component, a = apparent m^-4 component);
#   T3. the corrected tier booking and the delta3*m^3 turnaround estimate
#       m* = sqrt(kappa4/13.5), compared with the published bookings
#       (K2070 sec.10, K2071, K2074, K2075).
#   T6. m=32 extension: exact C1x/C2x checks on the heavy-verifier perProfile
#       (verify_q4_delta3_fast.js, landed 2026-12-10), tier-indicator and fit
#       drift 26 -> 32, (1,2,3) span stall, tightened big-class m^-3 range.
#
# Usage: python3 ie_tier_analysis.py
from fractions import Fraction
from math import comb

CLASS_COUNTS = {
  '1,2,2': {4:120,5:240,6:360,7:480,8:600,9:780,10:1040,11:1300,12:1560,13:1820,14:2120,15:2420,16:2800,17:3180,18:3600,19:4060,20:4600,21:5140,22:5800,23:6460,24:7120,25:7860,26:8600},
  '0,3,3': {4:12,5:30,6:60,7:105,8:168,9:252,10:360,11:495,12:660,13:858,14:1092,15:1365,16:1680,17:2040,18:2448,19:2907,20:3420,21:3990,22:4620,23:5313,24:6072,25:6900,26:7800},
  '1,2,3': {7:8,8:20,9:32,10:48,11:64,12:80,13:96,14:112,15:128,16:148,17:168,18:192,19:228,20:264,21:300,22:340,23:380,24:420,25:460,26:500},
  '2,2,2': {4:808,5:1618,6:2447,7:3299,8:4190,9:5122,10:6907,11:8753,12:10690,13:12722,14:14885,15:17179,16:20430,17:23854,18:27499,19:31365,20:36290,21:41486,22:47805,23:54455,24:61506,25:69742,26:78451},
  '1,3,3': {4:882,5:2836,6:6134,7:10910,8:17418,9:27202,10:41248,11:58518,12:79430,13:103438,14:132660,15:166008,16:206252,17:251454,18:304030,19:364672,20:435226,21:512304,22:603900,23:703420,24:811334,25:931836,26:1061752},
  '2,2,3': {4:1878,5:5303,6:10932,7:18903,8:29230,9:45259,10:68432,11:95863,12:128674,13:165697,14:210384,15:260675,16:322142,17:390071,18:468788,19:559939,20:666170,21:781497,22:919320,23:1066075,24:1224222,25:1400667,26:1589524},
  '2,3,3': {4:6388,5:25638,6:63162,7:130742,8:238744,9:422638,10:723432,11:1134610,12:1694576,13:2410828,14:3366534,15:4569338,16:6120538,17:8019476,18:10387372,19:13307946,20:16873452,21:21062302,22:26205622,23:32147848,24:39047398,25:47084508,26:56305344},
  '3,3,3': {4:2070,5:14324,6:46456,7:118782,8:258824,9:544388,10:1069150,11:1875004,12:3093974,13:4801392,14:7292324,15:10694352,16:15343170,17:21439918,18:29555712,19:40193552,20:53813608,21:70635972,22:92237910,23:118425210,24:150234362,25:188683346,26:234647506},
}
D3 = {4:"8239/16",5:"212927/1000",6:"187691/2000",7:"286481/6125",8:"2239957/87808",9:"9336647/592704",10:"74843/6912",11:"33711739/4492125",12:"7091873/1331000",13:"6921487/1799512",14:"34592237/12057136",15:"204988491/94196375",16:"150334637/87808000",17:"427729363/314432000",18:"37343771/33958656",19:"30410111/33698267",20:"559505771/740772000",21:"1493772661/2352637000",22:"39781603/73045280",23:"236346021/504967001",24:"837117411/2072867456",25:"4284699043/12167000000",26:"541453381/1757600000"}

# Per-permutation triples of the (1,2,3) profile family, m=4..26
# (machine-extracted from the published consolidated perProfile; the 6 keys
#  sum to CLASS_COUNTS['1,2,3'] for every m, and the 3 mirror pairs
#  (1,2,3)=(3,2,1), (2,1,3)=(3,1,2), (1,3,2)=(2,3,1) are identical for every m).
PERM123 = {
  '1,2,3': {16:2,17:4,18:6,19:8,20:10,21:12,22:14,23:16,24:18,25:20,26:22},
  '3,2,1': {16:2,17:4,18:6,19:8,20:10,21:12,22:14,23:16,24:18,25:20,26:22},
  '2,1,3': {7:2,8:4,9:6,10:8,11:10,12:12,13:14,14:16,15:18,16:20,17:22,18:24,19:28,20:32,21:36,22:40,23:44,24:48,25:52,26:56},
  '3,1,2': {7:2,8:4,9:6,10:8,11:10,12:12,13:14,14:16,15:18,16:20,17:22,18:24,19:28,20:32,21:36,22:40,23:44,24:48,25:52,26:56},
  '1,3,2': {7:2,8:6,9:10,10:16,11:22,12:28,13:34,14:40,15:46,16:52,17:58,18:66,19:78,20:90,21:102,22:116,23:130,24:144,25:158,26:172},
  '2,3,1': {7:2,8:6,9:10,10:16,11:22,12:28,13:34,14:40,15:46,16:52,17:58,18:66,19:78,20:90,21:102,22:116,23:130,24:144,25:158,26:172},
}

# m=32 heavy-verifier perProfile (verify_q4_delta3_fast.js, landed 2026-12-10 16:36 UTC),
# consolidated over permutation keys (raw-key assembly reproduces the verifier's
# own d3 exactly - see T6/C1x). (3,2,3) != (2,3,3) at m=32: 47382606 vs 47545562.
CLASS_COUNTS_32 = {
  '1,2,2': 13160, '0,3,3': 14880, '1,2,3': 740, '2,2,2': 142354,
  '1,3,3': 2041256, '2,2,3': 2967702, '2,3,3': 142473730, '3,3,3': 729926484,
}
D3_32 = "2257425003/15252992000"
PERM123_32 = {'1,2,3': 34, '2,1,3': 80, '1,3,2': 256}  # each x2 mirror

MS = sorted(D3)

def parse_frac(s):
    if '/' in s:
        a, b = s.split('/')
        return Fraction(int(a), int(b))
    return Fraction(int(s))

def profile_key(s):
    return tuple(int(x) for x in s.split(','))

def weight(u, m):
    # exact P(u) numerator/denominator pieces: prod_r C(m-u_r, 3-u_r) / C(m,3)^3
    num = comb(m - u[0], 3 - u[0]) * comb(m - u[1], 3 - u[1]) * comb(m - u[2], 3 - u[2])
    return Fraction(num, comb(m, 3) ** 3)

def comp3_closed(m):
    # K2066 Theorem A: sum_k N(k)^3, N(k) = #{0<=a<b<m: a+b=k}
    if m % 2 == 0:
        return m * m * (m * m - 2 * m + 4) // 16
    return (m - 1) * (m - 1) * (m * m + 3) // 16

def fit2(pts):
    # least squares y = b + a*(1/m); returns (b, a, max_residual)
    n = len(pts)
    sx = sum(1 / m for m, _ in pts); sy = sum(y for _, y in pts)
    sxx = sum(1 / m / m for m, _ in pts); sxy = sum(y / m for m, y in pts)
    det = n * sxx - sx * sx
    a = (n * sxy - sx * sy) / det
    b = (sy * sxx - sx * sxy) / det
    res = max(abs(y - (b + a / m)) for m, y in pts)
    return b, a, res

def _fit2poly(pts, p1, p2):
    # least squares y = a*m^p1 + b*m^p2; returns ((a, b), max_residual)
    n = len(pts)
    A = [(m ** p1, m ** p2) for m, _ in pts]
    s11 = sum(a * a for a, _ in A); s12 = sum(a * b for a, b in A); s22 = sum(b * b for _, b in A)
    t1 = sum(a * y for (a, _), (_, y) in zip(A, pts)); t2 = sum(b * y for (_, b), (_, y) in zip(A, pts))
    det = s11 * s22 - s12 * s12
    aa = (t1 * s22 - t2 * s12) / det
    bb = (s11 * t2 - s12 * t1) / det
    res = max(abs(y - (aa * a + bb * b)) for (a, b), (_, y) in zip(A, pts))
    return (aa, bb), res

def fitpoly(pts, deg):
    # exact LSQ y = sum_i c_i m^i (Fraction arithmetic, no pivoting:
    # the Gram matrix of powers is positive definite)
    n = deg + 1
    S = [[Fraction(sum(m ** (i + j) for m, _ in pts)) for j in range(n)] for i in range(n)]
    t = [Fraction(sum(y * m ** i for m, y in pts)) for i in range(n)]
    A = [row[:] + [t[i]] for i, row in enumerate(S)]
    for c in range(n):
        for r in range(n):
            if r != c:
                f = A[r][c] / A[c][c]
                for k in range(c, n + 1):
                    A[r][k] -= f * A[c][k]
    return [A[i][n] / A[i][i] for i in range(n)]  # x[i] = coeff of m^i

def main():
    print("== ie_tier_analysis.py: 3xm q=4 delta3 per-profile tier analysis ==")
    print("model: 3xm q=4 row-full, D=C(m,3)^3, atoms = 220 chord-aligned + 211 det4=0")
    print("data: m=4..26 (published consolidated perProfile, independent re-run m=4..12 exact match)")
    print()
    # ---- C1: weight-assembly identity ----
    print("[C1] weight-assembly identity: delta3 = sum_v T(v)*prod_r C(m-u_r,3-u_r)/C(m,3)^3")
    ok = True
    for m in MS:
        tot = Fraction(0)
        for key, cnts in CLASS_COUNTS.items():
            u = profile_key(key)
            tot += cnts.get(m, 0) * weight(u, m)
        pub = parse_frac(D3[m])
        if tot != pub:
            ok = False
            print(f"  m={m}: FAIL recomputed={tot} published={pub}")
    print(f"  exact fraction match for all m=4..26: {'PASS' if ok else 'FAIL'}")
    print()
    # ---- C2: (0,3,3) closed form ----
    print("[C2] Theorem B recheck: T(0,3,3) = 3*C(m,3), contribution = 3/C(m,3)")
    ok2 = all(CLASS_COUNTS['0,3,3'][m] == 3 * comb(m, 3) for m in MS)
    print(f"  count identity all m: {'PASS' if ok2 else 'FAIL'}; contribution m=26: {Fraction(3, comb(26,3))} = {float(Fraction(3, comb(26,3))):.6e}")
    print()
    # ---- C3: comp3 closed form vs (2,2,2) class ----
    print("[C3] Theorem A recheck: comp3(m) = sum_k N(k)^3 (closed form), comp3 <= T(2,2,2)")
    ok3 = True
    for m in MS:
        c3 = comp3_closed(m)
        if c3 > CLASS_COUNTS['2,2,2'][m]:
            ok3 = False
            print(f"  m={m}: comp3={c3} > T(2,2,2)={CLASS_COUNTS['2,2,2'][m]} FAIL")
    print(f"  comp3 <= T(2,2,2) all m: {'PASS' if ok3 else 'FAIL'} (m=26: comp3={comp3_closed(26)}, T(2,2,2)={CLASS_COUNTS['2,2,2'][26]})")
    print()
    # ---- T1: per-class contributions ----
    print("[T1] per-class exact contribution to delta3 (sum over perms), m=13..26")
    hdr = "class    |u|" + "".join(f"   m={m:2d}" for m in range(13, 27))
    print(hdr)
    contrib = {}
    for key in sorted(CLASS_COUNTS, key=lambda k: (sum(profile_key(k)), profile_key(k))):
        u = profile_key(key)
        row = f"{key}  |{sum(u)}|"
        for m in range(13, 27):
            c = CLASS_COUNTS[key][m] * weight(u, m)
            contrib[(key, m)] = c
            row += f" {float(c):.5f}"
        print(row)
    print()
    print("[T1b] tier indicators: contribution*m^3 (m^-3 tier -> const) and *m^4 (m^-4 tier -> const), m=13..26")
    print("class    |  contrib*m^3 (m=13,17,21,26)          |  contrib*m^4 (m=13,17,21,26)")
    for key in sorted(CLASS_COUNTS, key=lambda k: (sum(profile_key(k)), profile_key(k))):
        u = profile_key(key)
        i3 = " ".join(f"{float(contrib[(key,m)])*m**3:8.1f}" for m in (13,17,21,26))
        i4 = " ".join(f"{float(contrib[(key,m)])*m**4:9.0f}" for m in (13,17,21,26))
        print(f"{key}  | {i3} | {i4}")
    print()
    # ---- T2: sliding-window fits ----
    print("[T2] sliding-window LSQ fits contrib*m^3 = b + a/m (b: apparent m^-3 comp, a: apparent m^-4 comp)")
    windows = [(13,19),(16,22),(19,26),(22,26)]
    for key in ['1,2,2','0,3,3','1,2,3','2,2,2','1,3,3','2,2,3','2,3,3','3,3,3']:
        u = profile_key(key)
        pts_all = sorted((m, float(contrib[(key,m)])*m**3) for m in MS if (key,m) in contrib)
        line = f"{key}: "
        for lo, hi in windows:
            pts = [(m,y) for m,y in pts_all if lo <= m <= hi]
            b, a, res = fit2(pts)
            line += f"[{lo}-{hi}] b={b:7.1f} a={a:8.0f} r={res:5.1f}  "
        print(line)
    print()
    # (2,2,2) split: comp3 part (exact, Theorem A) + class-triple part
    print("[T2b] (2,2,2) split: comp3 part (Theorem A closed form, m^-2 tier) + class-triple part (m^-4 tier)")
    print("  m : comp3part*m^3 (=13.5m*(1+..)) : classpart*m^3 : classpart*m^4")
    for m in (20, 22, 24, 26):
        c3p = Fraction(216 * comp3_closed(m), m**3 * (m-1)**3)
        cls = contrib[('2,2,2', m)] - c3p
        print(f"  {m:2d} : {float(c3p)*m**3:12.1f} : {float(cls)*m**3:12.1f} : {float(cls)*m**4:10.0f}")
    print()
    # ---- T3: corrected booking ----
    print("[T3] corrected asymptotic tier booking of delta3 (empirical, m<=26 data + published constants)")
    c = 0.2479734          # K2073 (conjecture): C(m) ~ c m^2
    beta = 1.0475359        # K2075 (conjecture): T(1,2,2) ~ 5 beta m^2
    fpc = 1.2410753         # K2074 (conjecture): f' ~ 45 ln2/(8 pi) m^2
    tblock = 108 * (10*beta + 20*c)   # m^-3 tier coefficient, t-blocks
    blk222 = 216 * (394*c + fpc)      # m^-4 tier coefficient, (2,2,2) class triples
    print(f"  m^-2 tier: chord triples (2,2,2)|220^3 = 27/2 = 13.5 (Theorem A, unchanged)")
    print(f"  m^-3 tier: t-blocks 108*(10*beta+20c) = {tblock:.1f} (conjecture-based)")
    print(f"             + (0,3,3) exactly 18 (Theorem B; exact form 3/C(m,3))")
    print(f"             + provisional big-class m^-3 components (T2 fits, uncertain):")
    print(f"               (2,3,3)~380, (2,2,3)~60, (3,3,3)~48, (1,3,3)~40  => ~530 total (provisional)")
    print(f"  m^-4 tier: (2,2,2) class triples 216*(394c+45ln2/(8pi)) = {blk222:.1f} (conjecture-based)")
    print(f"             + big-union classes (T2 late-window a values, still converging):")
    print(f"               (2,3,3)~25000, (2,2,3)~22000, (1,3,3)~7300, (3,3,3)~4900  => ~59200 (empirical)")
    kappa4 = blk222 + 59200
    print(f"  kappa4 total ~ {kappa4:.0f}  => delta3*m^3 turnaround m* = sqrt(kappa4/13.5) ~ {(kappa4/13.5)**0.5:.0f}")
    print(f"  (published estimate K2068: m* ~ 45-55, based on the incomplete m^-4 booking 21372)")
    print()
    print("[T3b] erratum targets (published bookings vs corrected):")
    print("  K2071: 't-block contribution = 216*16.5*m^2/m^6 = Theta(m^-4)'")
    print("    -> WRONG weight: (1,2,2)/(2,2,1)/(2,1,2) unions are 5-point, weight 108/(m^3(m-1)^2)")
    print("       contribution = 108*(10*beta+20c)/m^3 = Theta(m^-3) (K2070 sec.10 itself says Theta(m^-3))")
    print("  K2074/K2075 'IE 2nd tier constant -> 16.6759030 (t-blocks + f')'")
    print("    -> not a tier constant: t-blocks are m^-3 tier (weight 108/m^5), f' is m^-4 tier")
    print("       (2,2,2)-group (weight 216/m^6, with 394c); the m^-3 tier also contains the")
    print("       exact 18 (Theorem B) and provisional big-class components; the m^-4 tier is")
    print("       dominated by classes absent from the published booking (~59200 vs 21372).")
    print()
    print("[T4] count growth analysis (same-session amend): tier of class v is set by the")
    print("     count order: T(v)=Theta(m^(|u|-3)) -> m^-3 tier, Theta(m^(|u|-4)) -> m^-4 tier")
    print("     (weight ~ 216/(prod (3-u_r)!) * m^-|u|). Count-side 2-term fits")
    print("     T = a*m^(|u|-3) + b*m^(|u|-4) are stable across windows, unlike contrib-side")
    print("     extrapolations (exact weights carry O(1/m) corrections of ~30% at m=26).")
    print()
    print("[T4a] count-side 2-term fits (stability check across windows):")
    for cls in ['2,3,3','2,2,3','1,3,3','3,3,3','1,2,3']:
        u = profile_key(cls); k = sum(u)
        ms = sorted(CLASS_COUNTS[cls])
        line = f"  {cls} (|u|={k}):"
        for lo in (13, 19):
            sub = [m for m in ms if m >= lo]
            pts = [(m, float(CLASS_COUNTS[cls][m])) for m in sub]
            x, res = _fit2poly(pts, k - 3, k - 4)
            line += f"  [{lo}-26] {x[0]:+.3f}*m^{k-3} {x[1]:+.2f}*m^{k-4} (res {res:.3g})"
        print(line)
    print()
    print("[T4b] tier indicators with the CORRECT exponents (all m=13..26):")
    print("class  |u|  T/m^(|u|-3)                    T/m^(|u|-4)                    contrib*m^4")
    for cls in ['1,2,2','0,3,3','1,2,3','2,2,2','1,3,3','2,2,3','2,3,3','3,3,3']:
        u = profile_key(cls); k = sum(u)
        ms = sorted(CLASS_COUNTS[cls])
        sub = [m for m in ms if m >= 13]
        r3 = [CLASS_COUNTS[cls][m] / m ** (k - 3) for m in sub]
        r4 = [CLASS_COUNTS[cls][m] / m ** (k - 4) for m in sub]
        cm4 = [float(CLASS_COUNTS[cls][m] * weight(u, m) * m ** 4) for m in sub]
        f = lambda xs, d: " ".join(f"{x:{d}.{d-6}f}" for x in xs)
        print(f"{cls:6s} {k}  {f(r3,10)}  {f(r4,10)}  {f(cm4,9)}")
    print()
    print("  (1,2,3) increments dT(m) = T(m)-T(m-1) (span-family entry steps):")
    ms = sorted(CLASS_COUNTS['1,2,3'])
    incs = " ".join(f"m{ms[i]}:{CLASS_COUNTS['1,2,3'][ms[i]] - CLASS_COUNTS['1,2,3'][ms[i - 1]]}" for i in range(1, len(ms)))
    print(f"    {incs}")
    print()
    print("[T4c] conclusions (amend of the first K2076 booking):")
    print("  1. (1,2,3) CORRECTION: the first booking said 'count linear -> m^-5, negligible'.")
    print("     WRONG: increments rise in steps (16 -> 20 -> 24 -> 36 -> 40) as span families")
    print("     enter, count is consistent with Theta(m^2), and contrib*m^4 = 85,80,90,94 is")
    print("     flat-rising => (1,2,3) is m^-4 tier, ~90/m^4 (not m^-5). kappa_4 += ~90.")
    print("  2. Big-4 m^-3 components UNRESOLVED at m<=26: count-side fits are stable and")
    print("     suggest genuine Theta(m^(|u|-3)) components (a: (2,3,3) 2.95, (2,2,3) 1.20,")
    print("     (1,3,3) 1.01, (3,3,3) 0.48 => m^-3 coeffs ~216a/prod!: 637/260/109/104, total")
    print("     ~1110), while contrib-side extrapolations give ~100-500; the exact-weight O(1/m)")
    print("     corrections (~30% at m=26) make contrib-side fits unreliable. The published")
    print("     provisional ~530 stays as a rough midpoint with range [~100, ~1100].")
    print("  3. The m^-4 tier total is robust (contrib*m^4 flat for (2,2,3)/(1,3,3), rising")
    print("     +8.5%/+4% for (2,3,3)/(3,3,3) over 13->26): kappa_4 >= ~80000, so the")
    print("     turnaround m* = sqrt(kappa_4/13.5) >= 77 stands; with (1,2,3) and the")
    print("     count-side m^-3 candidates, kappa_4 ~ 80660-81200, m* ~ 77.3.")
    print()
    print("[T5] (1,2,3) family per-permutation decomposition (mirror pairs + slope steps):")
    ok_mirror = all(PERM123['1,2,3'].get(m, 0) == PERM123['3,2,1'].get(m, 0)
                    and PERM123['2,1,3'].get(m, 0) == PERM123['3,1,2'].get(m, 0)
                    and PERM123['1,3,2'].get(m, 0) == PERM123['2,3,1'].get(m, 0)
                    for m in range(4, 27))
    ok_sum = all(sum(PERM123[k].get(m, 0) for k in PERM123) == CLASS_COUNTS['1,2,3'].get(m, 0)
                 for m in range(4, 27))
    print(f"  mirror-pair identity (all m): {'PASS' if ok_mirror else 'FAIL'}")
    print(f"  6-key sum == consolidated count (all m=4..26): {'PASS' if ok_sum else 'FAIL'}")
    for k in ['1,2,3', '2,1,3', '1,3,2']:
        ms = sorted(PERM123[k])
        incs = " ".join(f"m{ms[i]}:{PERM123[k][ms[i]] - PERM123[k][ms[i - 1]]}"
                        for i in range(1, len(ms)))
        print(f"  {k} (x2 mirror): T = {PERM123[k][ms[0]]}..{PERM123[k][ms[-1]]}, increments: {incs}")
    print("  -> each sub-profile is PIECEWISE LINEAR in m; the slope jumps at span entries")
    print("     ((1,2,3): slope 2 from m=17; (2,1,3): 2 -> 4 at m=19; (1,3,2):")
    print("     4 (m=8,9) -> 6 (m=10..17) -> 8 (m=18) -> 12 (m=19..21) -> 14 (m=22..)).")
    print("     The consolidated slope ladder 16 -> 20 -> 24 -> 36 -> 40 decomposes")
    print("     EXACTLY as 2*(s122 + s213 + s132) over the mirror pairs. Asymptotic")
    print("     order depends on whether span entry continues (as in the (1,2,2)")
    print("     family's 41 spans <= 99); the flat contrib*m^4 (85 -> 94) supports")
    print("     Theta(m^2) count => m^-4 tier ~90/m^4.")
    print()
    # ---- T6: m=32 extension (heavy verifier verify_q4_delta3_fast.js,
    #      MMIN=32 MMAX=35; m=32 landed 2026-12-10 16:36 UTC) ----
    print("[T6] m=32 extension (exact perProfile from the heavy verifier):")
    asm32 = sum(Fraction(CLASS_COUNTS_32[k]) * weight(profile_key(k), 32)
                for k in CLASS_COUNTS_32)
    ok_c1x = (asm32 == parse_frac(D3_32))
    print(f"  C1x weight-assembly == verifier d3 at m=32: {'PASS' if ok_c1x else 'FAIL'}")
    print(f"      d3(32) = {D3_32} = {float(parse_frac(D3_32)):.9f}"
          f"  (d3*m^3 = {float(parse_frac(D3_32)) * 32**3:.1f})")
    ok_c2x = (CLASS_COUNTS_32['0,3,3'] == 3 * comb(32, 3))
    print(f"  C2x Theorem B at m=32: T(0,3,3) = {CLASS_COUNTS_32['0,3,3']}"
          f" == 3*C(32,3) = {3 * comb(32, 3)}: {'PASS' if ok_c2x else 'FAIL'}")
    ok_span = all(PERM123_32[k] == PERM123[k][26] + s * 6
                  for k, s in (('1,2,3', 2), ('2,1,3', 4), ('1,3,2', 14)))
    print(f"  (1,2,3) sub-profiles keep slopes 2/4/14 through m=32 (no new span in (26,32]):"
          f" {'PASS' if ok_span else 'FAIL'}")
    print(f"      family count 500 (m=26) -> {2 * sum(PERM123_32.values())} (m=32); slope still 40")
    print()
    print("[T6a] tier indicators m=26 -> m=32 (exact contributions):")
    print("  class    contrib*m^3 (26 -> 32)          contrib*m^4 (26 -> 32)")
    c32s = {}
    for k in ['1,2,2', '0,3,3', '1,2,3', '2,2,2', '1,3,3', '2,2,3', '2,3,3', '3,3,3']:
        u = profile_key(k)
        c26 = float(Fraction(CLASS_COUNTS[k][26]) * weight(u, 26))
        c32 = float(Fraction(CLASS_COUNTS_32[k]) * weight(u, 32))
        c32s[k] = c32
        print(f"  {k:6s}  {c26 * 26**3:9.1f} -> {c32 * 32**3:9.1f}     {c26 * 26**4:10.1f} -> {c32 * 32**4:10.1f}")
    print()
    print("[T6b] contrib-side fits contrib*m^3 = b + a/m, [22-26] vs [22-32] and [26-32]:")
    fits32 = {}
    for k in ['1,2,2', '1,3,3', '2,2,3', '2,3,3', '3,3,3']:
        u = profile_key(k)
        base = [(m, float(Fraction(CLASS_COUNTS[k][m]) * weight(u, m)) * m**3) for m in range(22, 27)]
        b26, a26, _ = fit2(base)
        w32 = (32, c32s[k] * 32**3)
        b32, a32, _ = fit2(base + [w32])
        b2632, a2632, _ = fit2(base[-1:] + [w32])
        fits32[k] = (b32, a32, b2632, a2632)
        print(f"  {k}: b {b26:8.1f} -> {b32:8.1f} ({b2632:8.1f} on [26-32])"
              f"   a {a26:9.0f} -> {a32:9.0f} ({a2632:9.0f})")
    print()
    print("[T6c] count-side 2-term fits T = a*m^(|u|-3) + b*m^(|u|-4), windows to 26 vs to 32:")
    for cls in ['2,3,3', '2,2,3', '1,3,3', '3,3,3']:
        u = profile_key(cls); kk = sum(u)
        ms = sorted(CLASS_COUNTS[cls])
        line = f"  {cls}: a"
        for lo in (13, 19, 22):
            sub = [m for m in ms if m >= lo]
            pts = [(m, float(CLASS_COUNTS[cls][m])) for m in sub]
            x, _ = _fit2poly(pts, kk - 3, kk - 4)
            x2, _ = _fit2poly(pts + [(32, float(CLASS_COUNTS_32[cls]))], kk - 3, kk - 4)
            line += f"  [{lo}-26] {x[0]:+.3f} -> [{lo}-32] {x2[0]:+.3f}"
        print(line)
    print()
    a_sum = sum(fits32[k][1] for k in ['1,3,3', '2,2,3', '2,3,3', '3,3,3'])
    a_sum2 = sum(fits32[k][3] for k in ['1,3,3', '2,2,3', '2,3,3', '3,3,3'])
    kap = 216 * (394 * 0.2479734 + 1.2410753) + a_sum
    kap2 = 216 * (394 * 0.2479734 + 1.2410753) + a_sum2
    print("[T6d] conclusions (m=32 amend of the big-class m^-3 range and m*):")
    print("  1. t-block (1,2,2) contrib*m^3 STABILIZES: 1486 (26) -> 1479 (32) (+0.5%/6m")
    print("     vs +9%/13m over 13->26), consistent with 1667*(1-3.6/m): the density")
    print("     booking 108*(10*beta+20*c) = 1666.96/m^3 is CONFIRMED at the m^-3 scale.")
    print("  2. ALL big-class m^-3 estimates drift DOWN with the m=32 point (T6b/T6c):")
    print("     (2,2,3) and (1,3,3) are consistent with ZERO m^-3 component (pure m^-4);")
    print("     (2,3,3)/(3,3,3) stay positive but shrink. => big-class m^-3 range")
    print("     TIGHTENS from the m<=26 estimate ~100..1100 to ~0..350.")
    print("  3. (1,2,3): no new span in (26,32]; slope stalled at 40; contrib*m^4")
    print(f"     93.6 -> {c32s['1,2,3'] * 32**4:.1f} now FALLING. Ultimate tier is span-entry-")
    print("     dependent (Theta(m^2) count => m^-4, finite span set => m^-5); at m<=32")
    print("     scales it contributes ~90/m^4, negligible for kappa_4 within precision.")
    print(f"  4. kappa_4: contrib-side a-fit [22-32] big-4 sum = {a_sum:.0f}, + 21371.6 + ~90")
    print(f"     => kappa_4 ~ {kap:.0f}, m* = sqrt(kappa_4/13.5) ~ {(kap / 13.5) ** 0.5:.1f};")
    print(f"     [26-32] fits give kappa_4 ~ {kap2:.0f}, m* ~ {(kap2 / 13.5) ** 0.5:.1f}.")
    print("     Honest current range: m* ~ 77-82 (K2068 published 45-55; m<=26 fits ~77).")
    print("     m=33..35 are still running in the heavy verifier; next data point expected.")
    print()
    # ---- T6e: robustness corrigendum (same session) ----
    print("[T6e] corrigendum to T6d.1 + identifiability limits (span-stepped counts):")
    print("  a. t-block TIER vs CONSTANT: T(1,2,2)/(m-1)^2 = ", end="")
    for m in (13, 16, 19, 22, 26, 32):
        t = CLASS_COUNTS['1,2,2'][m] if m != 32 else CLASS_COUNTS_32['1,2,2']
        print(f"{t/(m-1)**2:.2f}({m})", end=" ")
    print()
    print("     rising 12.4 -> 13.8 with plateaus at span-entry gaps; contrib*m^3 = 108*that.")
    print("     The FLATNESS over 26->32 (1486 -> 1479) confirms the m^-3 TIER (an m^-4-tier")
    print("     class falls ~19% over the same range, cf. (1,2,3) 93.6 -> 88.7), but the")
    print("     CONSTANT is 1480-scale at m<=32, still 11% below the density-conjecture")
    print("     1667 (=108*15.4348). Current count slope 760/m (27..32 plateau, no span")
    print("     entry) vs asymptotic-trend slope ~2*15.43*31 ~ 957/m at m=32: convergence")
    print("     to 1667 requires future span-entry acceleration. OPEN, not confirmed.")
    print("  b. polynomial fits of span-stepped counts are WINDOW-UNSTABLE:")
    print("     deg-2 fits of T(1,2,2) give A = ", end="")
    for lo in (13, 16, 19, 22, 24):
        sub = [m for m in sorted(CLASS_COUNTS['1,2,2']) if m >= lo]
        pts = [(m, CLASS_COUNTS['1,2,2'][m]) for m in sub]
        if 32 not in sub:
            pts.append((32, CLASS_COUNTS_32['1,2,2']))
        x = fitpoly(pts, 2)
        print(f"{float(x[2]):.2f}[{lo}]", end=" ")
    print()
    print("     (2,2,2) class part: a2 = ", end="")
    for lo in (13, 16, 19, 22, 24):
        sub = [m for m in sorted(CLASS_COUNTS['2,2,2']) if m >= lo]
        pts = [(m, CLASS_COUNTS['2,2,2'][m] - comp3_closed(m)) for m in sub]
        if 32 not in sub:
            pts.append((32, CLASS_COUNTS_32['2,2,2'] - comp3_closed(32)))
        x = fitpoly(pts, 2)
        print(f"{float(x[2]):.1f}[{lo}]", end=" ")
    print()
    print("     -> the widest-window agreement (15.40 vs 15.4348 / 106.8 vs 98.94) is NOT")
    print("     robust evidence: coefficients drift wildly as the window shrinks. Only")
    print("     tier-indicator scaling ratios are robust for span-stepped counts.")
    print("  c. big-class m^-3 components are NOT IDENTIFIABLE from m<=32 data:")
    pts233 = [(m, CLASS_COUNTS['2,3,3'][m]) for m in sorted(CLASS_COUNTS['2,3,3'])]
    pts233.append((32, CLASS_COUNTS_32['2,3,3']))
    for deg in (4, 5):
        x = fitpoly(pts233, deg)
        res = max(abs(y - sum(x[i] * m ** i for i in range(deg + 1))) for m, y in pts233)
        print(f"     (2,3,3) [4-32] deg-{deg}: lead={float(x[deg]):+.3f}"
              f" max_res={float(res):.4g} ({float(res) / 1.42e8:.4%})")
    print("     -> allowing an m^5 term drives its lead to ~0 (-3.1) and halves the")
    print("     residual vs the deg-4 fit (+215): WEAK evidence for a pure m^-4-tier")
    print("     count for (2,3,3); but window instability ([19-32] windows swing the")
    print("     lead to -45..+671) means m<=32 cannot settle it. The ~0..350 m^-3")
    print("     range stands as a BOUND from the fit drift, not a point estimate;")
    print("     m=33..35 + span tables are the way forward.")
    print()
    print("epistemic: C1/C2/C3 exact machine checks (m=4..26); C1x/C2x exact at m=32;")
    print("tier classification and fits are empirical (m<=26, big classes extended to 32);")
    print("T6e: for span-stepped counts only tier-indicator scaling ratios are robust -")
    print("polynomial coefficients are window-unstable, the t-block m^-3 CONSTANT is")
    print("1480-scale at m<=32 (1667 is the density conjecture, convergence OPEN), and")
    print("big-class m^-3 components are at best weakly identified (range ~0..350 = bound);")
    print("density constants c/beta/45ln2(8pi) are published conjectures; no universal claim.")

if __name__ == '__main__':
    main()
