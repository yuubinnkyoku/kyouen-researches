#!/usr/bin/env python3
"""K1459 probe: universal validity of translation (2-power monomial) hyperovals.

M_d = {(t^d, t, 1) : t in GF(q)} u {N=(1,0,0), INF=(0,1,0)}, d = 2^i, q = 2^h.

Claims verified here (proofs in PROOF.md):
  Theorem V:  M_{2^i} is a hyperoval of PG(2,q)  iff  gcd(i,h) = 1.
  Theorem T:  number of collinear 3-point triples of M_{2^i}
              = q(q-1)(2^g - 2)/6,  g = gcd(i,h)   (valid for 1 <= i <= h-1;
              gives 0 exactly when g = 1).
  Corollary L: the "v=0" lines X^{2^i} + uX = 0 with u in the image of
              x -> x^{2^i - 1} meet M_{2^i} in exactly 2^g points
              ({0} u c*F_{2^g}^*); there are (q-1)/(2^g-1) such u.

Methods (main implementation; verify_k1459.py is independent):
  - full q x q carry-less multiplication tables per field
  - exhaustive collinear-triple enumeration over C(q+2, 3) point triples
  - K1458 observed table reconciliation (same (h, d) grid as probe_k1458 N5a)
  - mirror check M_{2^i} = tau(M_{2^{h-i}}) (K1453 Theorem B connection)
"""
import json, itertools, sys, time
from math import gcd

OUT = {}

def check(cid, desc, ok, detail=""):
    OUT.setdefault("checks", []).append(
        {"id": cid, "desc": desc, "status": "PASS" if ok else "FAIL", "detail": str(detail)})
    print(f"[{'PASS' if ok else 'FAIL'}] {cid}: {desc}" + (f"  | {detail}" if detail else ""))
    return ok

# ---------- GF(2^h) with carry-less arithmetic ----------
POLY1 = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011}
# x^3+x+1, x^4+x+1, x^5+x^2+1, x^6+x+1, x^7+x+1

def build_gf(h, poly):
    q = 1 << h
    def rem(r):
        while r >= q:
            hb = r.bit_length() - 1
            r ^= poly << (hb - h)
        return r
    mul = []
    for a in range(q):
        row = [0]*q
        for b in range(q):
            r = 0; aa = a; bb = b
            while bb:
                if bb & 1: r ^= aa
                aa <<= 1; bb >>= 1
            row[b] = rem(r)
        mul.append(row)
    inv = [0]*q
    for a in range(1, q):
        for b in range(1, q):
            if mul[a][b] == 1:
                inv[a] = b; break
    return {"h": h, "q": q, "mul": mul, "inv": inv}

def pw(F, t, d):
    """t^d in GF(2^h)."""
    if t == 0: return 0 if d > 0 else 1
    q = F["q"]; mul = F["mul"]
    e = d % (q-1)
    if e == 0: return 1
    r = 1; base = t
    while e:
        if e & 1: r = mul[r][base]
        base = mul[base][base]; e >>= 1
    return r

def md_points(d, F):
    q = F["q"]
    return [(pw(F, t, d), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]

def detg(P, Q, R, mul):
    """det of the 3x3 matrix with rows P,Q,R over GF(2^h)."""
    a1,b1,c1 = P; a2,b2,c2 = Q; a3,b3,c3 = R
    return ( mul[a1][mul[b2][c3]] ^ mul[a1][mul[b3][c2]]
           ^ mul[b1][mul[a2][c3]] ^ mul[b1][mul[a3][c2]]
           ^ mul[c1][mul[a2][b3]] ^ mul[c1][mul[a3][b2]] )

def arc_stats(pts, F):
    """(duplicates, collinear unordered triples) of the point list."""
    mul = F["mul"]
    norms = set(pts)
    dup = len(pts) - len(norms)
    col = 0
    for P, Q, R in itertools.combinations(pts, 3):
        if detg(P, Q, R, mul) == 0: col += 1
    return dup, col

# ---------- S1: integer identity gcd(2^i-1, 2^h-1) = 2^gcd(i,h)-1 ----------
ok = True
for h in range(2, 25):
    for i in range(0, h+1):
        if gcd((1 << i) - 1, (1 << h) - 1) != (1 << gcd(i, h)) - 1:
            ok = False
check("S1", "integer identity gcd(2^i-1, 2^h-1) = 2^gcd(i,h)-1 (0<=i<=h, h<=24)", ok)

# ---------- S2: kernel of x^(2^i)+x and root set of x^(2^i-1)=1 ----------
FIELDS = {h: build_gf(h, POLY1[h]) for h in range(3, 8)}
ok = True; det_s2 = {}
for h, F in FIELDS.items():
    q = F["q"]; mul = F["mul"]
    for i in range(0, h+1):
        g = gcd(i, h)
        # kernel of t -> t^(2^i) + t
        ker = frozenset(t for t in range(q) if pw(F, t, 1 << i) ^ t == 0)
        # closure under addition and size 2^g
        sub = (len(ker) == (1 << g)
               and all((a ^ b) in ker for a in ker for b in ker))
        roots1 = frozenset(t for t in range(1, q) if pw(F, t, (1 << i) - 1) == 1)
        r1 = (len(roots1) == (1 << g) - 1 and roots1 <= ker)
        if not (sub and r1): ok = False
        det_s2[f"h{h}i{i}"] = f"|ker|={len(ker)} expect {1<<g}, |roots x^(2^i-1)=1|={len(roots1)}"
check("S2", "kernel of x^(2^i)+x is the additive subgroup of size 2^gcd(i,h); nonzero roots of x^(2^i-1)=1 are exactly its nonzero elements (h=3..7, all i)", ok, det_s2)

# ---------- N1+N2: exhaustive hyperovality and triple counts ----------
tab = {}
okV = True; okT = True
t0 = time.time()
for h in range(3, 8):
    F = FIELDS[h]; q = F["q"]
    for i in range(1, h):
        d = 1 << i
        pts = md_points(d, F)
        dup, col = arc_stats(pts, F)
        hyper = (dup == 0 and len(set(pts)) == q + 2 and col == 0)
        g = gcd(i, h)
        pred_h = (g == 1)
        pred_T = q * (q - 1) * ((1 << g) - 2) // 6 if (q*(q-1)*((1<<g)-2)) % 6 == 0 else None
        if hyper != pred_h: okV = False
        if col != pred_T: okT = False
        tab[f"h{h}d{d}"] = (f"gcd={g} hyperoval={hyper} (pred {pred_h}); "
                            f"col={col} (pred {pred_T})")
check("N1", "Theorem V: M_{2^i} hyperoval iff gcd(i,h)=1 (exhaustive, h=3..7, all 1<=i<=h-1, full C(q+2,3) enumeration)", okV, tab)
check("N2", "Theorem T: collinear triples = q(q-1)(2^g-2)/6 (same exhaustive enumeration)", okT)

# ---------- N3: Corollary L, the v=0 line family ----------
ok = True; det_l = {}
for h in (4, 6):
    F = FIELDS[h]; q = F["q"]; mul = F["mul"]
    for i in range(1, h):
        g = gcd(i, h)
        if g < 2: continue
        # image of x -> x^(2^i - 1)
        image = sorted(set(pw(F, t, (1 << i) - 1) for t in range(1, q)))
        expect_img = (q - 1) // ((1 << g) - 1)
        good = len(image) == expect_img
        lines = {}
        for u in range(1, q):
            # line X^{2^i} + uX = 0 : P(t) on it iff t^{2^i} + u t == 0
            roots = [t for t in range(q) if pw(F, t, 1 << i) ^ mul[u][t] == 0]
            lines[u] = roots
        big = {u: r for u, r in lines.items() if len(r) == (1 << g)}
        if len(big) != expect_img: good = False
        # each big root set = {0} u c*F_{2^g}^*
        sub = None
        for u, r in big.items():
            sub = frozenset(t for t in range(q) if pw(F, t, 1 << i) ^ t == 0)  # F_{2^g}
            c = None
            for x in r:
                if x != 0: c = x; break
            coset = frozenset(mul[c][s] for s in sub if s != 0)
            if not (frozenset(r) == ({0} | coset)): good = False
        # other u give exactly 1 root (t=0)
        others = {u: r for u, r in lines.items() if u not in big}
        if any(len(r) != 1 or r != [0] for r in others.values()): good = False
        det_l[f"h{h}i{i}"] = f"u_with_{1<<g}pts={len(big)} expect {expect_img}, image size {len(image)}"
        if not good: ok = False
check("N3", "Corollary L: v=0 lines X^{2^i}+uX=0 have 2^gcd points iff u in im(x^(2^i-1)); count (q-1)/(2^g-1); root set {0} u c*F_{2^g}^*; other u give the single point P(0) (h=4,6 all i with g>=2)", ok, det_l)

# ---------- N4: K1458 observed table reconciliation ----------
GRID = [(3, [2,4,6]), (4, [2,4,6,8]), (5, [2,4,6,8,16]),
        (6, [4,8,16,32]), (7, [4,6,8,16,32,64])]
ok = True; tab4 = {}
K1458_OBSERVED = {"q8d2":"VALID","q8d4":"VALID","q8d6":"VALID",
  "q16d2":"VALID","q16d4":"dup=0,col=80","q16d6":"dup=0,col=80","q16d8":"VALID",
  "q32d2":"VALID","q32d4":"VALID","q32d6":"VALID","q32d8":"VALID","q32d16":"VALID",
  "q64d4":"dup=0,col=1344","q64d8":"dup=0,col=4032","q64d16":"dup=0,col=1344","q64d32":"VALID",
  "q128d4":"VALID","q128d6":"VALID","q128d8":"VALID","q128d16":"VALID","q128d32":"VALID","q128d64":"VALID"}
for h, ds in GRID:
    F = FIELDS[h]; q = F["q"]
    for d in ds:
        pts = md_points(d, F)
        dup, col = arc_stats(pts, F)
        hyper = (dup == 0 and len(set(pts)) == q + 2 and col == 0)
        got = "VALID" if hyper else f"dup={dup},col={col}"
        k = f"q{q}d{d}"
        tab4[k] = got
        if got != K1458_OBSERVED[k]: ok = False
check("N4", "K1458 N5a validity table reproduced byte-for-byte with this implementation (q=8..128 grid), including q16d8=VALID which contradicts the K1458 item prose 'q=16 is d=2 only' (erratum)", ok, tab4)

# ---------- N5: theorem V/T fully explain the K1458 table ----------
ok = True; det5 = {}
for h, ds in GRID:
    F = FIELDS[h]; q = F["q"]
    for d in ds:
        pts = md_points(d, F)
        dup, col = arc_stats(pts, F)
        hyper = (dup == 0 and len(set(pts)) == q + 2 and col == 0)
        if d & (d - 1) == 0:  # power of two, d = 2^i, i >= 1
            i = d.bit_length() - 1
            g = gcd(i, h)
            pred = (g == 1)
            predT = q * (q - 1) * ((1 << g) - 2)
            if not (predT % 6 == 0 and predT // 6 == col): ok = False
        else:
            pred = None  # d=6 Segre: observed layer only (h odd)
            pred = (h % 2 == 1)  # observation-level check, not a theorem here
        if pred is not None and hyper != pred: ok = False
        det5[f"q{q}d{d}"] = f"hyper={hyper} gcd-prediction={pred if d&(d-1)==0 else 'segre-obs h odd'}"
check("N5", "all K1458 table entries: powers of two follow Theorem V (gcd) and Theorem T (closed form); d=6 valid exactly for odd h in the grid (observed, matches Segre hyperoval)", ok, det5)

# ---------- N6: mirror M_{2^i} = tau(M_{2^{h-i}}) ----------
ok = True
for h in range(4, 8):
    F = FIELDS[h]; q = F["q"]; mul = F["mul"]
    for i in range(1, h):
        A = set(md_points(1 << i, F))
        B = set((y, x, z) for (x, y, z) in md_points(1 << (h - i), F))
        if A != B: ok = False
check("N6", "mirror M_{2^i} = tau(M_{2^{h-i}}) as point sets, tau=(x,y,z)->(y,x,z) (h=4..7, all i) (K1453 Theorem B consistency)", ok)

# ---------- N7: scope exclusion sanity: d=1 is fully degenerate ----------
F = FIELDS[3]; q = F["q"]
pts = md_points(1, F)
dup, col = arc_stats(pts, F)
# all q points P(t)=(t,t,1) lie on the single line X+Y=0 (det rows
# (t,t,1) vanishes identically); N, INF are not on it and no triple
# involving N or INF is collinear, so col must be exactly C(q,3).
n_all = 0
for P, Q, R in itertools.combinations(pts, 3):
    if detg(P, Q, R, F["mul"]) == 0: n_all += 1
check("N7", "scope guard: d=1 (i=0) has exactly the C(q,3) triples of P(t) collinear (all on X+Y=0), so Theorem V/T exclude i=0",
      n_all == len(list(itertools.combinations(range(q), 3))) and dup == 0,
      f"col={n_all}")

OUT["experiment"] = "ag2q-2power-hyperoval-validity-20261130"
OUT["kit"] = "probe_k1459.py"
OUT["summary"] = f"{sum(1 for c in OUT['checks'] if c['status']=='PASS')}/{len(OUT['checks'])} PASS"
with open("out/probe_k1459.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True)
print(OUT["summary"])
sys.exit(0 if all(c["status"] == "PASS" for c in OUT["checks"]) else 1)
