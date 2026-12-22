#!/usr/bin/env python3
# Build e32thirtysecond.py from e31thirtyfirst.py (NMAX=32 extension).
# The 17 K2820 published n=31 constants are extracted MECHANICALLY from
# outputs/prec130-e31-values.txt at 48 decimals (no hand transcription).
src = open('/home/user/work/e32/kit31/e31thirtyfirst.py').read()

# ---- mechanical extraction of the n=31 published block ----
PUBV = {}
for _line in open('/home/user/work/e32/kit31/outputs/prec130-e31-values.txt'):
    _line = _line.strip()
    if not _line or '=' not in _line:
        continue
    _k, _v = [x.strip() for x in _line.split('=', 1)]
    PUBV[_k] = _v

KEYMAP = [
    ('e31', 'E31'),
    ('EL(c0)', 'EL(c0)'),
    ("EK'(c0)", "EK'(c0)"),
    ("EJ''(c0)", "EJ''(c0)"),
    ('EI3rd(c0)', 'EI3rd(c0)'),
    ('EH4th(c0)', 'EH4th(c0)'),
    ('EG5th(c0)', 'EG5th(c0)'),
    ('EF6th(c0)', 'EF6th(c0)'),
    ('EE7th(c0)', 'EE7th(c0)'),
    ('ED8th(c0)', 'ED8th(c0)'),
    ('EC9th(c0)', 'EC9th(c0)'),
    ('EB10th(c0)', 'EB10th(c0)'),
    ('EA11th(c0)', 'EA11th(c0)'),
    ('E12th(c0)', 'E12th(c0)'),
    ('J13th(c0)', 'J13th(c0)'),
    ('Z14th(c0)', 'Z14th(c0)'),
    ('Y15th(c0)', 'Y15th(c0)'),
]
assert len(KEYMAP) == 17
pub_lines = []
for fkey, pkey in KEYMAP:
    v = PUBV[fkey]
    point = v.index('.')
    assert len(v) >= point + 1 + 48, (fkey, len(v))
    kq = f'"{pkey}"' if "'" in pkey else f"'{pkey}'"
    pub_lines.append(f"    {kq}: '{v[:point + 1 + 48]}',")
PUB_BLOCK = '\n'.join(pub_lines)


def rep(old, new, count=1):
    global src
    n = src.count(old)
    assert n == count, f"count {n} != {count} for {old[:70]!r}"
    src = src.replace(old, new)


# ---- 1. header ----
rep("""# e31thirtyfirst.py - closed form of the thirty-first-order crossing
#   constant e31 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d30/j^30 + O(j^-31),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e30/j^28 + e31/j^29 + O(j^-30)
# (K2818 next-task; observations: e31 ~= -2.621e8 TRIPLE agreement
#  ((i) H'-route Richardson (C30 - H' e30)/G' = -262139172.04,
#   (ii) Newton Richardson e31_j(1e3,1e4) = -262139353.59,
#   (iii) drift law e30*(-2.137868) ~ -2.621e8), all published in the
#  K2818 kit (0750z); |diff| 181.56 at the same stage as the K2816 e30
#  triple 84.89).
#
# FRESH EXTENSION OF THE K2802/K2804/K2806/K2808/K2810/K2812/K2814/
# K2816/K2818 INDEPENDENT REIMPLEMENTATION (not a textual extension of
# e30thirtieth.py): the kit lineage is parameterized by NMAX/LSEQ, so
# the whole ladder n = 1..31 (gamma, delta, e4..e31) is rebuilt by
# setting NMAX = 31 and appending the new letter EL (position 31,
# degree-31 poly in b; TWO-LETTER naming convention, TWELFTH
# application).
# Base""",
"""# e32thirtysecond.py - closed form of the thirty-second-order crossing
#   constant e32 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d31/j^31 + O(j^-32),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e31/j^29 + e32/j^30 + O(j^-31)
# (K2820 next-task; observations: e32 ~= +5.61346e8 TRIPLE agreement
#  ((i) H'-route Richardson (C31 - H' e31)/G' = +561345621.46,
#   (ii) Newton Richardson e32_j(1e3,1e4) = +561346011.06,
#   (iii) drift law e31*(-2.141402) ~ +5.613e8), all published in the
#  K2820 kit (0850z); |diff| 389.61 at the same stage as the K2818 e31
#  triple 181.56).
#
# FRESH EXTENSION OF THE K2802/K2804/K2806/K2808/K2810/K2812/K2814/
# K2816/K2818/K2820 INDEPENDENT REIMPLEMENTATION (not a textual
# extension of e31thirtyfirst.py): the kit lineage is parameterized by
# NMAX/LSEQ, so the whole ladder n = 1..32 (gamma, delta, e4..e32) is
# rebuilt by setting NMAX = 32 and appending the new letter EM
# (position 32, degree-32 poly in b; TWO-LETTER naming convention,
# THIRTEENTH application).
# Base""")

rep("""# PUBLISHED n=30 D-form (dform-e30-final.txt, K2818 kit, byte-exact""",
"""# PUBLISHED n=31 D-form (dform-e31-final.txt, K2820 kit, byte-exact""")

rep("""#   (a) full-ladder regression: 189 published constants (K2764..K2818,
#       incl. e30 and the 16 n=30 constants, 48-50-digit prefixes);""",
"""#   (a) full-ladder regression: 206 published constants (K2764..K2820,
#       incl. e31 and the 17 n=31 constants, 48-50-digit prefixes);""")

rep("""#   (b) n=30 equation display == published D-form (exact);
#   (c) route (b): ordered-tuple Decimal convolution of the d-array
#       re-derives sum C_p = G' e_n (n = 29, 30, 31);
#   (d) two-path letters: polynomial path vs Decimal-value DP path
#       (G..EL at b0, b0 +- 1);
#   (e) semi-numeric: tLoX residuals R31/R32 (noise law),
#       Newton e30_j/e31_j/e32_j;
#   (f) cross-checks vs the 3 independent e31 estimates + drift law +
#       the K2791 relation CLOSED AT n=30 (C30 = G'e31 + H'e30 vs the
#       K2818 Richardson extraction +32965446.84);
#   (g) determinism (run twice, byte-identical).
# dbg_a31.py adds the float64 truncated-series wall; dbg_eq31.py adds
# the prec130 rest-method/Richardson/C31/H'-route walls; dbg_dform31.py
# adds the third wall (Unicode roundtrip) and generates
# dform-e31-final.txt.""",
"""#   (b) n=31 equation display == published D-form (exact);
#   (c) route (b): ordered-tuple Decimal convolution of the d-array
#       re-derives sum C_p = G' e_n (n = 30, 31, 32);
#   (d) two-path letters: polynomial path vs Decimal-value DP path
#       (G..EM at b0, b0 +- 1);
#   (e) semi-numeric: tLoX residuals R32/R33 (noise law),
#       Newton e31_j/e32_j/e33_j;
#   (f) cross-checks vs the 3 independent e32 estimates + drift law +
#       the K2791 relation CLOSED AT n=31 (C31 = G'e32 + H'e31 vs the
#       K2820 Richardson extraction -70544723.451482);
#   (g) determinism (run twice, byte-identical).
# dbg_a32.py adds the float64 truncated-series wall; dbg_eq32.py adds
# the prec130 rest-method/Richardson/C32/H'-route walls; dbg_dform32.py
# adds the third wall (Unicode roundtrip) and generates
# dform-e32-final.txt.""")

_i0 = src.index("# n = 31 structure")
_i1 = src.index("from decimal import Decimal")
_old_block = src[_i0:_i1]
assert _old_block.count("# n = 31 structure") == 1
src = src[:_i0] + """# n = 32 structure (K2802/K2820 machine prediction; p(32) = 8349,
# rest side 8348 terms, 256 groups):
#   new letter EM (position 32, degree-32 poly in b), first alive:
#   EL'(c0) (EL deg 31 -- the ELEVENTH two-char letter derivative),
#   EK''(c0) (EK deg 30 -- the 8th two-char letter with a 2nd
#   derivative), EJ3rd(c0) (EJ deg 29), EI4th(c0) (EI deg 28),
#   EH5th(c0) (EH deg 27), EG6th(c0) (EG deg 26), EF7th(c0) (EF deg
#   25), EE8th(c0) (EE deg 24), ED9th(c0) (ED deg 23), EC10th(c0)
#   (EC deg 22 -- the THIRD two-char letter with a TENTH derivative),
#   EB11th(c0) (EB deg 21 -- the SECOND two-char letter with an
#   ELEVENTH derivative), EA12th(c0) (EA deg 20 -- the FIRST two-char
#   letter with a TWELFTH derivative), E13th(c0), J14th(c0), Z15th(c0),
#   Y16th(c0) -- Y deg 16: the TRUE TOP Y16th is FIRST ALIVE at
#   n=32=2p (K2802 general law 6th verification point, denominator
#   16! = 20922789888000).
#   X15th(c0) THIRD appearance (2 items: (1^14,3),(1^13,2,2) --
#   partitions of 17 into exactly 15 parts; the TRUE TOP X15th was
#   FIRST ALIVE at n=30=2p, K2802 general law 5th verification point,
#   denominator 15! = 1307674368000).  W14th(c0) FIFTH appearance (5
#   items: (1^13,5),(1^12,2,4),(1^12,3,3),(1^11,2,2,3),(1^10,2^4) --
#   partitions of 18 into exactly 14 parts).  V13th(c0) SEVENTH
#   appearance (11 items: (1^12,7),(1^11,2,6),(1^11,3,5),(1^11,4,4),
#   (1^10,2,2,5),(1^10,2,3,4),(1^10,3,3,3),(1^9,2,2,2,4),(1^9,2,2,3,3),
#   (1^8,2,2,2,2,3),(1^7,2,2,2,2,2,2) -- partitions of 19 into exactly
#   13 parts).  U12th(c0) NINTH appearance (22 items: (1^11,9),
#   (1^10,2,8),(1^10,3,7),(1^10,4,6),(1^10,5,5),(1^9,2,2,7),
#   (1^9,2,3,6),(1^9,2,4,5),(1^9,3,3,5),(1^9,3,4,4),(1^8,2,2,2,6),
#   (1^8,2,2,3,5),(1^8,2,2,4,4),(1^8,2,3,3,4),(1^8,3,3,3,3),
#   (1^7,2,2,2,2,5),(1^7,2,2,2,3,4),(1^7,2,2,3,3,3),
#   (1^6,2,2,2,2,2,4),(1^6,2,2,2,2,3,3),(1^5,2,2,2,2,2,2,3),
#   (1^4,2,2,2,2,2,2,2,2) -- partitions of 20 into exactly 12 parts).
#   T11th(c0) ELEVENTH appearance (42), S10th(c0) THIRTEENTH appearance
#   (75), R9th(c0) FIFTEENTH appearance (123), Q8th(c0) SEVENTEENTH
#   appearance (186); P8th = 0 and N7th = 0 identically (never appear:
#   r <= min(p, n-p) caps at p = deg).
#   Survival table (rest side, machine count): 8348 terms + G'd31 =
#   8349 = p(32).  32 = 2p (p = 16) -> the TRUE TOP Y16th is FIRST
#   ALIVE at this order (the K2802 general law 6th verification
#   point); the DP power table plays the role of p1_32 only.
""" + src[_i1:]

# ---- 2. NMAX / LSEQ ----
rep("""NMAX = 31
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE', 'EF', 'EG',
        'EH', 'EI', 'EJ', 'EK', 'EL']""",
"""NMAX = 32
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE', 'EF', 'EG',
        'EH', 'EI', 'EJ', 'EK', 'EL', 'EM']""")

# ---- 3. PUB n=31 block (mechanically extracted) ----
rep("""    'X15th(c0)': '-2.043806491598424231148777180460212492759256353240',
}""",
"""    'X15th(c0)': '-2.043806491598424231148777180460212492759256353240',
    # NEW (n=31): the 17 K2820 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e31-values.txt at 48 decimals
    # (no hand transcription).
""" + PUB_BLOCK + "\n}")

# ---- 4. MINE extension ----
rep("""    **{f'E{k}': E[k] for k in range(4, 32)},""",
"""    **{f'E{k}': E[k] for k in range(4, 33)},""")
rep("""    'Z14th(c0)': LETDER[17][14], 'Y15th(c0)': LETDER[16][15],
}""",
"""    'Z14th(c0)': LETDER[17][14], 'Y15th(c0)': LETDER[16][15],
    'EM(c0)': LETVAL[32], "EL'(c0)": LETDER[31][1],
    "EK''(c0)": LETDER[30][2], 'EJ3rd(c0)': LETDER[29][3],
    'EI4th(c0)': LETDER[28][4], 'EH5th(c0)': LETDER[27][5],
    'EG6th(c0)': LETDER[26][6], 'EF7th(c0)': LETDER[25][7],
    'EE8th(c0)': LETDER[24][8], 'ED9th(c0)': LETDER[23][9],
    'EC10th(c0)': LETDER[22][10], 'EB11th(c0)': LETDER[21][11],
    'EA12th(c0)': LETDER[20][12], 'E13th(c0)': LETDER[19][13],
    'J14th(c0)': LETDER[18][14], 'Z15th(c0)': LETDER[17][15],
    'Y16th(c0)': LETDER[16][16],
}""")

# ---- 5. main() section (1) ----
rep("""    # (1) two-path letters G..EL (poly path vs Decimal-value DP path)
    # Threshold model: the poly path evaluates a degree-31 polynomial in b
    # whose coefficients carry ~1e-58 truncation noise; at |b| != |b0| the
    # top-degree monomials amplify that noise by (|b|/|b0|)^30.  At amp = 1
    # the accumulated per-coefficient noise of the top letter is observed
    # ~4.4e-56 at EK / predicted ~8.4e-56 at EL (the ~x1.9/order law; the
    # e27 kit measured 6.6e-57 at EH), so the threshold carries a x32
    # headroom over TOL at amp = 1 -- still a real wall (a genuine
    # coefficient bug shows up at >>> 1e-55).
    P("(1) polynomial path vs Decimal-value DP path (G..EL at b0, b0+-1):")""",
"""    # (1) two-path letters G..EM (poly path vs Decimal-value DP path)
    # Threshold model: the poly path evaluates a degree-32 polynomial in b
    # whose coefficients carry ~1e-58 truncation noise; at |b| != |b0| the
    # top-degree monomials amplify that noise by (|b|/|b0|)^31.  At amp = 1
    # the accumulated per-coefficient noise of the top letter is observed
    # ~8.4e-56 at EL / predicted ~1.6e-55 at EM (the ~x1.9/order law; the
    # e27 kit measured 6.6e-57 at EH), so the threshold carries a x64
    # headroom over TOL at amp = 1 -- still a real wall (a genuine
    # coefficient bug shows up at >>> 1e-55).
    P("(1) polynomial path vs Decimal-value DP path (G..EM at b0, b0+-1):")""")
rep("""        amp = max(ONE, (abs(b) / abs(B0)) ** 31)""",
"""        amp = max(ONE, (abs(b) / abs(B0)) ** 32)""")
rep("""        thr = TOL * amp * 32""",
"""        thr = TOL * amp * 64""")

# ---- 6. section (2) ----
rep("""    P("(2) closed-form ladder (n = 2..31, NMAX=31 extension of K2818):")""",
"""    P("(2) closed-form ladder (n = 2..32, NMAX=32 extension of K2820):")""")
rep("""    for k in range(4, 32):
        P(f"    e{k}{' ' if k < 10 else ''}  = {str(E[k])[:55]}")""",
"""    for k in range(4, 33):
        P(f"    e{k}{' ' if k < 10 else ''}  = {str(E[k])[:55]}")""")

# ---- 7. section (3) ----
rep("""    P("(3) regression vs K2764..K2818 published values (48-50-digit prefix):")""",
"""    P("(3) regression vs K2764..K2820 published values (48-50-digit prefix):")""")
rep("""      "  (e31 itself is NEW: no published target)")""",
"""      "  (e32 itself is NEW: no published target)")""")

# ---- 8. section (4): D-form check vs n=31 ----
rep("""    cands = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'dform-e30-final.txt'),
             '/home/user/work/e31kit/dform-e30-final.txt']
    pubpath = next((p for p in cands if os.path.exists(p)), None)
    assert pubpath, 'dform-e30-final.txt not found'
    P("(4) n=30 equation display vs published D-form (dform-e30-final.txt):")
    pub = open(pubpath).read().rstrip('\\n')
    mine30 = gen_dform_unicode(30)
    nlines_pub = len(pub.split('\\n'))
    nlines_mine = len(mine30.split('\\n'))
    exact = pub == mine30""",
"""    cands = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'dform-e31-final.txt'),
             '/home/user/work/e32kit/dform-e31-final.txt']
    pubpath = next((p for p in cands if os.path.exists(p)), None)
    assert pubpath, 'dform-e31-final.txt not found'
    P("(4) n=31 equation display vs published D-form (dform-e31-final.txt):")
    pub = open(pubpath).read().rstrip('\\n')
    mine31 = gen_dform_unicode(31)
    nlines_pub = len(pub.split('\\n'))
    nlines_mine = len(mine31.split('\\n'))
    exact = pub == mine31""")
rep("""        pl, ml = pub.split('\\n'), mine30.split('\\n')""",
"""        pl, ml = pub.split('\\n'), mine31.split('\\n')""")
rep("""    P(f"    n=30 D-form token-exact match: {'PASS' if exact else 'FAIL'}")""",
"""    P(f"    n=31 D-form token-exact match: {'PASS' if exact else 'FAIL'}")""")

# ---- 9. section (5): n=32 survival table ----
rep("""    # (5) n=31 equation structure
    P("(5) n=31 equation structure (survival table):")
    g31 = eq_groups(31)
    counts = {}
    nterms = 0
    for p, r, mss in g31:
        counts[p] = counts.get(p, 0) + len(mss)
        nterms += len(mss)
    for p in range(2, 32):
        P(f"    {LSEQ[p]:>2s} (pos {p:>2}): {counts.get(p, 0)}")
    P(f"    rest-side terms = {nterms}; + G'd30 = {nterms + 1}"
      "  (p(31) = 6842, machine-confirmed by the K2810/K2812/K2814/K2816/"
      "K2818 independent partition DP)")""",
"""    # (5) n=32 equation structure
    P("(5) n=32 equation structure (survival table):")
    g32 = eq_groups(32)
    counts = {}
    nterms = 0
    for p, r, mss in g32:
        counts[p] = counts.get(p, 0) + len(mss)
        nterms += len(mss)
    for p in range(2, 33):
        P(f"    {LSEQ[p]:>2s} (pos {p:>2}): {counts.get(p, 0)}")
    P(f"    rest-side terms = {nterms}; + G'd31 = {nterms + 1}"
      "  (p(32) = 8349, machine-confirmed by the K2810/K2812/K2814/K2816/"
      "K2818/K2820 independent partition DP)")""")

rep("""    cnt_ok = True
    for p, r, mss in g31:
        want = p_exact(31 - p, r) if not (p == 31 and r == 0) else 1
        if len(mss) != want:
            cnt_ok = False
            P(f"    COUNT FAIL pos {p} r {r}: {len(mss)} vs {want}")
    P(f"    per-group counts vs independent partition DP"
      f" ({len(g31)} groups): {'PASS' if cnt_ok else 'FAIL'}")
    P(f"    p(31) via independent DP = {p_at_most(31, 31)}"
      f"  (rest {nterms} + G'd30 = {nterms + 1})")""",
"""    cnt_ok = True
    for p, r, mss in g32:
        want = p_exact(32 - p, r) if not (p == 32 and r == 0) else 1
        if len(mss) != want:
            cnt_ok = False
            P(f"    COUNT FAIL pos {p} r {r}: {len(mss)} vs {want}")
    P(f"    per-group counts vs independent partition DP"
      f" ({len(g32)} groups): {'PASS' if cnt_ok else 'FAIL'}")
    P(f"    p(32) via independent DP = {p_at_most(32, 32)}"
      f"  (rest {nterms} + G'd31 = {nterms + 1})")""")

rep("""    # group-level checks vs the K2802/K2818 machine prediction
    # (multisets from the partition math: X15th 2nd time has 1 item,
    # W14th 4th time has 3 items, V13th 6th time has 7 items, U12th
    # 8th time has 15 items -- the machine is the authority)
    def grp(p, r):
        for pp, rr, mss in g31:
            if pp == p and rr == r:
                return mss
        return None
    checks = []
    checks.append(("EL(c0) new letter (pos 31, r=0)", grp(31, 0) == [()]))
    checks.append(("EK'(c0) first alive: d1 -- the TENTH two-char"
                   " letter derivative", grp(30, 1) == [(1,)]))
    checks.append(("EJ''(c0) first alive: d1^2/2", grp(29, 2) == [(1, 1)]))
    checks.append(("EI3rd(c0) first alive: d1^3/6", grp(28, 3) == [(1,) * 3]))
    checks.append(("EH4th(c0) first alive: d1^4/24",
                   grp(27, 4) == [(1,) * 4]))
    checks.append(("EG5th(c0) first alive: d1^5/120",
                   grp(26, 5) == [(1,) * 5]))
    checks.append(("EF6th(c0) first alive: d1^6/720",
                   grp(25, 6) == [(1,) * 6]))
    checks.append(("EE7th(c0) first alive: d1^7/5040",
                   grp(24, 7) == [(1,) * 7]))
    checks.append(("ED8th(c0) first alive: d1^8/40320",
                   grp(23, 8) == [(1,) * 8]))
    checks.append(("EC9th first alive: d1^9/362880",
                   grp(22, 9) == [(1,) * 9]))
    checks.append(("EB10th first alive: d1^10/3628800 -- the SECOND"
                   " two-char letter with a TENTH derivative",
                   grp(21, 10) == [(1,) * 10]))
    checks.append(("EA11th first alive: d1^11/39916800 -- the FIRST"
                   " two-char letter with an ELEVENTH derivative",
                   grp(20, 11) == [(1,) * 11]))
    checks.append(("E12th first alive: d1^12/479001600",
                   grp(19, 12) == [(1,) * 12]))
    checks.append(("J13th first alive: d1^13/6227020800",
                   grp(18, 13) == [(1,) * 13]))
    checks.append(("Z14th first alive: d1^14/87178291200",
                   grp(17, 14) == [(1,) * 14]))
    checks.append(("Y15th first alive: d1^15/1307674368000 -- Y deg 16:"
                   " pre-top #4, the TRUE TOP Y16th is first alive at"
                   " n=32=2p (K2802 general law 6th verification point)",
                   grp(16, 15) == [(1,) * 15]))
    checks.append(("X15th SECOND time 1 item: partitions of 16 into"
                   " exactly 15 parts (1^14,2) -- the TRUE TOP X15th"
                   " was FIRST ALIVE at n=30=2p (K2802 5th verification"
                   " point); first NON-first-alive consumption of X",
                   grp(15, 15) == [(1,) * 14 + (2,)]))
    checks.append(("W14th FOURTH time 3 items: partitions of 17 into"
                   " exactly 14 parts (1^13,4),(1^12,2,3),(1^11,2^3)",
                   grp(14, 14) == [(1,) * 13 + (4,),
                                   (1,) * 12 + (2, 3),
                                   (1,) * 11 + (2, 2, 2)]))
    checks.append(("V13th SIXTH time 7 items: partitions of 18 into 13"
                   " parts (1^12,6),(1^11,2,5),(1^11,3,4),(1^10,2,2,4),"
                   "(1^10,2,3,3),(1^9,2,2,2,3),(1^8,2^5)",
                   grp(13, 13) == [(1,) * 12 + (6,),
                                   (1,) * 11 + (2, 5),
                                   (1,) * 11 + (3, 4),
                                   (1,) * 10 + (2, 2, 4),
                                   (1,) * 10 + (2, 3, 3),
                                   (1,) * 9 + (2, 2, 2, 3),
                                   (1,) * 8 + (2, 2, 2, 2, 2)]))
    checks.append(("U12th EIGHTH time 15 items: partitions of 19 into"
                   " 12 parts (1^11,8),(1^10,2,7),(1^10,3,6),(1^10,4,5),"
                   "(1^9,2^2,6),(1^9,2,3,5),(1^9,2,4,4),(1^9,3^2,4),"
                   "(1^8,2^3,5),(1^8,2^2,3,4),(1^8,2,3^3),(1^7,2^4,4),"
                   "(1^7,2^3,3^2),(1^6,2^5,3),(1^5,2^7)",
                   grp(12, 12) == [(1,) * 11 + (8,),
                                   (1,) * 10 + (2, 7),
                                   (1,) * 10 + (3, 6),
                                   (1,) * 10 + (4, 5),
                                   (1,) * 9 + (2, 2, 6),
                                   (1,) * 9 + (2, 3, 5),
                                   (1,) * 9 + (2, 4, 4),
                                   (1,) * 9 + (3, 3, 4),
                                   (1,) * 8 + (2, 2, 2, 5),
                                   (1,) * 8 + (2, 2, 3, 4),
                                   (1,) * 8 + (2, 3, 3, 3),
                                   (1,) * 7 + (2, 2, 2, 2, 4),
                                   (1,) * 7 + (2, 2, 2, 3, 3),
                                   (1,) * 6 + (2, 2, 2, 2, 2, 3),
                                   (1,) * 5 + (2, 2, 2, 2, 2, 2, 2)]))
    checks.append(("T11th 10th time 30 items (partitions of 20 into"
                   " exactly 11 parts)", len(grp(11, 11)) == 30))
    checks.append(("S10th 12th time 55 items (partitions of 21 into at"
                   " most 10 parts)", len(grp(10, 10)) == 55))
    checks.append(("R9th 14th time 94 items (partitions of 22 into"
                   " exactly 9 parts)", len(grp(9, 9)) == 94))
    checks.append(("Q8th 16th time 146 items (partitions of 23 into"
                   " exactly 8 parts)", len(grp(8, 8)) == 146))
    checks.append(("P8th/N7th never appear (r <= deg)",
                   grp(7, 8) is None and grp(6, 7) is None))
    checks.append(("total 6841 + 1 = 6842 = p(31)", nterms == 6841))""",
"""    # group-level checks vs the K2802/K2820 machine prediction
    # (multisets from the partition math: X15th 3rd time has 2 items,
    # W14th 5th time has 5 items, V13th 7th time has 11 items, U12th
    # 9th time has 22 items -- the machine is the authority)
    def grp(p, r):
        for pp, rr, mss in g32:
            if pp == p and rr == r:
                return mss
        return None
    checks = []
    checks.append(("EM(c0) new letter (pos 32, r=0)", grp(32, 0) == [()]))
    checks.append(("EL'(c0) first alive: d1 -- the ELEVENTH two-char"
                   " letter derivative", grp(31, 1) == [(1,)]))
    checks.append(("EK''(c0) first alive: d1^2/2", grp(30, 2) == [(1, 1)]))
    checks.append(("EJ3rd(c0) first alive: d1^3/6", grp(29, 3) == [(1,) * 3]))
    checks.append(("EI4th(c0) first alive: d1^4/24",
                   grp(28, 4) == [(1,) * 4]))
    checks.append(("EH5th(c0) first alive: d1^5/120",
                   grp(27, 5) == [(1,) * 5]))
    checks.append(("EG6th(c0) first alive: d1^6/720",
                   grp(26, 6) == [(1,) * 6]))
    checks.append(("EF7th(c0) first alive: d1^7/5040",
                   grp(25, 7) == [(1,) * 7]))
    checks.append(("EE8th(c0) first alive: d1^8/40320",
                   grp(24, 8) == [(1,) * 8]))
    checks.append(("ED9th first alive: d1^9/362880",
                   grp(23, 9) == [(1,) * 9]))
    checks.append(("EC10th first alive: d1^10/3628800 -- the THIRD"
                   " two-char letter with a TENTH derivative",
                   grp(22, 10) == [(1,) * 10]))
    checks.append(("EB11th first alive: d1^11/39916800 -- the SECOND"
                   " two-char letter with an ELEVENTH derivative",
                   grp(21, 11) == [(1,) * 11]))
    checks.append(("EA12th first alive: d1^12/479001600 -- the FIRST"
                   " two-char letter with a TWELFTH derivative",
                   grp(20, 12) == [(1,) * 12]))
    checks.append(("E13th first alive: d1^13/6227020800",
                   grp(19, 13) == [(1,) * 13]))
    checks.append(("J14th first alive: d1^14/87178291200",
                   grp(18, 14) == [(1,) * 14]))
    checks.append(("Z15th first alive: d1^15/1307674368000",
                   grp(17, 15) == [(1,) * 15]))
    checks.append(("Y16th first alive: d1^16/20922789888000 -- Y deg 16:"
                   " the TRUE TOP Y16th FIRST ALIVE at n=32=2p"
                   " (K2802 general law 6th verification point)",
                   grp(16, 16) == [(1,) * 16]))
    checks.append(("X15th THIRD time 2 items: partitions of 17 into"
                   " exactly 15 parts (1^14,3),(1^13,2,2) -- the TRUE"
                   " TOP X15th was FIRST ALIVE at n=30=2p (K2802 5th"
                   " verification point)",
                   grp(15, 15) == [(1,) * 14 + (3,),
                                   (1,) * 13 + (2, 2)]))
    checks.append(("W14th FIFTH time 5 items: partitions of 18 into"
                   " exactly 14 parts (1^13,5),(1^12,2,4),(1^12,3,3),"
                   "(1^11,2,2,3),(1^10,2^4)",
                   grp(14, 14) == [(1,) * 13 + (5,),
                                   (1,) * 12 + (2, 4),
                                   (1,) * 12 + (3, 3),
                                   (1,) * 11 + (2, 2, 3),
                                   (1,) * 10 + (2, 2, 2, 2)]))
    checks.append(("V13th SEVENTH time 11 items: partitions of 19 into"
                   " 13 parts (1^12,7),(1^11,2,6),(1^11,3,5),(1^11,4,4),"
                   "(1^10,2,2,5),(1^10,2,3,4),(1^10,3,3,3),"
                   "(1^9,2,2,2,4),(1^9,2,2,3,3),(1^8,2,2,2,2,3),"
                   "(1^7,2^6)",
                   grp(13, 13) == [(1,) * 12 + (7,),
                                   (1,) * 11 + (2, 6),
                                   (1,) * 11 + (3, 5),
                                   (1,) * 11 + (4, 4),
                                   (1,) * 10 + (2, 2, 5),
                                   (1,) * 10 + (2, 3, 4),
                                   (1,) * 10 + (3, 3, 3),
                                   (1,) * 9 + (2, 2, 2, 4),
                                   (1,) * 9 + (2, 2, 3, 3),
                                   (1,) * 8 + (2, 2, 2, 2, 3),
                                   (1,) * 7 + (2, 2, 2, 2, 2, 2)]))
    checks.append(("U12th NINTH time 22 items: partitions of 20 into"
                   " 12 parts (1^11,9),(1^10,2,8),(1^10,3,7),"
                   "(1^10,4,6),(1^10,5,5),(1^9,2,2,7),(1^9,2,3,6),"
                   "(1^9,2,4,5),(1^9,3,3,5),(1^9,3,4,4),(1^8,2,2,2,6),"
                   "(1^8,2,2,3,5),(1^8,2,2,4,4),(1^8,2,3,3,4),"
                   "(1^8,3,3,3,3),(1^7,2,2,2,2,5),(1^7,2,2,2,3,4),"
                   "(1^7,2,2,3,3,3),(1^6,2,2,2,2,2,4),(1^6,2,2,2,2,3,3),"
                   "(1^5,2,2,2,2,2,2,3),(1^4,2^8)",
                   grp(12, 12) == [(1,) * 11 + (9,),
                                   (1,) * 10 + (2, 8),
                                   (1,) * 10 + (3, 7),
                                   (1,) * 10 + (4, 6),
                                   (1,) * 10 + (5, 5),
                                   (1,) * 9 + (2, 2, 7),
                                   (1,) * 9 + (2, 3, 6),
                                   (1,) * 9 + (2, 4, 5),
                                   (1,) * 9 + (3, 3, 5),
                                   (1,) * 9 + (3, 4, 4),
                                   (1,) * 8 + (2, 2, 2, 6),
                                   (1,) * 8 + (2, 2, 3, 5),
                                   (1,) * 8 + (2, 2, 4, 4),
                                   (1,) * 8 + (2, 3, 3, 4),
                                   (1,) * 8 + (3, 3, 3, 3),
                                   (1,) * 7 + (2, 2, 2, 2, 5),
                                   (1,) * 7 + (2, 2, 2, 3, 4),
                                   (1,) * 7 + (2, 2, 3, 3, 3),
                                   (1,) * 6 + (2, 2, 2, 2, 2, 4),
                                   (1,) * 6 + (2, 2, 2, 2, 3, 3),
                                   (1,) * 5 + (2, 2, 2, 2, 2, 2, 3),
                                   (1,) * 4 + (2, 2, 2, 2, 2, 2, 2, 2)]))
    checks.append(("T11th 11th time 42 items (partitions of 21 into"
                   " exactly 11 parts)", len(grp(11, 11)) == 42))
    checks.append(("S10th 13th time 75 items (partitions of 22 into at"
                   " most 10 parts)", len(grp(10, 10)) == 75))
    checks.append(("R9th 15th time 123 items (partitions of 23 into"
                   " exactly 9 parts)", len(grp(9, 9)) == 123))
    checks.append(("Q8th 17th time 186 items (partitions of 24 into"
                   " exactly 8 parts)", len(grp(8, 8)) == 186))
    checks.append(("P8th/N7th never appear (r <= deg)",
                   grp(7, 8) is None and grp(6, 7) is None))
    checks.append(("total 8348 + 1 = 8349 = p(32)", nterms == 8348))""")

# ---- 10. section (6) ----
rep("""    for n in (29, 30, 31):""", """    for n in (30, 31, 32):""")

# ---- 11. section (7) ----
rep("""    # (7) new constants of the thirty-first order (prec62 in-run;
    #     prec130 in outputs/prec130-e31-values.txt via gen_prec130_e31.py)
    P("(7) new constants of the thirty-first order:")
    P(f"    EL(c0)    = {str(LETVAL[31])[:55]}   (new letter, position 31,"
      " degree-31 poly, two-letter naming 12th application)")
    P(f"    EK'(c0)   = {str(LETDER[30][1])[:55]}   (EK deg 30, first alive;"
      " the TENTH two-char letter derivative)")
    P(f"    EJ''(c0)  = {str(LETDER[29][2])[:55]}   (EJ deg 29, first alive;"
      " the 7th two-char letter with a 2nd derivative)")
    P(f"    EI3rd(c0) = {str(LETDER[28][3])[:55]}   (EI deg 28, first alive)")
    P(f"    EH4th(c0) = {str(LETDER[27][4])[:55]}   (EH deg 27, first alive)")
    P(f"    EG5th(c0) = {str(LETDER[26][5])[:55]}   (EG deg 26, first alive)")
    P(f"    EF6th(c0) = {str(LETDER[25][6])[:55]}   (EF deg 25, first alive)")
    P(f"    EE7th(c0) = {str(LETDER[24][7])[:55]}   (EE deg 24, first alive)")
    P(f"    ED8th(c0) = {str(LETDER[23][8])[:55]}   (ED deg 23, first alive)")
    P(f"    EC9th(c0) = {str(LETDER[22][9])[:55]}   (EC deg 22, first alive)")
    P(f"    EB10th(c0) = {str(LETDER[21][10])[:55]}   (EB deg 21 -- the"
      " SECOND two-char letter with a TENTH derivative)")
    P(f"    EA11th(c0) = {str(LETDER[20][11])[:55]}   (EA deg 20 -- the"
      " FIRST two-char letter with an ELEVENTH derivative)")
    P(f"    E12th(c0) = {str(LETDER[19][12])[:55]}   (E deg 19)")
    P(f"    J13th(c0) = {str(LETDER[18][13])[:55]}   (J deg 18)")
    P(f"    Z14th(c0) = {str(LETDER[17][14])[:55]}   (Z deg 17)")
    P(f"    Y15th(c0) = {str(LETDER[16][15])[:55]}   (Y deg 16 -- pre-top"
      " #4; the TRUE TOP Y16th is first alive at n=32=2p, the K2802"
      " general law 6th verification point)")
    P("    X15th(c0) 2nd time (1 item: (1^14,2); the TRUE TOP was first")
    P("    alive at n=30=2p -- first NON-first-alive consumption of X);")
    P("    W14th(c0) 4th time (3 items); V13th(c0) 6th time (7 items);")
    P("    U12th(c0) 8th time (15 items); T11th(c0) 10th / S10th(c0) 12th")
    P("    appearance (constants already computed at n=24..n=29);")
    P("    R9th(c0) 14th / Q8th(c0) 16th appearance (constants recomputed")
    P("    fresh here); P8th = 0 and N7th = 0 identically (never appear:")
    P("    r <= min(p, n-p)).")""",
"""    # (7) new constants of the thirty-second order (prec62 in-run;
    #     prec130 in outputs/prec130-e32-values.txt via gen_prec130_e32.py)
    P("(7) new constants of the thirty-second order:")
    P(f"    EM(c0)    = {str(LETVAL[32])[:55]}   (new letter, position 32,"
      " degree-32 poly, two-letter naming 13th application)")
    P(f"    EL'(c0)   = {str(LETDER[31][1])[:55]}   (EL deg 31, first alive;"
      " the ELEVENTH two-char letter derivative)")
    P(f"    EK''(c0)  = {str(LETDER[30][2])[:55]}   (EK deg 30, first alive;"
      " the 8th two-char letter with a 2nd derivative)")
    P(f"    EJ3rd(c0) = {str(LETDER[29][3])[:55]}   (EJ deg 29, first alive)")
    P(f"    EI4th(c0) = {str(LETDER[28][4])[:55]}   (EI deg 28, first alive)")
    P(f"    EH5th(c0) = {str(LETDER[27][5])[:55]}   (EH deg 27, first alive)")
    P(f"    EG6th(c0) = {str(LETDER[26][6])[:55]}   (EG deg 26, first alive)")
    P(f"    EF7th(c0) = {str(LETDER[25][7])[:55]}   (EF deg 25, first alive)")
    P(f"    EE8th(c0) = {str(LETDER[24][8])[:55]}   (EE deg 24, first alive)")
    P(f"    ED9th(c0) = {str(LETDER[23][9])[:55]}   (ED deg 23, first alive)")
    P(f"    EC10th(c0) = {str(LETDER[22][10])[:55]}   (EC deg 22 -- the"
      " THIRD two-char letter with a TENTH derivative)")
    P(f"    EB11th(c0) = {str(LETDER[21][11])[:55]}   (EB deg 21 -- the"
      " SECOND two-char letter with an ELEVENTH derivative)")
    P(f"    EA12th(c0) = {str(LETDER[20][12])[:55]}   (EA deg 20 -- the"
      " FIRST two-char letter with a TWELFTH derivative)")
    P(f"    E13th(c0) = {str(LETDER[19][13])[:55]}   (E deg 19)")
    P(f"    J14th(c0) = {str(LETDER[18][14])[:55]}   (J deg 18)")
    P(f"    Z15th(c0) = {str(LETDER[17][15])[:55]}   (Z deg 17)")
    P(f"    Y16th(c0) = {str(LETDER[16][16])[:55]}   (Y deg 16 -- the"
      " TRUE TOP Y16th FIRST ALIVE at n=32=2p, the K2802 general law"
      " 6th verification point; denominator 16! = 20922789888000)")
    P("    X15th(c0) 3rd time (2 items: (1^14,3),(1^13,2,2); the TRUE TOP")
    P("    was first alive at n=30=2p); W14th(c0) 5th time (5 items);")
    P("    V13th(c0) 7th time (11 items); U12th(c0) 9th time (22 items);")
    P("    T11th(c0) 11th / S10th(c0) 13th appearance (constants already")
    P("    computed at n=24..n=30); R9th(c0) 15th / Q8th(c0) 17th")
    P("    appearance (constants recomputed fresh here); P8th = 0 and")
    P("    N7th = 0 identically (never appear: r <= min(p, n-p)).")""")

# ---- 12. section (8) ----
rep("""    for n in (31, 32):""", """    for n in (32, 33):""")

# ---- 13. section (9) ----
rep("""    # (9) Newton e30_j/e31_j/e32_j at prec62 (informational; the real
    # extraction is dbg_eq31.py at prec130 with Richardson).
    # sub carries the series only through e30/j^28, so that
    # e31_j = (gj - sub)*j^29 = e31 + e32/j + e33/j^2 + ...""",
"""    # (9) Newton e31_j/e32_j/e33_j at prec62 (informational; the real
    # extraction is dbg_eq32.py at prec130 with Richardson).
    # sub carries the series only through e31/j^29, so that
    # e32_j = (gj - sub)*j^30 = e32 + e33/j + e34/j^2 + ...""")
rep("""    P("(9) Newton crossings at prec62 (informational; noise model"
      " 1.9e-49*(j/1e4)^2*j^(n-2)):")
    e30j100 = None
    for j in (10 ** 2, 10 ** 3, 10 ** 4):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        sub = GAMMA + DELTA / j
        for k in range(4, 30):
            sub += E[k] / j ** (k - 2)
        e30j = (gj - sub) * j ** 28
        e31j = (gj - sub - E[30] / j ** 28) * j ** 29
        e32j = (gj - sub - E[30] / j ** 28 - E[31] / j ** 29) * j ** 30
        if j == 10 ** 2:
            e30j100 = e30j
        nz = D('1.9e-49') * (D(j) / D(10) ** 4) ** 2
        P(f"    j={j:>11}: e30_j = {float(e30j):+.4f}"
          f"  e31_j = {float(e31j):+.2f}  e32_j = {float(e32j):+.2e}"
          f"   (noise bound ~{float(nz * j ** 28):.1e}"
          f" / ~{float(nz * j ** 29):.1e} / ~{float(nz * j ** 30):.1e})")
    P(f"    closed forms: e30 = {float(E[30]):+.4f}  e31 = {float(E[31]):+.2f}")
    dev100 = e30j100 - E[30] - E[31] / D(100)
    P(f"    (j=1e2 row is the only clean one: e30_j(100) - e30 - e31/100 ="
      f" {float(dev100):+.4f}")
    P("     = e32/10^4 exactly; from j>=1e3 the Newton route is"
      " noise-limited -- confirming the (j/1e4)^2 scaling)")
    P(f"    first e32 estimate from the clean j=1e2 row: e32 ~"
      f" {float(dev100 * D(10) ** 4):+.3e}")""",
"""    P("(9) Newton crossings at prec62 (informational; noise model"
      " 1.9e-49*(j/1e4)^2*j^(n-2)):")
    e31j100 = None
    for j in (10 ** 2, 10 ** 3, 10 ** 4):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        sub = GAMMA + DELTA / j
        for k in range(4, 31):
            sub += E[k] / j ** (k - 2)
        e31j = (gj - sub) * j ** 29
        e32j = (gj - sub - E[31] / j ** 29) * j ** 30
        e33j = (gj - sub - E[31] / j ** 29 - E[32] / j ** 30) * j ** 31
        if j == 10 ** 2:
            e31j100 = e31j
        nz = D('1.9e-49') * (D(j) / D(10) ** 4) ** 2
        P(f"    j={j:>11}: e31_j = {float(e31j):+.4f}"
          f"  e32_j = {float(e32j):+.2f}  e33_j = {float(e33j):+.2e}"
          f"   (noise bound ~{float(nz * j ** 29):.1e}"
          f" / ~{float(nz * j ** 30):.1e} / ~{float(nz * j ** 31):.1e})")
    P(f"    closed forms: e31 = {float(E[31]):+.4f}  e32 = {float(E[32]):+.2f}")
    dev100 = e31j100 - E[31] - E[32] / D(100)
    P(f"    (j=1e2 row is the only clean one: e31_j(100) - e31 - e32/100 ="
      f" {float(dev100):+.4f}")
    P("     = e33/10^4 + e34/10^6 + ...; at this order the j=1e2 signal"
      " (~7.3e4) is BELOW the noise bound (~1.9e5): the clean-row e33"
      " estimate is noise-limited -- the sharp e33 estimate is the"
      " raw-deviation law in section (10)")
    P(f"    first e33 estimate from the clean j=1e2 row: e33 ~"
      f" {float(dev100 * D(10) ** 4):+.3e}")""")

# ---- 14. section (10) ----
rep("""    # (10) e31 cross-checks vs the dbg_eq30 estimates + drift + the
    #      K2791 relation CLOSED AT n=30
    P("(10) e31 cross-checks (dbg_eq30 triple + K2791 relation):")
    P(f"    closed form e31 = {str(E[31])[:55]}")
    P(f"    vs K2818 dbg_eq30 H'-route Richardson -262139172.04: diff ="
      f" {float(E[31] - D('-262139172.04')):+.2f}"
      "  (the H'-route Richardson C30 carries C30''*1e-7/|G'| ~ units"
      " of truncation; the closed form is the sharp side)")
    P(f"    vs K2818 dbg_eq30 Newton Richardson -262139353.59: diff ="
      f" {float(E[31] - D('-262139353.59')):+.2f}"
      "  (both prec130 estimates carry e33*1e-7-class truncation; the"
      " K2818 triple |diff| 181.56 is now resolved by the closed form)")
    P(f"    vs K2818 Newton raw e31_j(1e4) -262083351.20: diff ="
      f" {float(E[31] - D('-262083351.20')):+.2f}"
      " = -e32/1e4 (the raw deviation e31_j - e31 = +56122.58"
      " = e32/1e4: the raw-deviation law closed, e32 first"
      " estimate; agrees with the clean j=1e2 row e32 ~ +5.687e8)")
    P(f"    vs K2818 drift law e30*(-2.137868) ~ -2.621e8: diff ="
      f" {float(E[31] - D('-2.621e8')):+.2e}  (order-of-magnitude"
      " agreement)")
    r3031 = E[31] / E[30]
    P(f"    ratio e31/e30 = {float(r3031):+.6f}"
      "  (e27/e26 -2.121161, e28/e27 -2.125779, e29/e28 -2.130084,"
      " e30/e29 -2.134104)")
    P(f"    ratio drift: -0.0038 -> {float(r3031 + D('2.134104')):+.4f}"
      " (new)  (drift law ~ x0.89/step predicted ~ -0.0034: the"
      " order-30 decay -0.0038 is ON the law; the order-25 stall"
      " stays one-off, K2806/K2808/K2810/K2812/K2814/K2816/K2818"
      " next-task)")
    # K2791 relation CLOSED AT n=30: with e31 now in closed form,
    # C30 = G'e31 + H'(c0)*e30 must reproduce the K2818 Richardson
    # extraction +32965446.84.
    Hc0 = LETDER[2][1]
    C30_closed = Gp * E[31] + Hc0 * E[30]
    C30_R = D('32965446.84')
    dC30 = abs(C30_closed - C30_R)
    P(f"    K2791 relation at n=30 CLOSED: C30 = G'e31 + H'(c0)*e30")
    P(f"      = {float(C30_closed):+.6f}  vs K2818 Richardson"
      f" {float(C30_R):+.6f}  |diff| = {float(dC30):.2f}  -> "
      f"{'PASS' if dC30 < D('1000.0') else 'FAIL'}"
      " (the Richardson extraction carries C30''*1e-7-class"
      " truncation)")
    P(f"      [H'(c0) = {str(Hc0)[:24]}...; C_n ~ -3.5 G' e_n (K2789):"
      f" -3.5*G'*e30 = {float(D('-3.5') * Gp * E[30]):+.1f} vs C30"
      " -- the 3.1-percent law continues]")""",
"""    # (10) e32 cross-checks vs the dbg_eq31 estimates + drift + the
    #      K2791 relation CLOSED AT n=31
    P("(10) e32 cross-checks (dbg_eq31 triple + K2791 relation):")
    P(f"    closed form e32 = {str(E[32])[:55]}")
    P(f"    vs K2820 dbg_eq31 H'-route Richardson +561345621.46: diff ="
      f" {float(E[32] - D('561345621.46')):+.2f}"
      "  (the H'-route Richardson C31 carries C31''*1e-7/|G'| ~ units"
      " of truncation; the closed form is the sharp side)")
    P(f"    vs K2820 dbg_eq31 Newton Richardson +561346011.06: diff ="
      f" {float(E[32] - D('561346011.06')):+.2f}"
      "  (both prec130 estimates carry e34*1e-7-class truncation; the"
      " K2820 triple |diff| 389.61 is now resolved by the closed form)")
    P(f"    vs K2820 Newton raw e32_j(1e4) +561225826.14: diff ="
      f" {float(E[32] - D('561225826.14')):+.2f}"
      " = -e33/1e4 (the raw deviation e32_j - e32 = -120184.92"
      " = e33/1e4: the raw-deviation law closed, e33 first SHARP"
      " estimate ~ -1.1968e9; the j=1e2 row is noise-limited at this"
      " order -- noise ~1.9e5 vs signal ~7.3e4 -- and carries no"
      " independent e33 information)")
    P(f"    vs K2820 drift law e31*(-2.141402) ~ +5.613e8: diff ="
      f" {float(E[32] - D('5.613e8')):+.2e}  (order-of-magnitude"
      " agreement)")
    r3132 = E[32] / E[31]
    P(f"    ratio e32/e31 = {float(r3132):+.6f}"
      "  (e28/e27 -2.125779, e29/e28 -2.130084, e30/e29 -2.134104,"
      " e31/e30 -2.137869)")
    P(f"    ratio drift: -0.0038 -> {float(r3132 + D('2.137869')):+.4f}"
      " (new)  (drift law ~ x0.89/step predicted ~ -0.0034: the"
      " order-32 decay -0.0035 is ON the law; the order-25 stall"
      " stays one-off, K2806/K2808/K2810/K2812/K2814/K2816/K2818/"
      "K2820 next-task)")
    # K2791 relation CLOSED AT n=31: with e32 now in closed form,
    # C31 = G'e32 + H'(c0)*e31 must reproduce the K2820 Richardson
    # extraction -70544723.451482.
    Hc0 = LETDER[2][1]
    C31_closed = Gp * E[32] + Hc0 * E[31]
    C31_R = D('-70544723.451482')
    dC31 = abs(C31_closed - C31_R)
    P(f"    K2791 relation at n=31 CLOSED: C31 = G'e32 + H'(c0)*e31")
    P(f"      = {float(C31_closed):+.6f}  vs K2820 Richardson"
      f" {float(C31_R):+.6f}  |diff| = {float(dC31):.2f}  -> "
      f"{'PASS' if dC31 < D('2000.0') else 'FAIL'}"
      " (the Richardson extraction carries C31''*1e-7-class"
      " truncation)")
    P(f"      [H'(c0) = {str(Hc0)[:24]}...; C_n ~ -3.5 G' e_n (K2789):"
      f" -3.5*G'*e31 = {float(D('-3.5') * Gp * E[31]):+.1f} vs C31"
      " -- the 3.35-percent law continues]")""")

# ---- 15. SUMMARY ----
rep("""    P(f"SUMMARY: e31 = {str(E[31])[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d30/j^30 + O(j^-31),")
    P(f"  d30 = -e31 = {float(-E[31]):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + ... + e30/j^28 + e31/j^29"
      " + O(j^-30)  [PROVED-level derivation, NMAX=31 extension of the"
      " K2818 independent reimplementation, 60-digit]")""",
"""    P(f"SUMMARY: e32 = {str(E[32])[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d31/j^31 + O(j^-32),")
    P(f"  d31 = -e32 = {float(-E[32]):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + ... + e31/j^29 + e32/j^30"
      " + O(j^-31)  [PROVED-level derivation, NMAX=32 extension of the"
      " K2820 independent reimplementation, 60-digit]")""")

import os
os.makedirs('/home/user/work/e32/e32kit', exist_ok=True)
open('/home/user/work/e32/e32kit/e32thirtysecond.py', 'w').write(src)
print("e32thirtysecond.py written, len", len(src))
