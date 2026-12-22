# Build e33thirtythird.py from e32thirtysecond.py (NMAX=33 extension).
# The OLD side of every rep is MECHANICALLY extracted from build_e32.py
# (ast.literal_eval of each rep()'s new argument, so old33 == new32
# byte-exact -- no hand transcription); the NEW side is authored for
# n = 33, with the group-multiset lists (W14th/V13th/U12th) generated
# by the local partition DP (the machine is the authority).  The 18
# K2822 published n=32 constants are extracted MECHANICALLY from
# outputs/prec130-e32-values.txt at 48 decimals.
import ast
import os

_HERE = os.path.dirname(os.path.abspath(__file__))


def _cands(*names):
    for n in names:
        p = os.path.join(_HERE, *n) if isinstance(n, tuple) else \
            os.path.join(_HERE, n)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(names)


SRC_PATH = _cands('e32thirtysecond.py',
                  ('..', 'e32kit', 'e32thirtysecond.py'))
B32_PATH = _cands('build_e32.py')
PRECE32_PATH = _cands(('outputs', 'prec130-e32-values.txt'),
                      'prec130-e32-values.txt')
src = open(SRC_PATH).read()

# ---- mechanical extraction of the n=32 published block ----
PUBV = {}
for _line in open(PRECE32_PATH):
    _line = _line.strip()
    if not _line or '=' not in _line:
        continue
    _k, _v = [x.strip() for x in _line.split('=', 1)]
    PUBV[_k] = _v

KEYMAP = [
    ('e32', 'E32'),
    ('EM(c0)', 'EM(c0)'),
    ("EL'(c0)", "EL'(c0)"),
    ("EK''(c0)", "EK''(c0)"),
    ('EJ3rd(c0)', 'EJ3rd(c0)'),
    ('EI4th(c0)', 'EI4th(c0)'),
    ('EH5th(c0)', 'EH5th(c0)'),
    ('EG6th(c0)', 'EG6th(c0)'),
    ('EF7th(c0)', 'EF7th(c0)'),
    ('EE8th(c0)', 'EE8th(c0)'),
    ('ED9th(c0)', 'ED9th(c0)'),
    ('EC10th(c0)', 'EC10th(c0)'),
    ('EB11th(c0)', 'EB11th(c0)'),
    ('EA12th(c0)', 'EA12th(c0)'),
    ('E13th(c0)', 'E13th(c0)'),
    ('J14th(c0)', 'J14th(c0)'),
    ('Z15th(c0)', 'Z15th(c0)'),
    ('Y16th(c0)', 'Y16th(c0)'),
]
assert len(KEYMAP) == 18
pub_lines = []
for fkey, pkey in KEYMAP:
    v = PUBV[fkey]
    point = v.index('.')
    assert len(v) >= point + 1 + 48, (fkey, len(v))
    kq = f'"{pkey}"' if "'" in pkey else f"'{pkey}'"
    pub_lines.append(f"    {kq}: '{v[:point + 1 + 48]}',")
PUB_BLOCK32 = '\n'.join(pub_lines)

# ---- the n=31 published block (needed to reconstruct build_e32.py's
#      rep #6 new side, which concatenates the PUB_BLOCK variable) ----
E31V_PATH = _cands('prec130-e31-values.txt',
                   ('outputs', 'prec130-e31-values.txt'))
PUBV31 = {}
for _line in open(E31V_PATH):
    _line = _line.strip()
    if not _line or '=' not in _line:
        continue
    _k, _v = [x.strip() for x in _line.split('=', 1)]
    PUBV31[_k] = _v
KEYMAP31 = [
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
assert len(KEYMAP31) == 17
pl31 = []
for fkey, pkey in KEYMAP31:
    v = PUBV31[fkey]
    point = v.index('.')
    assert len(v) >= point + 1 + 48, (fkey, len(v))
    kq = f'"{pkey}"' if "'" in pkey else f"'{pkey}'"
    pl31.append(f"    {kq}: '{v[:point + 1 + 48]}',")
PUB_BLOCK31 = '\n'.join(pl31)


# ---- local partition DP (the machine is the authority) ----
def multisets(n, m):
    out = []

    def rec(start, remaining, parts):
        if len(parts) == m - 1:
            if remaining >= start:
                out.append(tuple(parts) + (remaining,))
            return
        hi = remaining // (m - len(parts))
        for p in range(start, hi + 1):
            rec(p, remaining - p, parts + [p])
    rec(1, n, [])
    return out


def eq_groups(n):
    out = []
    for p in range(2, n + 1):
        if p == n:
            out.append((p, 0, [()]))
        else:
            for r in range(1, min(p, n - p) + 1):
                out.append((p, r, multisets(n - p, r)))
    return out


G33 = eq_groups(33)


def grp33(p, r):
    for pp, rr, mss in G33:
        if pp == p and rr == r:
            return mss
    return None


def comp(ms):
    """(1,1,1,2,2,5) -> '1^3,2^2,5' (the kit's compressed notation)."""
    parts = []
    run_v = None
    run_n = 0
    for v in ms:
        if v == run_v:
            run_n += 1
        else:
            if run_v is not None:
                parts.append(f'{run_v}^{run_n}' if run_n > 1
                             else f'{run_v}')
            run_v, run_n = v, 1
    if run_v is not None:
        parts.append(f'{run_v}^{run_n}' if run_n > 1 else f'{run_v}')
    return ','.join(parts)


def comlist(mss):
    return ','.join('(' + comp(ms) + ')' for ms in mss)


def tex(ms):
    """(1,)*13+(5,) -> '(1,) * 13 + (5,)'"""
    n1 = 0
    rest = []
    for v in ms:
        if v == 1:
            n1 += 1
        else:
            rest.append(v)
    if n1 == 0:
        return ('(' + ', '.join(str(v) for v in rest)
                + (',' if len(rest) == 1 else '') + ')')
    ones_s = f'(1,) * {n1}' if n1 > 1 else '(1,)'
    if not rest:
        return ones_s
    return (ones_s + ' + (' + ', '.join(str(v) for v in rest)
            + (',' if len(rest) == 1 else '') + ')')


def lstex(mss, indent, per_line=None):
    """Render 'grp(p, r) == [...]' with kit-style wrapped tuple list."""
    exprs = [tex(ms) for ms in mss]
    # wrap: first line prefix given by caller; continuation aligned
    lines = []
    cur = ''
    for i, e in enumerate(exprs):
        cand = (cur + e) if cur else e
        if i < len(exprs) - 1:
            cand = cand + ','
        if len(cand) + indent > 78 and cur:
            lines.append(cur)
            cur = e + (',' if i < len(exprs) - 1 else '')
        else:
            cur = cand
    if cur:
        lines.append(cur)
    return '[' + ('\n' + ' ' * indent).join(lines) + ']'


def wrap_words(text, width=72):
    """Greedy wrap; prose breaks carry the space to the next chunk
    (kit style), multiset-list items break with no separator."""
    tokens = []
    for i, w in enumerate(text.split(' ')):
        if '(' in w and w.count('),') > 0 and len(w) > width:
            pieces = w.split('),')
            for j, piece in enumerate(pieces):
                if j < len(pieces) - 1:
                    piece = piece + '),'
                tokens.append((piece, ' ' if j == 0 and i > 0 else ''))
        else:
            tokens.append((w, ' ' if i > 0 else ''))
    lines = []
    cur = ''
    for piece, sep in tokens:
        cand = (cur + sep + piece) if cur else piece
        if len(cand) > width and cur:
            lines.append(cur)
            cur = (sep + piece) if sep else piece
        else:
            cur = cand
    if cur:
        lines.append(cur)
    return lines


def check_stmt(label, expr):
    """Render one checks.append(...) statement in the kit style."""
    lines = wrap_words(label)
    out = []
    out.append('    checks.append(("' + lines[0] + '"')
    for ln in lines[1:]:
        out.append('                   "' + ln + '"')
    out[-1] += ','
    if '\n' in expr:
        first, rest = expr.split('\n', 1)
        out.append('                   ' + first)
        out.append(rest + '))')
    else:
        out.append('                   ' + expr + '))')
    return '\n'.join(out)


def grp_expr(p, r):
    mss = grp33(p, r)
    assert mss is not None, (p, r)
    head = f'grp({p}, {r}) == '
    indent = 19 + len(head)
    return head + lstex(mss, indent)


# ---- 0. extract build_e32.py's 28 rep pairs (old33 = new32) ----
def _ev(node, env):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return _ev(node.left, env) + _ev(node.right, env)
    if isinstance(node, ast.Name):
        return env[node.id]
    raise TypeError(ast.dump(node))


B32 = open(B32_PATH).read()
tree = ast.parse(B32)
pairs = []
for node in tree.body:
    if (isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)
            and getattr(node.value.func, 'id', '') == 'rep'):
        call = node.value
        assert len(call.args) == 2
        old = ast.literal_eval(call.args[0])
        new = _ev(call.args[1], {'PUB_BLOCK': PUB_BLOCK31})
        pairs.append((old, new))
assert len(pairs) == 28, len(pairs)
# signatures: the NEW side of build_e32's reps is our OLD side
assert pairs[0][1].startswith('# e32thirtysecond.py'), pairs[0][1][:40]
assert pairs[1][1] == ('# PUBLISHED n=31 D-form (dform-e31-final.txt,'
                      ' K2820 kit, byte-exact')
assert 'NMAX = 32' in pairs[4][1]
assert pairs[5][1].endswith('}')
assert 'EM(c0)\': LETVAL[32]' in pairs[7][1]
assert 'SUMMARY: e32 = ' in pairs[27][1]


def rep(old, new, count=1):
    global src
    n = src.count(old)
    assert n == count, f"count {n} != {count} for {old[:70]!r}"
    src = src.replace(old, new)


OLD = [p[1] for p in pairs]

# ---- 1..28: the authored NEW sides ----
NEW = [None] * 28

# 1. header
NEW[0] = """# e33thirtythird.py - closed form of the thirty-third-order crossing
#   constant e33 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d32/j^32 + O(j^-33),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e32/j^30 + e33/j^31 + O(j^-32)
# (K2822 next-task; observations: e33 ~= -1.203929e9 DUAL-ROUTE agreement
#  ((i) Newton noise-free multi-j 4-fit -1203928713.74,
#   (ii) H'-route Cfit4 (C32 - H' e32)/G' = -1203928713.38), both
#  published in the K2822 kit (0950z); |diff| 0.36 at the same stage
#  as the K2820 e32 triple 389.61 -- the small-j multi-fit method
#  (j <= 5e3) restored the cross-route closure).
#
# FRESH EXTENSION OF THE K2802/K2804/K2806/K2808/K2810/K2812/K2814/
# K2816/K2818/K2820/K2822 INDEPENDENT REIMPLEMENTATION (not a textual
# extension of e32thirtysecond.py): the kit lineage is parameterized by
# NMAX/LSEQ, so the whole ladder n = 1..33 (gamma, delta, e4..e33) is
# rebuilt by setting NMAX = 33 and appending the new letter EN
# (position 33, degree-33 poly in b; TWO-LETTER naming convention,
# FOURTEENTH application).
# Base"""

# 2. published D-form pointer
NEW[1] = ("# PUBLISHED n=32 D-form (dform-e32-final.txt, K2822 kit,"
          " byte-exact")

# 3. (a) full-ladder regression count
NEW[2] = """#   (a) full-ladder regression: 224 published constants (K2764..K2822,
#       incl. e32 and the 17 n=32 constants, 48-50-digit prefixes);"""

# 4. wall list (b)..(g)
NEW[3] = """#   (b) n=32 equation display == published D-form (exact);
#   (c) route (b): ordered-tuple Decimal convolution of the d-array
#       re-derives sum C_p = G' e_n (n = 31, 32, 33);
#   (d) two-path letters: polynomial path vs Decimal-value DP path
#       (G..EN at b0, b0 +- 1);
#   (e) semi-numeric: tLoX residuals R33/R34 (noise law),
#       Newton e32_j/e33_j/e34_j;
#   (f) cross-checks vs the 2 independent e33 estimates (the K2822
#       DUAL ROUTE: Newton 4-fit vs H'-route Cfit4) + drift law + the
#       K2791 relation CLOSED AT n=32 (C32 = G'e33 + H'e32 vs the
#       K2822 Cfit4 extraction +151203089.51);
#   (g) determinism (run twice, byte-identical).
# dbg_a33.py adds the float64 truncated-series wall; dbg_eq33.py adds
# the prec130 rest-method/Richardson/C33/H'-route walls; dbg_dform33.py
# adds the third wall (Unicode roundtrip) and generates
# dform-e33-final.txt."""

# 5. NMAX / LSEQ
NEW[4] = """NMAX = 33
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE', 'EF', 'EG',
        'EH', 'EI', 'EJ', 'EK', 'EL', 'EM', 'EN']"""

# 6. PUB n=32 block (mechanically extracted)
NEW[5] = (OLD[5][:-len('}')]
          + """    # NEW (n=32): the 18 K2822 published prec130 values, extracted
    # MECHANICALLY from outputs/prec130-e32-values.txt at 48 decimals
    # (no hand transcription).
""" + PUB_BLOCK32 + "\n}")

# 7. MINE ladder range
NEW[6] = "    **{f'E{k}': E[k] for k in range(4, 34)},"

# 8. MINE dict tail
NEW[7] = """    'Z14th(c0)': LETDER[17][14], 'Y15th(c0)': LETDER[16][15],
    'EM(c0)': LETVAL[32], "EL'(c0)": LETDER[31][1],
    "EK''(c0)": LETDER[30][2], 'EJ3rd(c0)': LETDER[29][3],
    'EI4th(c0)': LETDER[28][4], 'EH5th(c0)': LETDER[27][5],
    'EG6th(c0)': LETDER[26][6], 'EF7th(c0)': LETDER[25][7],
    'EE8th(c0)': LETDER[24][8], 'ED9th(c0)': LETDER[23][9],
    'EC10th(c0)': LETDER[22][10], 'EB11th(c0)': LETDER[21][11],
    'EA12th(c0)': LETDER[20][12], 'E13th(c0)': LETDER[19][13],
    'J14th(c0)': LETDER[18][14], 'Z15th(c0)': LETDER[17][15],
    'Y16th(c0)': LETDER[16][16],
    'EN(c0)': LETVAL[33], "EM'(c0)": LETDER[32][1],
    "EL''(c0)": LETDER[31][2], 'EK3rd(c0)': LETDER[30][3],
    'EJ4th(c0)': LETDER[29][4], 'EI5th(c0)': LETDER[28][5],
    'EH6th(c0)': LETDER[27][6], 'EG7th(c0)': LETDER[26][7],
    'EF8th(c0)': LETDER[25][8], 'EE9th(c0)': LETDER[24][9],
    'ED10th(c0)': LETDER[23][10], 'EC11th(c0)': LETDER[22][11],
    'EB12th(c0)': LETDER[21][12], 'EA13th(c0)': LETDER[20][13],
    'E14th(c0)': LETDER[19][14], 'J15th(c0)': LETDER[18][15],
    'Z16th(c0)': LETDER[17][16],
}"""

# 9. section (1) comment + header line
NEW[8] = """    # (1) two-path letters G..EN (poly path vs Decimal-value DP path)
    # Threshold model: the poly path evaluates a degree-33 polynomial in b
    # whose coefficients carry ~1e-58 truncation noise; at |b| != |b0| the
    # top-degree monomials amplify that noise by (|b|/|b0|)^32.  At amp = 1
    # the accumulated per-coefficient noise of the top letter is observed
    # ~1.6e-55 at EM / predicted ~3.1e-55 at EN (the ~x1.9/order law; the
    # e27 kit measured 6.6e-57 at EH), so the threshold carries a x128
    # headroom over TOL at amp = 1 -- still a real wall (a genuine
    # coefficient bug shows up at >>> 1e-55).
    P("(1) polynomial path vs Decimal-value DP path (G..EN at b0, b0+-1):")"""

# 10./11. amp / thr
NEW[9] = "        amp = max(ONE, (abs(b) / abs(B0)) ** 33)"
NEW[10] = "        thr = TOL * amp * 128"

# 12./13. section (2)
NEW[11] = ('    P("(2) closed-form ladder (n = 2..33, NMAX=33 extension'
           ' of K2822):")')
NEW[12] = """    for k in range(4, 34):
        P(f"    e{k}{' ' if k < 10 else ''}  = {str(E[k])[:55]}")"""

# 14./15. section (3)
NEW[13] = ('    P("(3) regression vs K2764..K2822 published values'
           ' (48-50-digit prefix):")')
NEW[14] = '      "  (e33 itself is NEW: no published target)")'

# 16./17./18. section (4): D-form check vs n=32
NEW[15] = """    cands = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'dform-e32-final.txt'),
             '/home/user/work/e33kit/dform-e32-final.txt']
    pubpath = next((p for p in cands if os.path.exists(p)), None)
    assert pubpath, 'dform-e32-final.txt not found'
    P("(4) n=32 equation display vs published D-form (dform-e32-final.txt):")
    pub = open(pubpath).read().rstrip('\\n')
    mine32 = gen_dform_unicode(32)
    nlines_pub = len(pub.split('\\n'))
    nlines_mine = len(mine32.split('\\n'))
    exact = pub == mine32"""
NEW[16] = "        pl, ml = pub.split('\\n'), mine32.split('\\n')"
NEW[17] = ('    P(f"    n=32 D-form token-exact match: '
           '{\'PASS\' if exact else \'FAIL\'}")')

# 19. section (5): n=33 survival table
NEW[18] = """    # (5) n=33 equation structure
    P("(5) n=33 equation structure (survival table):")
    g33 = eq_groups(33)
    counts = {}
    nterms = 0
    for p, r, mss in g33:
        counts[p] = counts.get(p, 0) + len(mss)
        nterms += len(mss)
    for p in range(2, 34):
        P(f"    {LSEQ[p]:>2s} (pos {p:>2}): {counts.get(p, 0)}")
    P(f"    rest-side terms = {nterms}; + G'd32 = {nterms + 1}"
      "  (p(33) = 10143, machine-confirmed by the K2810/K2812/K2814/K2816/"
      "K2818/K2820/K2822 independent partition DP)")"""

# 20. cnt_ok block
NEW[19] = """    cnt_ok = True
    for p, r, mss in g33:
        want = p_exact(33 - p, r) if not (p == 33 and r == 0) else 1
        if len(mss) != want:
            cnt_ok = False
            P(f"    COUNT FAIL pos {p} r {r}: {len(mss)} vs {want}")
    P(f"    per-group counts vs independent partition DP"
      f" ({len(g33)} groups): {'PASS' if cnt_ok else 'FAIL'}")
    P(f"    p(33) via independent DP = {p_at_most(33, 33)}"
      f"  (rest {nterms} + G'd32 = {nterms + 1})")"""

# 21. group-level checks (authored head + machine-generated lists)
_simple_checks = [
    ('EN(c0) new letter (pos 33, r=0)', 'grp(33, 0) == [()]'),
    ("EM'(c0) first alive: d1 -- the TWELFTH two-char"
     " letter derivative", 'grp(32, 1) == [(1,)]'),
    ("EL''(c0) first alive: d1^2/2", 'grp(31, 2) == [(1, 1)]'),
    ('EK3rd(c0) first alive: d1^3/6', 'grp(30, 3) == [(1,) * 3]'),
    ('EJ4th(c0) first alive: d1^4/24', 'grp(29, 4) == [(1,) * 4]'),
    ('EI5th(c0) first alive: d1^5/120', 'grp(28, 5) == [(1,) * 5]'),
    ('EH6th(c0) first alive: d1^6/720', 'grp(27, 6) == [(1,) * 6]'),
    ('EG7th(c0) first alive: d1^7/5040', 'grp(26, 7) == [(1,) * 7]'),
    ('EF8th(c0) first alive: d1^8/40320', 'grp(25, 8) == [(1,) * 8]'),
    ('EE9th(c0) first alive: d1^9/362880', 'grp(24, 9) == [(1,) * 9]'),
    ('ED10th first alive: d1^10/3628800 -- the FOURTH'
     ' two-char letter with a TENTH derivative',
     'grp(23, 10) == [(1,) * 10]'),
    ('EC11th first alive: d1^11/39916800 -- the THIRD'
     ' two-char letter with an ELEVENTH derivative',
     'grp(22, 11) == [(1,) * 11]'),
    ('EB12th first alive: d1^12/479001600 -- the SECOND'
     ' two-char letter with a TWELFTH derivative',
     'grp(21, 12) == [(1,) * 12]'),
    ('EA13th first alive: d1^13/6227020800 -- the FIRST'
     ' two-char letter with a THIRTEENTH derivative (a new record)',
     'grp(20, 13) == [(1,) * 13]'),
    ('E14th first alive: d1^14/87178291200', 'grp(19, 14) == [(1,) * 14]'),
    ('J15th first alive: d1^15/1307674368000',
     'grp(18, 15) == [(1,) * 15]'),
    ('Z16th first alive: d1^16/20922789888000 -- Z deg 17:'
     ' pre-top #5, the TRUE TOP Z17th is predicted FIRST ALIVE at'
     ' n=34=2p (K2802 general law 7th verification point)',
     'grp(17, 16) == [(1,) * 16]'),
    ('Y16th SECOND time 1 item: partitions of 17 into'
     ' exactly 16 parts (1^15,2) -- the TRUE TOP Y16th was FIRST'
     ' ALIVE at n=32=2p (K2802 6th verification point); second'
     ' NON-first-alive consumption of a TRUE TOP letter (the first'
     ' was X15th 2nd time at n=31)',
     'grp(16, 16) == [(1,) * 15 + (2,)]'),
    ('X15th FOURTH time 3 items: partitions of 18 into'
     ' exactly 15 parts (1^14,4),(1^13,2,3),(1^12,2^3)',
     'grp(15, 15) == [(1,) * 14 + (4,),\n'
     '                                   (1,) * 13 + (2, 3),\n'
     '                                   (1,) * 12 + (2, 2, 2)]'),
]
_machine_checks = [
    ('W14th SIXTH time 7 items: partitions of 19 into exactly 14 parts '
     + comlist(grp33(14, 14)), grp_expr(14, 14)),
    ('V13th EIGHTH time 15 items: partitions of 20 into 13 parts '
     + comlist(grp33(13, 13)), grp_expr(13, 13)),
    ('U12th TENTH time 30 items: partitions of 21 into 12 parts '
     + comlist(grp33(12, 12)), grp_expr(12, 12)),
    ('T11th 12th time 56 items (partitions of 22 into'
     ' exactly 11 parts)', 'len(grp(11, 11)) == 56'),
    ('S10th 14th time 97 items (partitions of 23 into at'
     ' most 10 parts)', 'len(grp(10, 10)) == 97'),
    ('R9th 16th time 157 items (partitions of 24 into'
     ' exactly 9 parts)', 'len(grp(9, 9)) == 157'),
    ('Q8th 18th time 230 items (partitions of 25 into'
     ' exactly 8 parts)', 'len(grp(8, 8)) == 230'),
    ('P8th/N7th never appear (r <= deg)',
     'grp(7, 8) is None and grp(6, 7) is None'),
    ('total 10142 + 1 = 10143 = p(33)', 'nterms == 10142'),
]
NEW[20] = (
    '    # group-level checks vs the K2802/K2822 machine prediction\n'
    '    # (multisets from the partition math: Y16th 2nd time has 1 item,\n'
    '    # X15th 4th time has 3 items, W14th 6th time has 7 items, V13th\n'
    '    # 8th time has 15 items, U12th 10th time has 30 items -- the\n'
    '    # machine is the authority)\n'
    '    def grp(p, r):\n'
    '        for pp, rr, mss in g33:\n'
    '            if pp == p and rr == r:\n'
    '                return mss\n'
    '        return None\n'
    '    checks = []\n'
    + '\n'.join(check_stmt(l, e) for l, e in _simple_checks) + '\n'
    + '\n'.join(check_stmt(l, e) for l, e in _machine_checks))

# self-test: every machine-generated tuple list must eval to the DP list
for _p, _r in ((15, 15), (14, 14), (13, 13), (12, 12)):
    _ex = grp_expr(_p, _r).split('== ', 1)[1]
    assert eval(_ex) == grp33(_p, _r), (_p, _r)

# 22. section (6)
NEW[21] = "    for n in (31, 32, 33):"

# 23. section (7): new-constant display
NEW[22] = """    # (7) new constants of the thirty-third order (prec62 in-run;
    #     prec130 in outputs/prec130-e33-values.txt via gen_prec130_e33.py)
    P("(7) new constants of the thirty-third order:")
    P(f"    EN(c0)    = {str(LETVAL[33])[:55]}   (new letter, position 33,"
      " degree-33 poly, two-letter naming 14th application)")
    P(f"    EM'(c0)   = {str(LETDER[32][1])[:55]}   (EM deg 32, first alive;"
      " the TWELFTH two-char letter derivative)")
    P(f"    EL''(c0)  = {str(LETDER[31][2])[:55]}   (EL deg 31, first alive;"
      " the 9th two-char letter with a 2nd derivative)")
    P(f"    EK3rd(c0) = {str(LETDER[30][3])[:55]}   (EK deg 30, first alive)")
    P(f"    EJ4th(c0) = {str(LETDER[29][4])[:55]}   (EJ deg 29, first alive)")
    P(f"    EI5th(c0) = {str(LETDER[28][5])[:55]}   (EI deg 28, first alive)")
    P(f"    EH6th(c0) = {str(LETDER[27][6])[:55]}   (EH deg 27, first alive)")
    P(f"    EG7th(c0) = {str(LETDER[26][7])[:55]}   (EG deg 26, first alive)")
    P(f"    EF8th(c0) = {str(LETDER[25][8])[:55]}   (EF deg 25, first alive)")
    P(f"    EE9th(c0) = {str(LETDER[24][9])[:55]}   (EE deg 24, first alive)")
    P(f"    ED10th(c0) = {str(LETDER[23][10])[:55]}   (ED deg 23 -- the"
      " FOURTH two-char letter with a TENTH derivative)")
    P(f"    EC11th(c0) = {str(LETDER[22][11])[:55]}   (EC deg 22 -- the"
      " THIRD two-char letter with an ELEVENTH derivative)")
    P(f"    EB12th(c0) = {str(LETDER[21][12])[:55]}   (EB deg 21 -- the"
      " SECOND two-char letter with a TWELFTH derivative)")
    P(f"    EA13th(c0) = {str(LETDER[20][13])[:55]}   (EA deg 20 -- the"
      " FIRST two-char letter with a THIRTEENTH derivative, a new record)")
    P(f"    E14th(c0) = {str(LETDER[19][14])[:55]}   (E deg 19)")
    P(f"    J15th(c0) = {str(LETDER[18][15])[:55]}   (J deg 18)")
    P(f"    Z16th(c0) = {str(LETDER[17][16])[:55]}   (Z deg 17 -- pre-top"
      " #5; the TRUE TOP Z17th is predicted first alive at n=34=2p, the"
      " K2802 general law 7th verification point)")
    P("    Y16th(c0) 2nd time (1 item: (1^15,2); the TRUE TOP was first")
    P("    alive at n=32=2p -- second NON-first-alive consumption of a")
    P("    TRUE TOP letter, the first was X15th 2nd time at n=31);")
    P("    X15th(c0) 4th time (3 items); W14th(c0) 6th time (7 items);")
    P("    V13th(c0) 8th time (15 items); U12th(c0) 10th time (30 items);")
    P("    T11th(c0) 12th / S10th(c0) 14th appearance (constants already")
    P("    computed at n=24..n=31); R9th(c0) 16th / Q8th(c0) 18th")
    P("    appearance (constants recomputed fresh here); P8th = 0 and")
    P("    N7th = 0 identically (never appear: r <= min(p, n-p)).")"""

# 24. section (8)
NEW[23] = "    for n in (33, 34):"

# 25. section (9) comment
NEW[24] = """    # (9) Newton e32_j/e33_j/e34_j at prec62 (informational; the real
    # extraction is dbg_eq33.py at prec130 with Richardson).
    # sub carries the series only through e32/j^30, so that
    # e33_j = (gj - sub)*j^31 = e33 + e34/j + e35/j^2 + ..."""

# 26. section (9) body
NEW[25] = """    P("(9) Newton crossings at prec62 (informational; noise model"
      " 1.9e-49*(j/1e4)^2*j^(n-2)):")
    e32j100 = None
    for j in (10 ** 2, 10 ** 3, 10 ** 4):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        sub = GAMMA + DELTA / j
        for k in range(4, 32):
            sub += E[k] / j ** (k - 2)
        e32j = (gj - sub) * j ** 30
        e33j = (gj - sub - E[32] / j ** 30) * j ** 31
        e34j = (gj - sub - E[32] / j ** 30 - E[33] / j ** 31) * j ** 32
        if j == 10 ** 2:
            e32j100 = e32j
        nz = D('1.9e-49') * (D(j) / D(10) ** 4) ** 2
        P(f"    j={j:>11}: e32_j = {float(e32j):+.4f}"
          f"  e33_j = {float(e33j):+.2f}  e34_j = {float(e34j):+.2e}"
          f"   (noise bound ~{float(nz * j ** 30):.1e}"
          f" / ~{float(nz * j ** 31):.1e} / ~{float(nz * j ** 32):.1e})")
    P(f"    closed forms: e32 = {float(E[32]):+.4f}  e33 = {float(E[33]):+.2f}")
    dev100 = e32j100 - E[32] - E[33] / D(100)
    P(f"    (j=1e2 row: e32_j(100) - e32 - e33/100 ="
      f" {float(dev100):+.4f}")
    P("     = e34/10^4 + e35/10^6 + ...; at this order the j=1e2 signal"
      " (~+2.6e5) is BELOW the noise bound (~1.9e7) by a factor ~73:"
      " the clean-row disappearance law -- the j=1e2 row died for the"
      " e33 channel at order 32 and stays dead for the e34 channel; the"
      " sharp e34 estimate is the raw-deviation law in section (10)")
    P(f"    first e34 estimate from the j=1e2 row: e34 ~"
      f" {float(dev100 * D(10) ** 4):+.3e}")"""

# 27. section (10): e33 cross-checks
NEW[26] = """    # (10) e33 cross-checks vs the K2822 DUAL-ROUTE estimates + drift +
    #      the K2791 relation CLOSED AT n=32
    P("(10) e33 cross-checks (K2822 dual route + K2791 relation):")
    P(f"    closed form e33 = {str(E[33])[:55]}")
    P(f"    vs K2822 Newton noise-free multi-j 4-fit -1203928713.7418:"
      f" diff = {float(E[33] - D('-1203928713.7418')):+.2f}"
      "  (the fits converge: 3fit -1203928712.5538, 5fit/6fit"
      " -1203928713.7468, spread ~1 unit on 1.2e9; the closed form is"
      " the sharp side)")
    P(f"    vs K2822 H'-route Cfit4 -1203928713.3794: diff ="
      f" {float(E[33] - D('-1203928713.3794')):+.2f}"
      "  (e33 = (C32 - H'(c0)e32)/G' with the noise-free small-j Cfit4"
      " C32 = +151203089.509657; DUAL-ROUTE |diff| 0.36 -- two"
      " independent routes, the Newton deviation channel and the"
      " rest-side C32 constant channel)")
    P(f"    vs K2822 Newton raw e33_j(1e3) -1201348410.73: diff ="
      f" {float(E[33] - D('-1201348410.73')):+.2f}"
      " = -e34/1e3 (the raw deviation e33_j - e33 = +2580303 ~"
      " e34/1e3 = +2585853: the raw-deviation law continues, e34"
      " first estimate ~ +2.585853e9)")
    P(f"    vs K2822 drift law e32*(-2.14472) ~ -1.204e9: diff ="
      f" {float(E[33] - D('-1.204e9')):+.2e}  (order-of-magnitude"
      " agreement)")
    r3233 = E[33] / E[32]
    P(f"    ratio e33/e32 = {float(r3233):+.6f}"
      "  (e29/e28 -2.130084, e30/e29 -2.134104, e31/e30 -2.137869,"
      " e32/e31 -2.141400)")
    P(f"    ratio drift: -0.0035 -> {float(r3233 + D('2.141400')):+.4f}"
      " (new)  (drift law ~ x0.94/step predicted ~ -0.0033: the"
      " order-33 decay -0.0033 is ON the law; the order-25 stall"
      " stays one-off, K2806/K2808/K2810/K2812/K2814/K2816/K2818/"
      "K2820/K2822 next-task)")
    # K2791 relation CLOSED AT n=32: with e33 now in closed form,
    # C32 = G'e33 + H'(c0)*e32 must reproduce the K2822 Cfit4
    # extraction +151203089.51.
    Hc0 = LETDER[2][1]
    C32_closed = Gp * E[33] + Hc0 * E[32]
    C32_R = D('151203089.51')
    dC32 = abs(C32_closed - C32_R)
    P(f"    K2791 relation at n=32 CLOSED: C32 = G'e33 + H'(c0)*e32")
    P(f"      = {float(C32_closed):+.6f}  vs K2822 Cfit4"
      f" {float(C32_R):+.6f}  |diff| = {float(dC32):.2f}  -> "
      f"{'PASS' if dC32 < D('2000.0') else 'FAIL'}"
      " (the Cfit4 extraction carries C32-fit truncation ~ C32'''''"
      " units)")
    P(f"      [H'(c0) = {str(Hc0)[:24]}...; C_n ~ -3.5 G' e_n (K2789):"
      f" -3.5*G'*e32 = {float(D('-3.5') * Gp * E[32]):+.1f} vs C32"
      " -- the 3.45-percent law continues]")"""

# 28. SUMMARY
NEW[27] = """    P(f"SUMMARY: e33 = {str(E[33])[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d32/j^32 + O(j^-33),")
    P(f"  d32 = -e33 = {float(-E[33]):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + ... + e32/j^30 + e33/j^31"
      " + O(j^-32)  [PROVED-level derivation, NMAX=33 extension of the"
      " K2822 independent reimplementation, 60-digit]")"""


# ---- apply the 28 reps (old = machine-extracted new32) ----
for i in range(28):
    rep(OLD[i], NEW[i])

# ---- the "# n = 32 structure" comment block -> n = 33 ----
_w14 = comlist(grp33(14, 14))
_v13 = comlist(grp33(13, 13))
_u12 = comlist(grp33(12, 12))


def _wrap_comment(text, width=75):
    lines = []
    cur = '#   '
    for w in text.split(' '):
        cand = (cur + ' ' + w) if cur.strip() else cur + w
        if len(cand) > width and cur.strip():
            lines.append(cur)
            cur = '#   ' + w
        else:
            cur = cand
    lines.append(cur)
    return '\n'.join(lines)


_i0 = src.index('# n = 32 structure')
_i1 = src.index('from decimal import Decimal')
_old_block = src[_i0:_i1]
assert _old_block.count('# n = 32 structure') == 1
N33_BLOCK = """# n = 33 structure (K2802/K2822 machine prediction; p(33) = 10143,
#   rest side 10142 terms, 272 groups):
#   new letter EN (position 33, degree-33 poly in b), first alive:
#   EM'(c0) (EM deg 32 -- the TWELFTH two-char letter derivative),
#   EL''(c0) (EL deg 31 -- the 9th two-char letter with a 2nd
#   derivative), EK3rd(c0) (EK deg 30), EJ4th(c0) (EJ deg 29),
#   EI5th(c0) (EI deg 28), EH6th(c0) (EH deg 27), EG7th(c0) (EG deg
#   26), EF8th(c0) (EF deg 25), EE9th(c0) (EE deg 24), ED10th(c0)
#   (ED deg 23 -- the FOURTH two-char letter with a TENTH derivative),
#   EC11th(c0) (EC deg 22 -- the THIRD two-char letter with an
#   ELEVENTH derivative), EB12th(c0) (EB deg 21 -- the SECOND two-char
#   letter with a TWELFTH derivative), EA13th(c0) (EA deg 20 -- the
#   FIRST two-char letter with a THIRTEENTH derivative, a new record),
#   E14th(c0), J15th(c0), Z16th(c0) -- Z deg 17: pre-top #5, the TRUE
#   TOP Z17th is predicted FIRST ALIVE at n=34=2p (K2802 general law
#   7th verification point, denominator 17! = 355687428096000).
#   Y16th(c0) SECOND appearance (1 item: (1^15,2) -- partitions of 17
#   into exactly 16 parts; the TRUE TOP Y16th was FIRST ALIVE at
#   n=32=2p, K2802 general law 6th verification point, denominator
#   16! = 20922789888000) -- the second NON-first-alive consumption of
#   a TRUE TOP letter (the first was X15th 2nd time at n=31).
#   X15th(c0) FOURTH appearance (3 items: (1^14,4),(1^13,2,3),(1^12,2^3)
#   -- partitions of 18 into exactly 15 parts).  W14th(c0) SIXTH
#   appearance (7 items: """ + _w14 + """ -- partitions of 19 into exactly
#   14 parts).  V13th(c0) EIGHTH appearance (15 items: """ + _v13 + """
#   -- partitions of 20 into exactly 13 parts).  U12th(c0) TENTH
#   appearance (30 items: """ + _u12 + """ -- partitions of 21 into
#   exactly 12 parts).  T11th(c0) 12th appearance (56), S10th(c0) 14th
#   appearance (97), R9th(c0) 16th appearance (157), Q8th(c0) 18th
#   appearance (230); P8th = 0 and N7th = 0 identically (never appear:
#   r <= min(p, n-p) caps at p = deg).
#   Survival table (rest side, machine count): 10142 terms + G'd32 =
#   10143 = p(33).
"""
src = src[:_i0] + N33_BLOCK + src[_i1:]

# ---- write + self-checks ----
out_path = os.path.join(_HERE, 'e33thirtythird.py')
open(out_path, 'w').write(src)
compile(src, out_path, 'exec')
assert src.count('\nNMAX = 33\n') == 1
assert "'EM', 'EN']" in src
assert 'p(33) = 10143' in src
assert 'rest-side terms = {nterms}; + G\'d32' in src
assert src.count('e33thirtythird.py') >= 1
print('e33thirtythird.py written, len', len(src))
print('groups:', len(G33), 'rest terms:',
      sum(len(m) for _, _, m in G33))
