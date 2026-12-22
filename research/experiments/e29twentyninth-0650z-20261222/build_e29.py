#!/usr/bin/env python3
# Build e29twentyninth.py from e28twentyeighth.py (NMAX=29 extension).
# The 16 K2814 published n=28 constants are extracted MECHANICALLY from
# out-prec130-e28-values.txt at 48 decimals (no hand transcription).
src = open('/home/user/work/e29kit/e28twentyeighth.py').read()

# ---- mechanical extraction of the n=28 published block ----
PUBV = {}
for _line in open('/home/user/work/e29kit/out-prec130-e28-values.txt'):
    _line = _line.strip()
    if not _line or '=' not in _line:
        continue
    _k, _v = [x.strip() for x in _line.split('=', 1)]
    PUBV[_k] = _v

KEYMAP = [
    ('e28', 'E28'),
    ('EI(c0)', 'EI(c0)'),
    ("EH'(c0)", "EH'(c0)"),
    ('EG"(c0)', 'EG"(c0)'),
    ('EF3rd(c0)', 'EF3rd(c0)'),
    ('EE4th(c0)', 'EE4th(c0)'),
    ('ED5th(c0)', 'ED5th(c0)'),
    ('EC6th(c0)', 'EC6th(c0)'),
    ('EB7th(c0)', 'EB7th(c0)'),
    ('EA8th(c0)', 'EA8th(c0)'),
    ('E9th(c0)', 'E9th(c0)'),
    ('J10th(c0)', 'J10th(c0)'),
    ('Z11th(c0)', 'Z11th(c0)'),
    ('Y12th(c0)', 'Y12th(c0)'),
    ('X13th(c0)', 'X13th(c0)'),
    ('W14th(c0)', 'W14th(c0)'),
]
assert len(KEYMAP) == 16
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
rep("""# e28twentyeighth.py - closed form of the twenty-eighth-order crossing
#   constant e28 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d27/j^27 + O(j^-28),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e27/j^25 + e28/j^26 + O(j^-27)
# (K2812 next-task; observations: e28 ~= +2.6974e7 TRIPLE agreement
#  ((i) H'-route Richardson (C27 - H' e27)/G' = +26973582.20,
#   (ii) Newton Richardson e28_j(1e3,1e4) = +26973600.86,
#   (iii) drift law e27*(-2.125778) ~ +2.6974e7), all published in the
#  K2812 kit (0450z); |diff| 18.66 at the same stage as the K2810 e27
#  triple 8.77).
#
# FRESH EXTENSION OF THE K2802/K2804/K2806/K2808/K2810/K2812 INDEPENDENT
# REIMPLEMENTATION (not a textual extension of e27twentyseventh.py): the
# kit lineage is parameterized by NMAX/LSEQ, so the whole ladder
# n = 1..28 (gamma, delta, e4..e28) is rebuilt by setting NMAX = 28 and
# appending the new letter EI (position 28, degree-28 poly in b;
# TWO-LETTER naming convention, NINTH application).  Base""",
"""# e29twentyninth.py - closed form of the twenty-ninth-order crossing
#   constant e29 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d28/j^28 + O(j^-29),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e28/j^26 + e29/j^27 + O(j^-28)
# (K2814 next-task; observations: e29 ~= -5.7456e7 TRIPLE agreement
#  ((i) H'-route Richardson (C28 - H' e28)/G' = -57455983.02,
#   (ii) Newton Richardson e29_j(1e3,1e4) = -57456022.79,
#   (iii) drift law e28*(-2.130083) ~ -5.7456e7), all published in the
#  K2814 kit (0550z); |diff| 39.77 at the same stage as the K2812 e28
#  triple 18.66).
#
# FRESH EXTENSION OF THE K2802/K2804/K2806/K2808/K2810/K2812/K2814
# INDEPENDENT REIMPLEMENTATION (not a textual extension of
# e28twentyeighth.py): the kit lineage is parameterized by NMAX/LSEQ, so
# the whole ladder n = 1..29 (gamma, delta, e4..e29) is rebuilt by
# setting NMAX = 29 and appending the new letter EJ (position 29,
# degree-29 poly in b; TWO-LETTER naming convention, TENTH application).
# Base""")

rep("""# PUBLISHED n=27 D-form (dform-e27-final.txt, K2812 kit, byte-exact""",
"""# PUBLISHED n=28 D-form (dform-e28-final.txt, K2814 kit, byte-exact""")

rep("""#   (a) full-ladder regression: 140 published constants (K2764..K2812,
#       incl. e27 and the 14 n=27 constants, 48-50-digit prefixes);""",
"""#   (a) full-ladder regression: 156 published constants (K2764..K2814,
#       incl. e28 and the 15 n=28 constants, 48-50-digit prefixes);""")

rep("""#   (b) n=27 equation display == published D-form (exact);
#   (c) route (b): ordered-tuple Decimal convolution of the d-array
#       re-derives sum C_p = G' e_n (n = 26, 27, 28);
#   (d) two-path letters: polynomial path vs Decimal-value DP path
#       (G..EI at b0, b0 +- 1);
#   (e) semi-numeric: tLoX residuals R28/R29 (noise law),
#       Newton e27_j/e28_j/e29_j;
#   (f) cross-checks vs the 3 independent e28 estimates + drift law +
#       the K2791 relation CLOSED AT n=27 (C27 = G'e28 + H'e27 vs the
#       K2812 Richardson extraction -3399955.222734);
#   (g) determinism (run twice, byte-identical).
# dbg_a28.py adds the float64 truncated-series wall; dbg_eq28.py adds
# the prec130 rest-method/Richardson/C28/H'-route walls; dbg_dform28.py
# adds the third wall (Unicode roundtrip) and generates
# dform-e28-final.txt.""",
"""#   (b) n=28 equation display == published D-form (exact);
#   (c) route (b): ordered-tuple Decimal convolution of the d-array
#       re-derives sum C_p = G' e_n (n = 27, 28, 29);
#   (d) two-path letters: polynomial path vs Decimal-value DP path
#       (G..EJ at b0, b0 +- 1);
#   (e) semi-numeric: tLoX residuals R29/R30 (noise law),
#       Newton e28_j/e29_j/e30_j;
#   (f) cross-checks vs the 3 independent e29 estimates + drift law +
#       the K2791 relation CLOSED AT n=28 (C28 = G'e29 + H'e28 vs the
#       K2814 Richardson extraction +7236191.959743);
#   (g) determinism (run twice, byte-identical).
# dbg_a29.py adds the float64 truncated-series wall; dbg_eq29.py adds
# the prec130 rest-method/Richardson/C29/H'-route walls; dbg_dform29.py
# adds the third wall (Unicode roundtrip) and generates
# dform-e29-final.txt.""")

rep("""# n = 28 structure (K2802/K2812 machine prediction; p(28) = 3718,
# rest side 3717 terms, 196 groups):
#   new letter EI (position 28, degree-28 poly in b), first alive:
#   EH'(c0) (EH deg 27 -- the SEVENTH two-char letter derivative),
#   EG''(c0) (EG deg 26 -- the 4th two-char letter with a 2nd
#   derivative), EF3rd(c0) (EF deg 25), EE4th(c0) (EE deg 24),
#   ED5th(c0) (ED deg 23), EC6th(c0) (EC deg 22), EB7th(c0) (EB deg
#   21), EA8th(c0) (EA deg 20 -- the FIRST two-char letter with an
#   EIGHTH derivative), E9th(c0), J10th(c0), Z11th(c0), Y12th(c0),
#   X13th(c0), W14th(c0) -- W deg 14: the TRUE TOP W14th is FIRST
#   ALIVE HERE at n=28=2p (K2802 general law 4th verification point,
#   denominator 14! = 87178291200).
#   V13th(c0) THIRD appearance (2 items: (1^12,3),(1^11,2^2) --
#   partitions of 15 into exactly 13 parts).  U12th(c0) FIFTH
#   appearance (5 items: (1^11,5),(1^10,2,4),(1^10,3,3),(1^9,2,2,3),
#   (1^8,2^4)).  T11th(c0) SEVENTH appearance (11 items), S10th(c0)
#   NINTH appearance (22), R9th(c0) ELEVENTH appearance (41), Q8th(c0)
#   THIRTEENTH appearance (70); P8th = 0 and N7th = 0 identically
#   (never appear: r <= min(p, n-p) caps at p = deg).
#   Survival table (rest side, machine count): 3717 terms + G'd27 =
#   3718 = p(28).  28 = 2^2*7 -> the DP power table plays the role of
#   p1_28/p2_14/p4_7/p7_4/p14_2.""",
"""# n = 29 structure (K2802/K2814 machine prediction; p(29) = 4565,
# rest side 4564 terms, 210 groups):
#   new letter EJ (position 29, degree-29 poly in b), first alive:
#   EI'(c0) (EI deg 28 -- the EIGHTH two-char letter derivative),
#   EH''(c0) (EH deg 27 -- the 5th two-char letter with a 2nd
#   derivative), EG3rd(c0) (EG deg 26), EF4th(c0) (EF deg 25),
#   EE5th(c0) (EE deg 24), ED6th(c0) (ED deg 23), EC7th(c0) (EC deg
#   22), EB8th(c0) (EB deg 21), EA9th(c0) (EA deg 20 -- the FIRST
#   two-char letter with a NINTH derivative), E10th(c0), J11th(c0),
#   Z12th(c0), Y13th(c0), X14th(c0) -- X deg 15: pre-top #3, the
#   TRUE TOP X15th is first alive at n=30=2p (K2802 general law 5th
#   verification point).
#   W14th(c0) SECOND appearance (1 item: (1^13,2) -- partitions of 15
#   into exactly 14 parts).  V13th(c0) FOURTH appearance (3 items:
#   (1^12,4),(1^11,2,3),(1^10,2^3) -- partitions of 16 into exactly 13
#   parts).  U12th(c0) SIXTH appearance (7 items: (1^11,6),(1^10,2,5),
#   (1^10,3,4),(1^9,2,2,4),(1^9,2,3,3),(1^8,2,2,2,3),(1^7,2^4)).
#   T11th(c0) EIGHTH appearance (15 items), S10th(c0) TENTH appearance
#   (30), R9th(c0) TWELFTH appearance (54), Q8th(c0) FOURTEENTH
#   appearance (89) -- the 0650z hand checklist said 56/101 (p(11)/
#   p(13) shortcuts that ignore the at-most-r cap) and the machine
#   corrected it; P8th = 0 and N7th = 0 identically (never appear:
#   r <= min(p, n-p) caps at p = deg).
#   Survival table (rest side, machine count): 4564 terms + G'd28 =
#   4565 = p(29).  29 prime -> the DP power table plays the role of
#   p1_29 only.""")

# ---- 2. NMAX / LSEQ ----
rep("""NMAX = 28
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE', 'EF', 'EG',
        'EH', 'EI']""",
"""NMAX = 29
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE', 'EF', 'EG',
        'EH', 'EI', 'EJ']""")

# ---- 3. PUB n=28 block (mechanically extracted) ----
rep("""    'X12th(c0)': '-1625.144155623309413926153239288414615291236233935',
    'W13th(c0)': '70.769521915909992683848625378730763156274367689373',
}""",
"""    'X12th(c0)': '-1625.144155623309413926153239288414615291236233935',
    'W13th(c0)': '70.769521915909992683848625378730763156274367689373',
    # NEW (n=28): the 16 K2814 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e28-values.txt at 48 decimals
    # (no hand transcription).
""" + PUB_BLOCK + "\n}")

# ---- 4. MINE extension ----
rep("""    **{f'E{k}': E[k] for k in range(4, 29)},""",
"""    **{f'E{k}': E[k] for k in range(4, 30)},""")
rep("""    'W14th(c0)': LETDER[14][14],
}""",
"""    'W14th(c0)': LETDER[14][14],
    'EJ(c0)': LETVAL[29], "EI'(c0)": LETDER[28][1],
    "EH''(c0)": LETDER[27][2], 'EG3rd(c0)': LETDER[26][3],
    'EF4th(c0)': LETDER[25][4], 'EE5th(c0)': LETDER[24][5],
    'ED6th(c0)': LETDER[23][6], 'EC7th(c0)': LETDER[22][7],
    'EB8th(c0)': LETDER[21][8], 'EA9th(c0)': LETDER[20][9],
    'E10th(c0)': LETDER[19][10], 'J11th(c0)': LETDER[18][11],
    'Z12th(c0)': LETDER[17][12], 'Y13th(c0)': LETDER[16][13],
    'X14th(c0)': LETDER[15][14],
}""")

# ---- 5. main() section (1) ----
rep("""    # (1) two-path letters G..EI (poly path vs Decimal-value DP path)
    # Threshold model: the poly path evaluates a degree-28 polynomial in b
    # whose coefficients carry ~1e-58 truncation noise; at |b| != |b0| the
    # top-degree monomials amplify that noise by (|b|/|b0|)^27.  At amp = 1
    # the accumulated per-coefficient noise of the top letter is observed
    # ~1.2e-56 at EI (the e27 kit measured 6.6e-57 at EH: ~x1.9/order), so
    # the threshold carries a x4 headroom over TOL at amp = 1 -- still a
    # real wall (a genuine coefficient bug shows up at >>> 1e-55).
    P("(1) polynomial path vs Decimal-value DP path (G..EI at b0, b0+-1):")""",
"""    # (1) two-path letters G..EJ (poly path vs Decimal-value DP path)
    # Threshold model: the poly path evaluates a degree-29 polynomial in b
    # whose coefficients carry ~1e-58 truncation noise; at |b| != |b0| the
    # top-degree monomials amplify that noise by (|b|/|b0|)^28.  At amp = 1
    # the accumulated per-coefficient noise of the top letter is observed
    # ~1.2e-56 at EI / predicted ~2.3e-56 at EJ (the ~x1.9/order law; the
    # e27 kit measured 6.6e-57 at EH), so the threshold carries a x8
    # headroom over TOL at amp = 1 -- still a real wall (a genuine
    # coefficient bug shows up at >>> 1e-55).
    P("(1) polynomial path vs Decimal-value DP path (G..EJ at b0, b0+-1):")""")
rep("""        amp = max(ONE, (abs(b) / abs(B0)) ** 28)""",
"""        amp = max(ONE, (abs(b) / abs(B0)) ** 29)""")
rep("""        thr = TOL * amp * 4""",
"""        thr = TOL * amp * 8""")

# ---- 6. section (2) ----
rep("""    P("(2) closed-form ladder (n = 2..28, NMAX=28 extension of K2812):")""",
"""    P("(2) closed-form ladder (n = 2..29, NMAX=29 extension of K2814):")""")
rep("""    for k in range(4, 29):
        P(f"    e{k}{' ' if k < 10 else ''}  = {str(E[k])[:55]}")""",
"""    for k in range(4, 30):
        P(f"    e{k}{' ' if k < 10 else ''}  = {str(E[k])[:55]}")""")

# ---- 7. section (3) ----
rep("""    P("(3) regression vs K2764..K2812 published values (48-50-digit prefix):")""",
"""    P("(3) regression vs K2764..K2814 published values (48-50-digit prefix):")""")
rep("""      "  (e28 itself is NEW: no published target)")""",
"""      "  (e29 itself is NEW: no published target)")""")

# ---- 8. section (4): D-form check vs n=28 ----
rep("""    cands = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'dform-e27-final.txt'),
             '/home/user/work/e28kit/dform-e27-final.txt']
    pubpath = next((p for p in cands if os.path.exists(p)), None)
    assert pubpath, 'dform-e27-final.txt not found'
    P("(4) n=27 equation display vs published D-form (dform-e27-final.txt):")
    pub = open(pubpath).read().rstrip('\\n')
    mine27 = gen_dform_unicode(27)
    nlines_pub = len(pub.split('\\n'))
    nlines_mine = len(mine27.split('\\n'))
    exact = pub == mine27""",
"""    cands = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'dform-e28-final.txt'),
             '/home/user/work/e29kit/dform-e28-final.txt']
    pubpath = next((p for p in cands if os.path.exists(p)), None)
    assert pubpath, 'dform-e28-final.txt not found'
    P("(4) n=28 equation display vs published D-form (dform-e28-final.txt):")
    pub = open(pubpath).read().rstrip('\\n')
    mine28 = gen_dform_unicode(28)
    nlines_pub = len(pub.split('\\n'))
    nlines_mine = len(mine28.split('\\n'))
    exact = pub == mine28""")
rep("""        pl, ml = pub.split('\\n'), mine27.split('\\n')""",
"""        pl, ml = pub.split('\\n'), mine28.split('\\n')""")
rep("""    P(f"    n=27 D-form token-exact match: {'PASS' if exact else 'FAIL'}")""",
"""    P(f"    n=28 D-form token-exact match: {'PASS' if exact else 'FAIL'}")""")

# ---- 9. section (5): n=29 survival table ----
rep("""    # (5) n=28 equation structure
    P("(5) n=28 equation structure (survival table):")
    g28 = eq_groups(28)
    counts = {}
    nterms = 0
    for p, r, mss in g28:
        counts[p] = counts.get(p, 0) + len(mss)
        nterms += len(mss)
    for p in range(2, 29):
        P(f"    {LSEQ[p]:>2s} (pos {p:>2}): {counts.get(p, 0)}")
    P(f"    rest-side terms = {nterms}; + G'd27 = {nterms + 1}"
      "  (p(28) = 3718, machine-confirmed by the K2810/K2812"
      " independent partition DP)")""",
"""    # (5) n=29 equation structure
    P("(5) n=29 equation structure (survival table):")
    g29 = eq_groups(29)
    counts = {}
    nterms = 0
    for p, r, mss in g29:
        counts[p] = counts.get(p, 0) + len(mss)
        nterms += len(mss)
    for p in range(2, 30):
        P(f"    {LSEQ[p]:>2s} (pos {p:>2}): {counts.get(p, 0)}")
    P(f"    rest-side terms = {nterms}; + G'd28 = {nterms + 1}"
      "  (p(29) = 4565, machine-confirmed by the K2810/K2812/K2814"
      " independent partition DP)")""")

rep("""    cnt_ok = True
    for p, r, mss in g28:
        want = p_exact(28 - p, r) if not (p == 28 and r == 0) else 1
        if len(mss) != want:
            cnt_ok = False
            P(f"    COUNT FAIL pos {p} r {r}: {len(mss)} vs {want}")
    P(f"    per-group counts vs independent partition DP"
      f" ({len(g28)} groups): {'PASS' if cnt_ok else 'FAIL'}")
    P(f"    p(28) via independent DP = {p_at_most(28, 28)}"
      f"  (rest {nterms} + G'd27 = {nterms + 1})")""",
"""    cnt_ok = True
    for p, r, mss in g29:
        want = p_exact(29 - p, r) if not (p == 29 and r == 0) else 1
        if len(mss) != want:
            cnt_ok = False
            P(f"    COUNT FAIL pos {p} r {r}: {len(mss)} vs {want}")
    P(f"    per-group counts vs independent partition DP"
      f" ({len(g29)} groups): {'PASS' if cnt_ok else 'FAIL'}")
    P(f"    p(29) via independent DP = {p_at_most(29, 29)}"
      f"  (rest {nterms} + G'd28 = {nterms + 1})")""")

rep("""    # group-level checks vs the K2802/K2812 machine prediction
    # (multisets from the partition math: V13th 3rd time has 2 items,
    # U12th 5th time has 5 items -- the machine is the authority)
    def grp(p, r):
        for pp, rr, mss in g28:
            if pp == p and rr == r:
                return mss
        return None
    checks = []
    checks.append(("EI(c0) new letter (pos 28, r=0)", grp(28, 0) == [()]))
    checks.append(("EH'(c0) first alive: d1 -- the SEVENTH two-char"
                   " letter derivative", grp(27, 1) == [(1,)]))
    checks.append(("EG''(c0) first alive: d1^2/2", grp(26, 2) == [(1, 1)]))
    checks.append(("EF3rd(c0) first alive: d1^3/6", grp(25, 3) == [(1,) * 3]))
    checks.append(("EE4th(c0) first alive: d1^4/24",
                   grp(24, 4) == [(1,) * 4]))
    checks.append(("ED5th(c0) first alive: d1^5/120",
                   grp(23, 5) == [(1,) * 5]))
    checks.append(("EC6th(c0) first alive: d1^6/720",
                   grp(22, 6) == [(1,) * 6]))
    checks.append(("EB7th(c0) first alive: d1^7/5040",
                   grp(21, 7) == [(1,) * 7]))
    checks.append(("EA8th first alive: d1^8/40320 -- the FIRST two-char"
                   " letter with an EIGHTH derivative",
                   grp(20, 8) == [(1,) * 8]))
    checks.append(("E9th first alive: d1^9/362880", grp(19, 9) == [(1,) * 9]))
    checks.append(("J10th first alive: d1^10/3628800",
                   grp(18, 10) == [(1,) * 10]))
    checks.append(("Z11th first alive: d1^11/39916800",
                   grp(17, 11) == [(1,) * 11]))
    checks.append(("Y12th first alive: d1^12/479001600",
                   grp(16, 12) == [(1,) * 12]))
    checks.append(("X13th first alive: d1^13/6227020800",
                   grp(15, 13) == [(1,) * 13]))
    checks.append(("W14th first alive: d1^14/87178291200 -- W deg 14:"
                   " the TRUE TOP W14th FIRST ALIVE at n=28=2p"
                   " (K2802 general law 4th verification point)",
                   grp(14, 14) == [(1,) * 14]))
    checks.append(("V13th THIRD time 2 items: partitions of 15 into 13"
                   " parts (1^12,3),(1^11,2^2)",
                   grp(13, 13) == [(1,) * 12 + (3,),
                                   (1,) * 11 + (2, 2)]))
    checks.append(("U12th FIFTH time 5 items: partitions of 16 into 12"
                   " parts (1^11,5),(1^10,2,4),(1^10,3,3),(1^9,2,2,3),"
                   "(1^8,2^4)",
                   grp(12, 12) == [(1,) * 11 + (5,),
                                   (1,) * 10 + (2, 4),
                                   (1,) * 10 + (3, 3),
                                   (1,) * 9 + (2, 2, 3),
                                   (1,) * 8 + (2, 2, 2, 2)]))
    checks.append(("T11th 7th time 11 items (partitions of 17 into"
                   " exactly 11 parts)", len(grp(11, 11)) == 11))
    checks.append(("S10th 9th time 22 items (partitions of 18 into at"
                   " most 10 parts)", len(grp(10, 10)) == 22))
    checks.append(("R9th 11th time 41 items", len(grp(9, 9)) == 41))
    checks.append(("Q8th 13th time 70 items (partitions of 20 into at"
                   " most 8 parts)", len(grp(8, 8)) == 70))
    checks.append(("P8th/N7th never appear (r <= deg)",
                   grp(7, 8) is None and grp(6, 7) is None))
    checks.append(("total 3717 + 1 = 3718 = p(28)", nterms == 3717))""",
"""    # group-level checks vs the K2802/K2814 machine prediction
    # (multisets from the partition math: V13th 4th time has 3 items,
    # U12th 6th time has 7 items -- the machine is the authority)
    def grp(p, r):
        for pp, rr, mss in g29:
            if pp == p and rr == r:
                return mss
        return None
    checks = []
    checks.append(("EJ(c0) new letter (pos 29, r=0)", grp(29, 0) == [()]))
    checks.append(("EI'(c0) first alive: d1 -- the EIGHTH two-char"
                   " letter derivative", grp(28, 1) == [(1,)]))
    checks.append(("EH''(c0) first alive: d1^2/2", grp(27, 2) == [(1, 1)]))
    checks.append(("EG3rd(c0) first alive: d1^3/6", grp(26, 3) == [(1,) * 3]))
    checks.append(("EF4th(c0) first alive: d1^4/24",
                   grp(25, 4) == [(1,) * 4]))
    checks.append(("EE5th(c0) first alive: d1^5/120",
                   grp(24, 5) == [(1,) * 5]))
    checks.append(("ED6th(c0) first alive: d1^6/720",
                   grp(23, 6) == [(1,) * 6]))
    checks.append(("EC7th(c0) first alive: d1^7/5040",
                   grp(22, 7) == [(1,) * 7]))
    checks.append(("EB8th(c0) first alive: d1^8/40320",
                   grp(21, 8) == [(1,) * 8]))
    checks.append(("EA9th first alive: d1^9/362880 -- the FIRST two-char"
                   " letter with a NINTH derivative",
                   grp(20, 9) == [(1,) * 9]))
    checks.append(("E10th first alive: d1^10/3628800",
                   grp(19, 10) == [(1,) * 10]))
    checks.append(("J11th first alive: d1^11/39916800",
                   grp(18, 11) == [(1,) * 11]))
    checks.append(("Z12th first alive: d1^12/479001600",
                   grp(17, 12) == [(1,) * 12]))
    checks.append(("Y13th first alive: d1^13/6227020800",
                   grp(16, 13) == [(1,) * 13]))
    checks.append(("X14th first alive: d1^14/87178291200 -- X deg 15:"
                   " pre-top #3, the TRUE TOP X15th is first alive at"
                   " n=30=2p (K2802 general law 5th verification point)",
                   grp(15, 14) == [(1,) * 14]))
    checks.append(("W14th SECOND time 1 item: partitions of 15 into"
                   " exactly 14 parts (1^13,2)",
                   grp(14, 14) == [(1,) * 13 + (2,)]))
    checks.append(("V13th FOURTH time 3 items: partitions of 16 into 13"
                   " parts (1^12,4),(1^11,2,3),(1^10,2^3)",
                   grp(13, 13) == [(1,) * 12 + (4,),
                                   (1,) * 11 + (2, 3),
                                   (1,) * 10 + (2, 2, 2)]))
    checks.append(("U12th SIXTH time 7 items: partitions of 17 into 12"
                   " parts (1^11,6),(1^10,2,5),(1^10,3,4),(1^9,2,2,4),"
                   "(1^9,2,3,3),(1^8,2,2,2,3),(1^7,2^4)",
                   grp(12, 12) == [(1,) * 11 + (6,),
                                   (1,) * 10 + (2, 5),
                                   (1,) * 10 + (3, 4),
                                   (1,) * 9 + (2, 2, 4),
                                   (1,) * 9 + (2, 3, 3),
                                   (1,) * 8 + (2, 2, 2, 3),
                                   (1,) * 7 + (2, 2, 2, 2, 2)]))
    checks.append(("T11th 8th time 15 items (partitions of 18 into"
                   " exactly 11 parts)", len(grp(11, 11)) == 15))
    checks.append(("S10th 10th time 30 items (partitions of 19 into at"
                   " most 10 parts)", len(grp(10, 10)) == 30))
    checks.append(("R9th 12th time 54 items (partitions of 20 into"
                   " exactly 9 parts)", len(grp(9, 9)) == 54))
    checks.append(("Q8th 14th time 89 items (partitions of 21 into"
                   " exactly 8 parts)", len(grp(8, 8)) == 89))
    checks.append(("P8th/N7th never appear (r <= deg)",
                   grp(7, 8) is None and grp(6, 7) is None))
    checks.append(("total 4564 + 1 = 4565 = p(29)", nterms == 4564))""")

# ---- 10. section (6) ----
rep("""    for n in (26, 27, 28):""", """    for n in (27, 28, 29):""")

# ---- 11. section (7) ----
rep("""    # (7) new constants of the twenty-eighth order (prec62 in-run;
    #     prec130 in outputs/prec130-e28-values.txt via gen_prec130_e28.py)
    P("(7) new constants of the twenty-eighth order:")
    P(f"    EI(c0)    = {str(LETVAL[28])[:55]}   (new letter, position 28,"
      " degree-28 poly, two-letter naming 9th application)")
    P(f"    EH'(c0)   = {str(LETDER[27][1])[:55]}   (EH deg 27, first alive;"
      " the SEVENTH two-char letter derivative)")
    P(f"    EG''(c0)  = {str(LETDER[26][2])[:55]}   (EG deg 26, first alive;"
      " the 4th two-char letter with a 2nd derivative)")
    P(f"    EF3rd(c0) = {str(LETDER[25][3])[:55]}   (EF deg 25, first alive)")
    P(f"    EE4th(c0) = {str(LETDER[24][4])[:55]}   (EE deg 24, first alive)")
    P(f"    ED5th(c0) = {str(LETDER[23][5])[:55]}   (ED deg 23, first alive)")
    P(f"    EC6th(c0) = {str(LETDER[22][6])[:55]}   (EC deg 22, first alive)")
    P(f"    EB7th(c0) = {str(LETDER[21][7])[:55]}   (EB deg 21, first alive)")
    P(f"    EA8th(c0) = {str(LETDER[20][8])[:55]}   (EA deg 20 -- the FIRST"
      " two-char letter with an EIGHTH derivative)")
    P(f"    E9th(c0)  = {str(LETDER[19][9])[:55]}   (E deg 19)")
    P(f"    J10th(c0) = {str(LETDER[18][10])[:55]}   (J deg 18)")
    P(f"    Z11th(c0) = {str(LETDER[17][11])[:55]}   (Z deg 17)")
    P(f"    Y12th(c0) = {str(LETDER[16][12])[:55]}   (Y deg 16)")
    P(f"    X13th(c0) = {str(LETDER[15][13])[:55]}   (X deg 15)")
    P(f"    W14th(c0) = {str(LETDER[14][14])[:55]}   (W deg 14 -- the TRUE"
      " TOP W14th FIRST ALIVE at n=28=2p, the K2802 general law 4th"
      " verification point; denominator 14! = 87178291200)")
    P("    V13th(c0) 3rd time (2 items: (1^12,3),(1^11,2^2));")
    P("    U12th(c0) 5th time (5 items); T11th(c0) 7th / S10th(c0) 9th")
    P("    appearance (constants already computed at n=23..n=27);")
    P("    R9th(c0) 11th / Q8th(c0) 13th appearance (constants recomputed")
    P("    fresh here); P8th = 0 and N7th = 0 identically (never appear:")
    P("    r <= min(p, n-p)).")""",
"""    # (7) new constants of the twenty-ninth order (prec62 in-run;
    #     prec130 in outputs/prec130-e29-values.txt via gen_prec130_e29.py)
    P("(7) new constants of the twenty-ninth order:")
    P(f"    EJ(c0)    = {str(LETVAL[29])[:55]}   (new letter, position 29,"
      " degree-29 poly, two-letter naming 10th application)")
    P(f"    EI'(c0)   = {str(LETDER[28][1])[:55]}   (EI deg 28, first alive;"
      " the EIGHTH two-char letter derivative)")
    P(f"    EH''(c0)  = {str(LETDER[27][2])[:55]}   (EH deg 27, first alive;"
      " the 5th two-char letter with a 2nd derivative)")
    P(f"    EG3rd(c0) = {str(LETDER[26][3])[:55]}   (EG deg 26, first alive)")
    P(f"    EF4th(c0) = {str(LETDER[25][4])[:55]}   (EF deg 25, first alive)")
    P(f"    EE5th(c0) = {str(LETDER[24][5])[:55]}   (EE deg 24, first alive)")
    P(f"    ED6th(c0) = {str(LETDER[23][6])[:55]}   (ED deg 23, first alive)")
    P(f"    EC7th(c0) = {str(LETDER[22][7])[:55]}   (EC deg 22, first alive)")
    P(f"    EB8th(c0) = {str(LETDER[21][8])[:55]}   (EB deg 21, first alive)")
    P(f"    EA9th(c0) = {str(LETDER[20][9])[:55]}   (EA deg 20 -- the FIRST"
      " two-char letter with a NINTH derivative)")
    P(f"    E10th(c0) = {str(LETDER[19][10])[:55]}   (E deg 19)")
    P(f"    J11th(c0) = {str(LETDER[18][11])[:55]}   (J deg 18)")
    P(f"    Z12th(c0) = {str(LETDER[17][12])[:55]}   (Z deg 17)")
    P(f"    Y13th(c0) = {str(LETDER[16][13])[:55]}   (Y deg 16)")
    P(f"    X14th(c0) = {str(LETDER[15][14])[:55]}   (X deg 15 -- pre-top"
      " #3; the TRUE TOP X15th is first alive at n=30=2p, the K2802"
      " general law 5th verification point)")
    P("    W14th(c0) 2nd time (1 item: (1^13,2)); V13th(c0) 4th time")
    P("    (3 items); U12th(c0) 6th time (7 items); T11th(c0) 8th /")
    P("    S10th(c0) 10th appearance (constants already computed at")
    P("    n=24..n=28); R9th(c0) 12th / Q8th(c0) 14th appearance")
    P("    (constants recomputed fresh here); P8th = 0 and N7th = 0")
    P("    identically (never appear: r <= min(p, n-p)).")""")

# ---- 12. section (8) ----
rep("""    for n in (28, 29):""", """    for n in (29, 30):""")

# ---- 13. section (9) ----
rep("""    # (9) Newton e27_j/e28_j/e29_j at prec62 (informational; the real
    # extraction is dbg_eq28.py at prec130 with Richardson).
    # sub carries the series only through e27/j^25, so that
    # e28_j = (gj - sub)*j^26 = e28 + e29/j + e30/j^2 + ...""",
"""    # (9) Newton e28_j/e29_j/e30_j at prec62 (informational; the real
    # extraction is dbg_eq29.py at prec130 with Richardson).
    # sub carries the series only through e28/j^26, so that
    # e29_j = (gj - sub)*j^27 = e29 + e30/j + e31/j^2 + ...""")
rep("""    P("(9) Newton crossings at prec62 (informational; noise model"
      " 1.9e-49*(j/1e4)^2*j^(n-2)):")
    e27j100 = None
    for j in (10 ** 2, 10 ** 3, 10 ** 4):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        sub = GAMMA + DELTA / j
        for k in range(4, 27):
            sub += E[k] / j ** (k - 2)
        e27j = (gj - sub) * j ** 25
        e28j = (gj - sub - E[27] / j ** 25) * j ** 26
        e29j = (gj - sub - E[27] / j ** 25 - E[28] / j ** 26) * j ** 27
        if j == 10 ** 2:
            e27j100 = e27j
        nz = D('1.9e-49') * (D(j) / D(10) ** 4) ** 2
        P(f"    j={j:>11}: e27_j = {float(e27j):+.4f}"
          f"  e28_j = {float(e28j):+.2f}  e29_j = {float(e29j):+.2e}"
          f"   (noise bound ~{float(nz * j ** 25):.1e}"
          f" / ~{float(nz * j ** 26):.1e} / ~{float(nz * j ** 27):.1e})")
    P(f"    closed forms: e27 = {float(E[27]):+.4f}  e28 = {float(E[28]):+.2f}")
    dev100 = e27j100 - E[27] - E[28] / D(100)
    P(f"    (j=1e2 row is the only clean one: e27_j(100) - e27 - e28/100 ="
      f" {float(dev100):+.4f}")
    P("     = e29/10^4 exactly; from j>=1e3 the Newton route is"
      " noise-limited -- confirming the (j/1e4)^2 scaling)")
    P(f"    first e29 estimate from the clean j=1e2 row: e29 ~"
      f" {float(dev100 * D(10) ** 4):+.3e}")""",
"""    P("(9) Newton crossings at prec62 (informational; noise model"
      " 1.9e-49*(j/1e4)^2*j^(n-2)):")
    e28j100 = None
    for j in (10 ** 2, 10 ** 3, 10 ** 4):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        sub = GAMMA + DELTA / j
        for k in range(4, 28):
            sub += E[k] / j ** (k - 2)
        e28j = (gj - sub) * j ** 26
        e29j = (gj - sub - E[28] / j ** 26) * j ** 27
        e30j = (gj - sub - E[28] / j ** 26 - E[29] / j ** 27) * j ** 28
        if j == 10 ** 2:
            e28j100 = e28j
        nz = D('1.9e-49') * (D(j) / D(10) ** 4) ** 2
        P(f"    j={j:>11}: e28_j = {float(e28j):+.4f}"
          f"  e29_j = {float(e29j):+.2f}  e30_j = {float(e30j):+.2e}"
          f"   (noise bound ~{float(nz * j ** 26):.1e}"
          f" / ~{float(nz * j ** 27):.1e} / ~{float(nz * j ** 28):.1e})")
    P(f"    closed forms: e28 = {float(E[28]):+.4f}  e29 = {float(E[29]):+.2f}")
    dev100 = e28j100 - E[28] - E[29] / D(100)
    P(f"    (j=1e2 row is the only clean one: e28_j(100) - e28 - e29/100 ="
      f" {float(dev100):+.4f}")
    P("     = e30/10^4 exactly; from j>=1e3 the Newton route is"
      " noise-limited -- confirming the (j/1e4)^2 scaling)")
    P(f"    first e30 estimate from the clean j=1e2 row: e30 ~"
      f" {float(dev100 * D(10) ** 4):+.3e}")""")

# ---- 14. section (10) ----
rep("""    # (10) e28 cross-checks vs the dbg_eq27 estimates + drift + the
    #      K2791 relation CLOSED AT n=27
    P("(10) e28 cross-checks (dbg_eq27 triple + K2791 relation):")
    P(f"    closed form e28 = {str(E[28])[:55]}")
    P(f"    vs K2812 dbg_eq27 H'-route Richardson +26973582.20: diff ="
      f" {float(E[28] - D('26973582.20')):+.2f}"
      "  (the H'-route Richardson C27 carries C27''*1e-7/|G'| ~ units"
      " of truncation; the closed form is the sharp side)")
    P(f"    vs K2812 dbg_eq27 Newton Richardson +26973600.86: diff ="
      f" {float(E[28] - D('26973600.86')):+.2f}"
      "  (both prec130 estimates carry e30*1e-7-class truncation; the"
      " K2812 triple |diff| 18.66 is now resolved by the closed form)")
    P(f"    vs K2812 Newton raw e28_j(1e4) +26967868.71: diff ="
      f" {float(E[28] - D('26967868.71')):+.2f}"
      "  = e29/1e4: the raw-deviation law closed (e29 first estimate)")
    P(f"    vs K2812 drift law e27*(-2.125778) ~ +2.6974e7: diff ="
      f" {float(E[28] - D('2.6974e7')):+.2e}  (order-of-magnitude"
      " agreement)")
    r2728 = E[28] / E[27]
    P(f"    ratio e28/e27 = {float(r2728):+.6f}"
      "  (e24/e23 -2.105039, e25/e24 -2.110835, e26/e25 -2.116193,"
      " e27/e26 -2.121161)")
    P(f"    ratio drift: -0.0046 -> {float(r2728 + D('2.121161')):+.4f}"
      " (new)  (drift law ~ x0.89/step predicted ~ -0.0045: the"
      " order-27 decay -0.0046 is ON the law; the order-25 stall"
      " stays one-off, K2806/K2808/K2810/K2812 next-task)")
    # K2791 relation CLOSED AT n=27: with e28 now in closed form,
    # C27 = G'e28 + H'(c0)*e27 must reproduce the K2812 Richardson
    # extraction -3399955.222734.
    Hc0 = LETDER[2][1]
    C27_closed = Gp * E[28] + Hc0 * E[27]
    C27_R = D('-3399955.222734')
    dC27 = abs(C27_closed - C27_R)
    P(f"    K2791 relation at n=27 CLOSED: C27 = G'e28 + H'(c0)*e27")
    P(f"      = {float(C27_closed):+.6f}  vs K2812 Richardson"
      f" {float(C27_R):+.6f}  |diff| = {float(dC27):.2f}  -> "
      f"{'PASS' if dC27 < D('500.0') else 'FAIL'}"
      " (the Richardson extraction carries C27''*1e-7-class"
      " truncation)")
    P(f"      [H'(c0) = {str(Hc0)[:24]}...; C_n ~ -3.5 G' e_n (K2789):"
      f" -3.5*G'*e27 = {float(D('-3.5') * Gp * E[27]):+.1f} vs C27"
      " -- the 2.8-percent law continues]")""",
"""    # (10) e29 cross-checks vs the dbg_eq28 estimates + drift + the
    #      K2791 relation CLOSED AT n=28
    P("(10) e29 cross-checks (dbg_eq28 triple + K2791 relation):")
    P(f"    closed form e29 = {str(E[29])[:55]}")
    P(f"    vs K2814 dbg_eq28 H'-route Richardson -57455983.02: diff ="
      f" {float(E[29] - D('-57455983.02')):+.2f}"
      "  (the H'-route Richardson C28 carries C28''*1e-7/|G'| ~ units"
      " of truncation; the closed form is the sharp side)")
    P(f"    vs K2814 dbg_eq28 Newton Richardson -57456022.79: diff ="
      f" {float(E[29] - D('-57456022.79')):+.2f}"
      "  (both prec130 estimates carry e31*1e-7-class truncation; the"
      " K2814 triple |diff| 39.77 is now resolved by the closed form)")
    P(f"    vs K2814 Newton raw e29_j(1e4) -57443789.84: diff ="
      f" {float(E[29] - D('-57443789.84')):+.2f}"
      "  = e30/1e4: the raw-deviation law closed (e30 first estimate)")
    P(f"    vs K2814 drift law e28*(-2.130083) ~ -5.7456e7: diff ="
      f" {float(E[29] - D('-5.7456e7')):+.2e}  (order-of-magnitude"
      " agreement)")
    r2829 = E[29] / E[28]
    P(f"    ratio e29/e28 = {float(r2829):+.6f}"
      "  (e25/e24 -2.110835, e26/e25 -2.116193, e27/e26 -2.121161,"
      " e28/e27 -2.125779)")
    P(f"    ratio drift: -0.0043 -> {float(r2829 + D('2.125779')):+.4f}"
      " (new)  (drift law ~ x0.89/step predicted ~ -0.0041: the"
      " order-28 decay -0.0043 is ON the law; the order-25 stall"
      " stays one-off, K2806/K2808/K2810/K2812/K2814 next-task)")
    # K2791 relation CLOSED AT n=28: with e29 now in closed form,
    # C28 = G'e29 + H'(c0)*e28 must reproduce the K2814 Richardson
    # extraction +7236191.959743.
    Hc0 = LETDER[2][1]
    C28_closed = Gp * E[29] + Hc0 * E[28]
    C28_R = D('7236191.959743')
    dC28 = abs(C28_closed - C28_R)
    P(f"    K2791 relation at n=28 CLOSED: C28 = G'e29 + H'(c0)*e28")
    P(f"      = {float(C28_closed):+.6f}  vs K2814 Richardson"
      f" {float(C28_R):+.6f}  |diff| = {float(dC28):.2f}  -> "
      f"{'PASS' if dC28 < D('500.0') else 'FAIL'}"
      " (the Richardson extraction carries C28''*1e-7-class"
      " truncation)")
    P(f"      [H'(c0) = {str(Hc0)[:24]}...; C_n ~ -3.5 G' e_n (K2789):"
      f" -3.5*G'*e28 = {float(D('-3.5') * Gp * E[28]):+.1f} vs C28"
      " -- the 3.0-percent law continues]")""")

# ---- 15. SUMMARY ----
rep("""    P(f"SUMMARY: e28 = {str(E[28])[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d27/j^27 + O(j^-28),")
    P(f"  d27 = -e28 = {float(-E[28]):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + ... + e27/j^25 + e28/j^26"
      " + O(j^-27)  [PROVED-level derivation, NMAX=28 extension of the"
      " K2812 independent reimplementation, 60-digit]")""",
"""    P(f"SUMMARY: e29 = {str(E[29])[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d28/j^28 + O(j^-29),")
    P(f"  d28 = -e29 = {float(-E[29]):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + ... + e28/j^26 + e29/j^27"
      " + O(j^-28)  [PROVED-level derivation, NMAX=29 extension of the"
      " K2814 independent reimplementation, 60-digit]")""")

open('/home/user/work/e29kit/e29twentyninth.py', 'w').write(src)
print("e29twentyninth.py written, len", len(src))
