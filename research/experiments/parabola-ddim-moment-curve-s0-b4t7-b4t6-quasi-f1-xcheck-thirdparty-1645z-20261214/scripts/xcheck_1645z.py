#!/usr/bin/env python3
"""
Third-party xcheck (1645z fast-lane session) of 4 published kits:

  K2340  B4T7 universal    (kit parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214)
  K2341  B4T6 universal    (kit parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214)
  K2342  quasi-uniform     (kit parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214)
  K2343  F1 (T''(e))       (kit parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214)

Protocol (X0-X4, following the 1455z xcheck precedent): ZERO import of
published kit code.  The protocol core (push/sym_apply, census BFS with
parent-tree canon, replay, norm) is re-implemented from scratch in this
file.  Only DATA files are read, and only after sha256 pin verification
(X0 transport, 21 files).

Epistemic status of what this run establishes:
  - X0: byte-level transport integrity of the 21 pinned published files.
  - X1-X4: INDEPENDENT machine verification of the published claims on
    finite grids (exhaustive over each stated grid), exact-integer
    closed-form identities on those grids, census biconditionals
    (exhaustive over m in [1,110] with the independent BFS), and
    byte-level tie-ins against the published b4-log.json census groups.
  The kits' universal claims remain universal by THEIR proofs; this run
  is an independent finite-oracle cross-check, not a new proof.  Any
  mismatch would have been reported as a FINDING.

Verdict line: XCHECK1645Z_OK checks=N  (or XCHECK1645Z_FAIL).
"""
import json, hashlib, os, sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.dirname(KIT)

B4T7 = os.path.join(EXP, "parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214")
B4T6 = os.path.join(EXP, "parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214")
QUASI = os.path.join(EXP, "parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214")
F1KIT = os.path.join(EXP, "parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214")
D0930 = os.path.join(EXP, "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214")
D1145 = os.path.join(EXP, "parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214")

# ---- X0 pins (from the published MANIFESTs; 21 files) ----
PINS = [
    (B4T7, "scripts/l3_b4t7.py", "c46ae6fe20b33baf09fc05bc026429ae5b2e0eb434beedd320e2c587456164f5"),
    (B4T7, "output/b4t7_output.json", "8fa7d60ef3347cbb283d2ec3b2201c8ed7b276d44425988a4e7da08382aea5dd"),
    (B4T7, "output/l3_b4t7_stdout.txt", "78001737acd1fb2e98d4e637c2d68451f5172ca5570d74fe7b2d041a75db95e5"),
    (B4T7, "README.md", "50d618864599d028d5bb198b6bd669a5760aa8a0948f0d543e4126f1bb9d1499"),
    (B4T6, "scripts/l3_b4t6.py", "19900037d21f61d12474dfdf40a022ef711e5af2c816c6dc39b9ab18fa00dae5"),
    (B4T6, "output/b4t6_output.json", "2e7da69c9ff86793b8f3762a0302a15df6a15afb3d682d8f38a6ac3d5bc11e1d"),
    (B4T6, "output/l3_b4t6_stdout.txt", "3da74f796fdf65f94e8e04fd1cfd9cf724dd7c48d77f035d91b639dab7c22e0b"),
    (B4T6, "README.md", "2c21d02aa1cf61295e04718112395c7e15f6c9185a67b2b95aaf767c1fc3fa5e"),
    (QUASI, "scripts/quasi_uniform.py", "94c68bd61a226a4f2c0e4b9129ab4cb4aa0d79895d32fe340468b889aaaf628f"),
    (QUASI, "output/quasi_uniform_output.json", "fd1f7e2812950daabc55647a4ec479ec136983e13799d0de2b0e786e7c7dd504"),
    (QUASI, "output/quasi_uniform_stdout.txt", "357ce581240be2529b76af88cd594407b5ac5a0244be86eed892a5bca9ba4051"),
    (QUASI, "README.md", "f3acdcd77af3b4744e561f74c26d294e36f30ed8a1ada7d04023488e40bdc2d0"),
    (F1KIT, "scripts/l3_f1.py", "8273e78b8db2e857a90f3d76f52021d1e1aa4dd690bea0a23722243160d483e1"),
    (F1KIT, "output/f1_output.json", "518f7fb913c0a3254f5cd89d8d2bfa516b9e77cc89211ae3e8db4fcfec5e13aa"),
    (F1KIT, "output/f1_stdout.txt", "7bdc09972cf13dda23051c99b0616a5c8427c035786f995c416259c93b1027e3"),
    (F1KIT, "README.md", "8f62ac65e017836db669af044a1b9e8a4dd13faac229bd5d58249573302154e2"),
    (D0930, "scripts/q20_extract.py", "de8329e27bb7becc823d7fd6c0371df656feb7468cf808069fee5fb20104e191"),
    (D0930, "scripts/pair_push_family.py", "f2cee9c7ade81b1953c75563a947c9b96eceee1cb9ae47d6c2588e1a0a73ea65"),
    (D0930, "scripts/family_visibility.py", "7dd6ffac4f3652a7b904537efdb371e2fd794d7523e8132371101da697704055"),
    (D0930, "scripts/anchor_ladders.py", "1ade95ab65e626726428efc9b4a42f2c0374099dcc416a8e6cbc1d5577b3c152"),
    (D1145, "output/b4-log.json", "c32c178b9cb983110f2c1660a1c3637158d13d8b00aa6074069b35fd7aacb01d"),
]

CHECKS = 0
FAILS = []

def ck(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL:", label)
    return cond

# =====================================================================
# Independent protocol core (from the README protocol description only)
# =====================================================================
def push(w, i, j):
    """Reflect x=lo(w[i]) -> x-1 and y=hi(w[j]) -> y+1; drop empty blocks;
    sort and merge adjacent (gap<=1) blocks.  None on skip (x==y or x==y+2)."""
    x = w[i][0]; y = w[j][1]
    if x == y or x == y + 2:
        return None
    out = []
    for h in range(len(w)):
        s, e = w[h]
        if h == i and h == j: ns, ne = x + 1, y - 1
        elif h == i:          ns, ne = x + 1, e
        elif h == j:          ns, ne = s, y - 1
        else:                 ns, ne = s, e
        if ns <= ne: out.append((ns, ne))
    out.append((x - 1, x - 1)); out.append((y + 1, y + 1))
    out.sort()
    res = []
    for s, e in out:
        if res and s <= res[-1][1] + 1:
            if e > res[-1][1]: res[-1] = (res[-1][0], e)
        else:
            res.append((s, e))
    return tuple(res)

def W_of(m):
    return ((0, m - 1), (m + 1, 4 * m))

def census(m):
    """Independent BFS at cap 20m with parent-tree canon (protocol order:
    frontier FIFO, i outer, j inner over all ordered pairs)."""
    cap = 20 * m
    W = W_of(m)
    seen = {W: 0}; par = {W: None}; frontier = [W]
    while frontier:
        nxt = []
        for w in frontier:
            nb = len(w); base = seen[w]
            for i in range(nb):
                for j in range(nb):
                    x = w[i][0]; y = w[j][1]
                    if x == y or x == y + 2: continue
                    inc = base + 2 * (y - x) + 2
                    if inc > cap: continue
                    nw = push(w, i, j)
                    if nw is None or nw in seen: continue
                    seen[nw] = inc; par[nw] = (w, (i, j)); nxt.append(nw)
        frontier = nxt
    return seen, par

def canon_of(st, par):
    path = []
    while par[st] is not None:
        st, step = par[st]; path.append([step[0], step[1]])
    return path[::-1]

def replay(m, word):
    st = W_of(m); states = [st]; incs = []
    for (i, j) in word:
        if i >= len(st) or j >= len(st):
            return ("IDX", states, incs)
        nw = push(st, i, j)
        if nw is None:
            return ("SKIP", states, incs)
        incs.append(2 * (st[j][1] - st[i][0]) + 2)
        st = nw; states.append(st)
    return ("OK", states, incs)

def sq_sum(n):
    # sum_{k=0}^{n} k^2 via the polynomial (valid for negative n too:
    # sq_sum(-1)=0, sq_sum(-2)=-1, ... so block sums stay exact)
    return n * (n + 1) * (2 * n + 1) // 6

def norm(st):
    t = 0
    for s, e in st:
        t += sq_sum(e) - sq_sum(s - 1)
    return t

def valid_state(st):
    for k in range(len(st)):
        s, e = st[k]
        if s > e: return False
        if k and st[k - 1][1] + 2 > s: return False
    return True

# =====================================================================
# Family definitions (from the published READMEs; independent replay)
# =====================================================================
def T7word(b, d):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * d
            + [(2, 2)] + [(2, 3)] * d + [(2, 2)] + [(2, 3)] * d)

def G7(b, d, m):
    return ((-1 - b, -1 - b), (-d, 2 - d), (4, m - b - 3 * d - 5),
            (m - b - 3 * d - 3, 4 * m))

def inc7(b, d, m):
    return (2 * b + 6 * d + 8) * m - 6 * b * d - 6 * b - 6 * d * d - 30 * d - 24

def m0_7(b, d):
    return b + 3 * d + 9

def perstep7(b, d, m):
    return ([2 * m] + [2 * m] * b + [2 * m - 2 * b - 4]
            + [2 * m - 2 * b - 4] * d + [2 * m - 2 * b - 2 * d - 8] * (1 + d)
            + [2 * m - 2 * b - 4 * d - 12] * (1 + d))

def T6word(b, e):
    return [(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b + [(1, 1)] + [(1, 2)] * e

def G6(b, e, m):
    return ((-1 - b, -b), (1 - e, 1 - e), (3, m - 4 - 2 * b - e),
            (m - 2 - 2 * b - e, 4 * m))

def inc6(b, e, m):
    return (4 * b + 2 * e + 6) * m - 2 * (b + 2) * (b + 2 * e + 3)

def m0_6(b, e):
    return 2 * b + e + 7

def perstep6(b, e, m):
    return ([2 * m] + [2 * m] * b + [2 * m - 2 * b - 4]
            + [2 * m - 2 * b - 4] * b + [2 * m - 4 * b - 8] * (1 + e))

def Tppword(e):
    return [(0, 1)] + [(1, 2)] * e

def Gpp(e, m):
    return ((-1, e - 1), (e + 1, m - 1), (m + 1, 4 * m - 1 - e),
            (4 * m - e + 1, 4 * m + 1))

def incpp(e, m):
    return (e + 1) * (8 * m + 2 - 2 * e)

def m0_pp(e):
    return e + 2

def D_hole(m):
    return ((-1, m - 2), (m + 1, 3 * m), (3 * m + 2, 4 * m + 1))

def P_prefix(m):
    return ((-1, m - 2), (m, m), (m + 2, 3 * m), (3 * m + 2, 4 * m),
            (4 * m + 2, 4 * m + 2))

def Tprime(b):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(1, 2)] + [(2, 2)] + [(2, 3)])

def Gp(b, m):
    return ((-1 - b, -b), (0, 1), (4, m - 7 - 2 * b), (m - 5 - 2 * b, 4 * m))

def incp(b, m):
    return (4 * b + 12) * m - 2 * (b + 3) * (b + 8)

def m0_p(b):
    return 2 * b + 11

WEDGE = [(b, d) for b in range(2, 13) for d in range(1, min(b - 1, 11) + 1)]  # 66 pairs

def grid_ms(m0, lo=30, big=(200, 500, 1000)):
    ms = list(range(m0, m0 + lo + 1)) + [t for t in big if t >= m0]
    return ms

# =====================================================================
def main():
    res = {}

    # ---------------- X0: transport ----------------
    x0 = 0
    for base, rel, want in PINS:
        p = os.path.join(base, rel)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        ck(h == want, "X0 sha256 %s/%s" % (os.path.basename(base), rel))
        x0 += 1
    res["x0_transport_pins"] = x0
    print("X0 transport: %d pins" % x0)

    with open(os.path.join(D1145, "output/b4-log.json")) as f:
        b4log = json.load(f)
    with open(os.path.join(B4T7, "output/b4t7_output.json")) as f:
        pub7 = json.load(f)
    with open(os.path.join(B4T6, "output/b4t6_output.json")) as f:
        pub6 = json.load(f)
    with open(os.path.join(F1KIT, "output/f1_output.json")) as f:
        pubF1 = json.load(f)

    # ---------------- census (independent, m in [1,110]) ----------------
    CEN = {}
    tot = 0
    for m in range(1, 111):
        seen, par = census(m)
        CEN[m] = (seen, par)
        tot += len(seen)
    ck(tot == 26954, "X5 census total %d == 26954" % tot)
    ck(tot == b4log["census_total"], "X5 census total == b4-log census_total")
    res["census_total"] = tot
    print("census: %d states over m in [1,110] (independent BFS)" % tot)

    # ================= X1: B4T7 (K2340) =================
    # X1.1 replay grid
    pts = 0
    for (b, d) in WEDGE:
        for m in grid_ms(m0_7(b, d)):
            status, states, incs = replay(m, T7word(b, d))
            ok = ck(status == "OK", "X1.1 status (%d,%d,%d)" % (b, d, m))
            ck(states[-1] == G7(b, d, m), "X1.1 final G (%d,%d,%d)" % (b, d, m))
            ck(incs == perstep7(b, d, m), "X1.1 per-step (%d,%d,%d)" % (b, d, m))
            ck(sum(incs) == inc7(b, d, m), "X1.1 total law (%d,%d,%d)" % (b, d, m))
            ck(norm(G7(b, d, m)) - norm(W_of(m)) == inc7(b, d, m),
               "X1.1 norm identity (%d,%d,%d)" % (b, d, m))
            ck(all(valid_state(s) for s in states), "X1.1 valid (%d,%d,%d)" % (b, d, m))
            ck(all(t >= 6 for t in incs), "X1.1 inc>=6 (%d,%d,%d)" % (b, d, m))
            ck(20 * m - inc7(b, d, m) == 2 * ((6 - b - 3 * d) * m + 3 * (d + 1) * (b + d + 4)),
               "X1.3 cap algebra (%d,%d,%d)" % (b, d, m))
            pts += 1
    ck(pts == 2244, "X1.1 grid points == 2244 (published r1.points)")
    res["x1_replay_points"] = pts

    # X1.2 edges
    for (b, d) in WEDGE:
        m = m0_7(b, d) - 1
        status, states, incs = replay(m, T7word(b, d))
        ck(status == "OK", "X1.2 edge m0-1 status (%d,%d)" % (b, d))
        ck(states[-1] == ((-1 - b, -1 - b), (-d, 2 - d), (5, 4 * m)),
           "X1.2 edge m0-1 final (%d,%d)" % (b, d))
        ck(incs[-1] == 2 * d + 4, "X1.2 edge m0-1 last inc (%d,%d)" % (b, d))
        m = m0_7(b, d) - 2
        status, states, incs = replay(m, T7word(b, d))
        ck(status == "OK", "X1.2 edge m0-2 status (%d,%d)" % (b, d))
        ck(states[-1] == ((-1 - b, -1 - b), (-d, 2 - d), (5, 4 * m - 1), (4 * m + 1, 4 * m + 1)),
           "X1.2 edge m0-2 final X (%d,%d)" % (b, d))
        ck(incs[-1] == 8 * m + 2 * d - 4, "X1.2 edge m0-2 last inc (%d,%d)" % (b, d))

    # X1.4 immortality
    imm = [(b, d) for (b, d) in WEDGE if b + 3 * d <= 6]
    ck(imm == [(2, 1), (3, 1)], "X1.4 immortal pairs == [(2,1),(3,1)]")
    for (b, d) in imm:
        ck(2 * (6 - b - 3 * d) >= 0, "X1.4 slope>=0 (%d,%d)" % (b, d))
        ck(6 * (d + 1) * (b + d + 4) > 0, "X1.4 intercept>0 (%d,%d)" % (b, d))
        for m in grid_ms(m0_7(b, d)):
            ck(inc7(b, d, m) <= 20 * m, "X1.4 oracle (%d,%d,%d)" % (b, d, m))

    # X1.5 death law + window classification
    Q7 = lambda b, d: 3 * (d + 1) * (b + d + 4)
    D7 = lambda b, d: b + 3 * d - 6
    G7fun = lambda b, d: -b * b - 3 * b * d - 6 * d * d + 6 * d + 66
    win_claim = {(4, 1): 39, (5, 1): 14, (6, 1): 5, (3, 2): 10, (4, 2): 4}
    win_found = {}
    for (b, d) in WEDGE:
        if b + 3 * d <= 6: continue
        ck(G7fun(b, d) == Q7(b, d) - D7(b, d) * m0_7(b, d),
           "X1.5 G identity (%d,%d)" % (b, d))
        if m0_7(b, d) > 110: continue
        death = Q7(b, d) // D7(b, d) + 1
        for m in range(m0_7(b, d), 111):
            ck((inc7(b, d, m) <= 20 * m) == (m <= death - 1),
               "X1.5 death law (%d,%d,%d)" % (b, d, m))
        ln = death - m0_7(b, d)
        if ln >= 1: win_found[(b, d)] = ln
    ck(win_found == win_claim, "X1.5 windows == claimed 5 (lens %s)" % win_found)
    ck(all(not (0 <= G7fun(b, d) < D7(b, d)) for (b, d) in WEDGE),
       "X1.5 no 1-pt window (all 66 pairs)")
    # monotonicity + corner kills (box)
    for b in range(2, 41):
        for d in range(1, 21):
            ck(G7fun(b + 1, d) - G7fun(b, d) == -(2 * b + 3 * d + 1),
               "X1.5 dG/db (%d,%d)" % (b, d))
            ck(G7fun(b, d + 1) - G7fun(b, d) == -(3 * b + 12 * d),
               "X1.5 dG/dd (%d,%d)" % (b, d))
    for d in range(1, 21):
        ck(G7fun(7, d) < 0, "X1.5 corner kill b=7 (d=%d)" % d)
    for d in range(3, 21):
        ck(G7fun(d + 1, d) < 0, "X1.5 corner kill wedge (d=%d)" % d)
    # completeness: G>=0 only within b in [2,6], d in [1,2]
    gpos = [(b, d) for (b, d) in WEDGE if G7fun(b, d) >= 0]
    ck(gpos == [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (5, 1), (6, 1)],
       "X1.5 G>=0 set == 7 pairs")
    res["x1_windows"] = {str(k): v for k, v in win_found.items()}

    # X1.6 census biconditional
    vis_pts = 0; vis_pairs = set()
    for (b, d) in WEDGE:
        if m0_7(b, d) > 110: continue
        for m in range(m0_7(b, d), 111):
            seen, par = CEN[m]
            G = G7(b, d, m)
            member = G in seen
            ck(member == (inc7(b, d, m) <= 20 * m),
               "X1.6 biconditional (%d,%d,%d)" % (b, d, m))
            if member:
                vis_pts += 1; vis_pairs.add((b, d))
                ck(seen[G] == inc7(b, d, m), "X1.6 BFS inc (%d,%d,%d)" % (b, d, m))
                ck(canon_of(G, par) == [[i, j] for (i, j) in T7word(b, d)],
                   "X1.6 canon == word (%d,%d,%d)" % (b, d, m))
    ck(vis_pts == 265, "X1.6 visible == 265 (published r2.visible)")
    ck(len(vis_pairs) == 7, "X1.6 visible pairs == 7 (published r2.visible_pairs)")
    ck(vis_pairs == set(gpos), "X1.6 visible pairs == G>=0 set")
    res["x1_visible"] = vis_pts; res["x1_visible_pairs"] = sorted(vis_pairs)

    # X1.7 footprint tie-in with b4-log.json
    def schema7(b, d):
        return [[[0, -1 - b], [0, -1 - b]], [[0, -d], [0, 2 - d]],
                [[0, 4], [1, -b - 3 * d - 5]], [[1, -b - 3 * d - 3], [4, 0]]]
    matches = []
    offwedge = 0
    for gi, g in enumerate(b4log["groups"]):
        hit = None
        for b in range(2, 13):
            for d in range(1, 12):
                if g.get("schema") == schema7(b, d):
                    hit = (b, d)
                    if d >= b: offwedge += 1
        if hit is not None:
            matches.append((gi, hit, g))
    ck(len(matches) == 7, "X1.7 footprint groups == 7 (published r3.groups)")
    ck(offwedge == 0, "X1.7 off-wedge schema matches == 0 (offlattice_singletons)")
    for gi, (b, d), g in matches:
        tag = "X1.7 g%d (%d,%d)" % (gi, b, d)
        ck(g["canon"] == [[i, j] for (i, j) in T7word(b, d)], tag + " canon")
        ck(g["kind"] == "ray", tag + " kind ray")
        ck(g["mlo"] == m0_7(b, d), tag + " mlo == m0")
        exp_hi = 110 if b + 3 * d <= 6 else Q7(b, d) // D7(b, d)
        ck(g["mhi"] == exp_hi, tag + " mhi")
        ck(g["holes"] == [], tag + " holes []")
        ck(g["n"] == g["mhi"] - g["mlo"] + 1, tag + " n")
        ck(g["inc"] == [2 * b + 6 * d + 8,
                        -6 * b * d - 6 * b - 6 * d * d - 30 * d - 24], tag + " inc law")
    ck(sorted([p for (_, p, _) in matches]) == sorted(vis_pairs),
       "X1.7 footprint pairs == census visible pairs")
    ck(pub7["r2"]["visible"] == 265 and pub7["r2"]["visible_pairs"] == 7,
       "X1.7 published r2 fields consistent")
    ck(pub7["r3"]["groups"] == 7 and pub7["r3"]["windowed"] == 5
       and pub7["r3"]["immortal"] == 2 and pub7["r3"]["offlattice_singletons"] == 0,
       "X1.7 published r3 fields consistent")
    res["x1_footprint_groups"] = len(matches)
    print("X1 B4T7: done")

    # ================= X2: B4T6 (K2341) =================
    pts = 0
    for (b, e) in WEDGE:
        for m in grid_ms(m0_6(b, e)):
            status, states, incs = replay(m, T6word(b, e))
            ck(status == "OK", "X2.1 status (%d,%d,%d)" % (b, e, m))
            ck(states[-1] == G6(b, e, m), "X2.1 final G (%d,%d,%d)" % (b, e, m))
            ck(incs == perstep6(b, e, m), "X2.1 per-step (%d,%d,%d)" % (b, e, m))
            ck(sum(incs) == inc6(b, e, m), "X2.1 total law (%d,%d,%d)" % (b, e, m))
            ck(norm(G6(b, e, m)) - norm(W_of(m)) == inc6(b, e, m),
               "X2.1 norm identity (%d,%d,%d)" % (b, e, m))
            ck(all(valid_state(s) for s in states), "X2.1 valid (%d,%d,%d)" % (b, e, m))
            ck(all(t >= 6 for t in incs), "X2.1 inc>=6 (%d,%d,%d)" % (b, e, m))
            ck(20 * m - inc6(b, e, m) == 2 * ((7 - 2 * b - e) * m + (b + 2) * (b + 2 * e + 3)),
               "X2.3 cap algebra (%d,%d,%d)" % (b, e, m))
            pts += 1
    ck(pts == 2244, "X2.1 grid points == 2244")
    res["x2_replay_points"] = pts

    # X2.2 edges (E1 / E1b / E1c / E1c2)
    for (b, e) in WEDGE:
        m = m0_6(b, e) - 1
        status, states, incs = replay(m, T6word(b, e))
        ck(status == "OK", "X2.2 m0-1 status (%d,%d)" % (b, e))
        ck(states[-1] == ((-1 - b, -b), (1 - e, 1 - e), (4, 4 * m)),
           "X2.2 m0-1 final E1 (%d,%d)" % (b, e))
        ck(incs[-1] == 2 * e + 4, "X2.2 m0-1 last inc (%d,%d)" % (b, e))
        ck(sum(incs) == inc6(b, e, m), "X2.2 E1c inc-on-law (%d,%d)" % (b, e))
        m = m0_6(b, e) - 2
        status, states, incs = replay(m, T6word(b, e))
        ck(status == "OK", "X2.2 m0-2 status (%d,%d)" % (b, e))
        ck(states[-1] == ((-1 - b, -b), (1 - e, 1 - e), (4, 4 * m - 1),
                          (4 * m + 1, 4 * m + 1)), "X2.2 m0-2 final X (%d,%d)" % (b, e))
        ck(incs[-1] == 8 * m + 2 * e - 2, "X2.2 m0-2 last inc (%d,%d)" % (b, e))
        ck(sum(incs) == inc6(b, e, m) + 6 * m + 4 * b + 2 * e + 6,
           "X2.2 E1c2 total (%d,%d)" % (b, e))

    # X2.4 immortality
    imm = [(b, e) for (b, e) in WEDGE if 2 * b + e <= 7]
    ck(imm == [(2, 1), (3, 1)], "X2.4 immortal pairs == [(2,1),(3,1)]")
    for (b, e) in imm:
        ck(2 * (7 - 2 * b - e) >= 0, "X2.4 slope>=0 (%d,%d)" % (b, e))
        ck(2 * (b + 2) * (b + 2 * e + 3) > 0, "X2.4 intercept>0 (%d,%d)" % (b, e))
        for m in grid_ms(m0_6(b, e)):
            ck(inc6(b, e, m) <= 20 * m, "X2.4 oracle (%d,%d,%d)" % (b, e, m))

    # X2.5 death law + windows
    Q6 = lambda b, e: (b + 2) * (b + 2 * e + 3)
    D6 = lambda b, e: 2 * b + e - 7
    G6fun = lambda b, e: -3 * b * b - 2 * b * e - e * e + 5 * b + 4 * e + 55
    win_claim = {(3, 2): 36, (4, 1): 12, (4, 2): 6, (4, 3): 2}
    win_found = {}
    for (b, e) in WEDGE:
        if 2 * b + e <= 7: continue
        ck(G6fun(b, e) == Q6(b, e) - D6(b, e) * m0_6(b, e),
           "X2.5 G identity (%d,%d)" % (b, e))
        if m0_6(b, e) > 110: continue
        death = Q6(b, e) // D6(b, e) + 1
        for m in range(m0_6(b, e), 111):
            ck((inc6(b, e, m) <= 20 * m) == (m <= death - 1),
               "X2.5 death law (%d,%d,%d)" % (b, e, m))
        ln = death - m0_6(b, e)
        if ln >= 1: win_found[(b, e)] = ln
    ck(win_found == win_claim, "X2.5 windows == claimed 4 (lens %s)" % win_found)
    ck(all(not (0 <= G6fun(b, e) < D6(b, e)) for (b, e) in WEDGE),
       "X2.5 no 1-pt window (closest (4,3): G=6=1.5*D)")
    for b in range(2, 41):
        for e in range(1, 21):
            ck(G6fun(b + 1, e) - G6fun(b, e) == -(6 * b + 2 * e - 2),
               "X2.5 dG/db (%d,%d)" % (b, e))
            ck(G6fun(b, e + 1) - G6fun(b, e) == -(2 * b + 2 * e - 3),
               "X2.5 dG/de (%d,%d)" % (b, e))
    gpos = [(b, e) for (b, e) in WEDGE if G6fun(b, e) >= 0]
    ck(gpos == [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3)],
       "X2.5 G>=0 set == 6 pairs (== census visible pairs)")
    res["x2_windows"] = {str(k): v for k, v in win_found.items()}

    # X2.6 census biconditional
    vis_pts = 0; vis_pairs = set()
    for (b, e) in WEDGE:
        if m0_6(b, e) > 110: continue
        for m in range(m0_6(b, e), 111):
            seen, par = CEN[m]
            G = G6(b, e, m)
            member = G in seen
            ck(member == (inc6(b, e, m) <= 20 * m),
               "X2.6 biconditional (%d,%d,%d)" % (b, e, m))
            if member:
                vis_pts += 1; vis_pairs.add((b, e))
                ck(seen[G] == inc6(b, e, m), "X2.6 BFS inc (%d,%d,%d)" % (b, e, m))
                ck(canon_of(G, par) == [[i, j] for (i, j) in T6word(b, e)],
                   "X2.6 canon == word (%d,%d,%d)" % (b, e, m))
    ck(vis_pts == 252, "X2.6 visible == 252 (published r2.visible)")
    ck(len(vis_pairs) == 6, "X2.6 visible pairs == 6 (published r2.visible_pairs)")
    res["x2_visible"] = vis_pts; res["x2_visible_pairs"] = sorted(vis_pairs)

    # X2.7 quasi (2,1) structure
    b, e = 2, 1
    m = m0_6(b, e) - 2  # 10
    status, states, incs = replay(m, T6word(b, e))
    ck(status == "OK" and states[-1] == ((-3, -2), (0, 0), (4, 39), (41, 41)),
       "X2.7 prefix state @10")
    ck(sum(incs) == 180, "X2.7 prefix inc 180")
    g27 = b4log["groups"][27]
    ck(g27["anomalous_prefix"] == [[10, [[-3, -2], [0, 0], [4, 39], [41, 41]], 180]],
       "X2.7 groups[27] anomalous_prefix byte-equal")
    ck(g27["mlo"] == 10 and g27["holes"] == [11] and g27["n_ray"] == 99,
       "X2.7 groups[27] mlo/holes/n_ray")
    m = m0_6(b, e) - 1  # 11
    status, states, incs = replay(m, T6word(b, e))
    ck(status == "OK" and states[-1] == ((-3, -2), (0, 0), (4, 44)),
       "X2.7 hole state @11")
    ck(sum(incs) == inc6(b, e, m) == 120, "X2.7 hole inc-on-law 120")
    seen, par = CEN[11]
    ck(states[-1] in seen and seen[states[-1]] == 120, "X2.7 hole in census(11)")
    seen, par = CEN[10]
    ck((( -3, -2), (0, 0), (4, 39), (41, 41)) in seen
       and seen[((-3, -2), (0, 0), (4, 39), (41, 41))] == 180,
       "X2.7 prefix in census(10)")
    nray = 0
    for m in range(12, 111):
        seen, par = CEN[m]
        G = G6(2, 1, m)
        ck(G in seen and seen[G] == inc6(2, 1, m), "X2.7 ray member (%d)" % m)
        ck(canon_of(G, par) == [[i, j] for (i, j) in T6word(2, 1)],
           "X2.7 ray canon (%d)" % m)
        nray += 1
    ck(nray == 99, "X2.7 n_ray == 99")

    # X2.8 r2b analog: E1/X visibility + prefix visibility f(b,e)
    ffun = lambda b, e: -6 * b * b - 4 * b * e - 2 * e * e + 2 * b + 4 * e + 46
    e1vis = []; xvis = []
    for (b, e) in WEDGE:
        m = m0_6(b, e) - 1
        E1 = ((-1 - b, -b), (1 - e, 1 - e), (4, 4 * m))
        seen, _ = CEN[m]
        if E1 in seen:
            e1vis.append((b, e))
            ck(seen[E1] == inc6(b, e, m), "X2.8 E1 BFS inc on-law (%d,%d)" % (b, e))
        m = m0_6(b, e) - 2
        X = ((-1 - b, -b), (1 - e, 1 - e), (4, 4 * m - 1), (4 * m + 1, 4 * m + 1))
        seen, _ = CEN[m]
        if X in seen:
            xvis.append((b, e))
            ck(seen[X] == inc6(b, e, m) + 6 * m + 4 * b + 2 * e + 6,
               "X2.8 X BFS inc E1c2 (%d,%d)" % (b, e))
        # f identity
        cap = 20 * (m0_6(b, e) - 2)
        xtot = inc6(b, e, m0_6(b, e) - 2) + 6 * (m0_6(b, e) - 2) + 4 * b + 2 * e + 6
        ck(cap - xtot == ffun(b, e), "X2.8 f identity (%d,%d)" % (b, e))
        ck((X in CEN[m][0]) == (ffun(b, e) >= 0), "X2.8 X visible iff f>=0 (%d,%d)" % (b, e))
    ck(len(e1vis) == 7, "X2.8 E1 visible == 7 pairs (published e1_visible)")
    ck(e1vis == [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 1)],
       "X2.8 E1 visible pairs == expected 7 (G+D>=0 set + immortals)")
    ck(xvis == [(2, 1)], "X2.8 X visible == [(2,1)] only (published x_visible 1)")
    ck(ffun(2, 1) == 20 and ffun(3, 1) == -12, "X2.8 f(2,1)=20, f(3,1)=-12")
    for b in range(2, 41):
        for e in range(1, 21):
            ck(ffun(b + 1, e) - ffun(b, e) == -(12 * b + 4 * e + 4),
               "X2.8 df/db (%d,%d)" % (b, e))
            ck(ffun(b, e + 1) - ffun(b, e) == -(4 * b + 4 * e - 2),
               "X2.8 df/de (%d,%d)" % (b, e))
    res["x2_e1_visible"] = e1vis; res["x2_x_visible"] = xvis

    # X2.9 footprint
    def schema6(b, e):
        return [[[0, -1 - b], [0, -b]], [[0, 1 - e], [0, 1 - e]],
                [[0, 3], [1, -4 - 2 * b - e]], [[1, -2 - 2 * b - e], [4, 0]]]
    matches = []
    offwedge = 0
    for gi, g in enumerate(b4log["groups"]):
        hit = None
        for b in range(2, 13):
            for e in range(1, 12):
                if g.get("schema") == schema6(b, e):
                    hit = (b, e)
                    if e >= b: offwedge += 1
        if hit is not None:
            matches.append((gi, hit, g))
    ck(len(matches) == 6, "X2.9 footprint groups == 6 (published r3.groups)")
    ck(offwedge == 0, "X2.9 off-wedge schema matches == 0")
    for gi, (b, e), g in matches:
        tag = "X2.9 g%d (%d,%d)" % (gi, b, e)
        ck(g["canon"] == [[i, j] for (i, j) in T6word(b, e)], tag + " canon")
        ck(g["inc"] == [4 * b + 2 * e + 6, -2 * (b + 2) * (b + 2 * e + 3)],
           tag + " inc law")
        if (b, e) == (2, 1):
            ck(g["kind"] == "quasi" and g["mlo"] == 10 and g["mhi"] == 110
               and g["holes"] == [11] and g["n_ray"] == 99,
               tag + " quasi records (mlo=m0-2, holes=[m0-1])")
            ck(g["anomalous_prefix"]
               == [[10, [[-3, -2], [0, 0], [4, 39], [41, 41]], 180]],
               tag + " anomalous_prefix byte-equal")
        else:
            exp_hi = 110 if 2 * b + e <= 7 else Q6(b, e) // D6(b, e)
            ck(g["kind"] == "ray" and g["mlo"] == m0_6(b, e) and g["mhi"] == exp_hi
               and g["holes"] == [] and g["n"] == g["mhi"] - g["mlo"] + 1,
               tag + " ray records")
    ck(sorted([p for (_, p, _) in matches]) == sorted(vis_pairs),
       "X2.9 footprint pairs == census visible pairs")
    ck(pub6["r2"]["visible"] == 252 and pub6["r2"]["visible_pairs"] == 6,
       "X2.9 published r2 fields consistent")
    ck(pub6["r2b"]["e1_visible"] == 7 and pub6["r2b"]["x_visible"] == 1,
       "X2.9 published r2b fields consistent")
    ck(pub6["r3"]["groups"] == 6 and pub6["r3"]["quasi"] == 1
       and pub6["r3"]["windowed"] == 4 and pub6["r3"]["immortal"] == 2,
       "X2.9 published r3 fields consistent")
    res["x2_footprint_groups"] = len(matches)
    print("X2 B4T6: done")

    # ================= X3: quasi-uniform (K2342) =================
    # X3.1 F1 family replay
    for e in range(1, 7):
        for m in grid_ms(m0_pp(e), lo=20):
            status, states, incs = replay(m, Tppword(e))
            ck(status == "OK", "X3.1 status (e=%d,m=%d)" % (e, m))
            ck(states[-1] == Gpp(e, m), "X3.1 final (e=%d,m=%d)" % (e, m))
            ck(incs == [8 * m + 2] + [8 * m - 4 * t + 2 for t in range(1, e + 1)],
               "X3.1 per-step (e=%d,m=%d)" % (e, m))
            ck(sum(incs) == incpp(e, m), "X3.1 total (e=%d,m=%d)" % (e, m))
            ck(norm(Gpp(e, m)) - norm(W_of(m)) == incpp(e, m),
               "X3.1 norm identity (e=%d,m=%d)" % (e, m))
            ck(all(len(s) == 4 for s in states[1:]),
               "X3.1 merge-every-step 4 blocks (e=%d,m=%d)" % (e, m))
            ck(20 * m - incpp(e, m) == 2 * ((6 - 4 * e) * m + (e - 1) * (e + 1)),
               "X3.1 cap algebra (e=%d,m=%d)" % (e, m))
    # X3.2 F1 hole/prefix
    for e in range(1, 7):
        m = m0_pp(e) - 1  # e+1
        status, states, incs = replay(m, Tppword(e))
        ck(status == "OK", "X3.2 hole status (e=%d)" % e)
        ck(states[-1] == D_hole(m), "X3.2 hole state D(m) (e=%d)" % e)
        ck(incs[-1] == 4 * m + 6, "X3.2 hole last inc (e=%d)" % e)
        ck(sum(incs) == incpp(e, m), "X3.2 hole inc-on-law (e=%d)" % e)
        m = m0_pp(e) - 2  # e
        status, states, incs = replay(m, Tppword(e))
        ck(status == "OK", "X3.2 prefix status (e=%d)" % e)
        if e == 1:
            ck(states[-1] == ((-1, -1), (1, 1), (3, 3), (6, 6)),
               "X3.2 e=1 prefix state")
            ck(sum(incs) == 18 == incpp(1, 1) + 2, "X3.2 e=1 prefix total law+2")
        else:
            ck(states[-1] == P_prefix(m), "X3.2 prefix state P(m) (e=%d)" % e)
            ck(incs[-1] == 6 * m + 2, "X3.2 prefix last inc (e=%d)" % e)
            ck(sum(incs) == incpp(e, m) + 2 * e, "X3.2 prefix total law+2e (e=%d)" % e)
    # X3.3 F3 family replay
    for b in range(2, 9):
        for m in grid_ms(m0_p(b), lo=20):
            status, states, incs = replay(m, Tprime(b))
            ck(status == "OK", "X3.3 status (b=%d,m=%d)" % (b, m))
            ck(states[-1] == Gp(b, m), "X3.3 final (b=%d,m=%d)" % (b, m))
            ck(sum(incs) == incp(b, m), "X3.3 total (b=%d,m=%d)" % (b, m))
            ck(norm(Gp(b, m)) - norm(W_of(m)) == incp(b, m),
               "X3.3 norm identity (b=%d,m=%d)" % (b, m))
            exp = ([2 * m] + [2 * m] * b + [2 * m - 2 * b - 4]
                   + [2 * m - 2 * b - 4] * b + [2 * m - 4 * b - 8] * 2)
            ck(incs[:2 * b + 4] == exp,
               "X3.3 per-step head (b=%d,m=%d)" % (b, m))
    # X3.4 F3 edges
    for b in range(2, 9):
        m = m0_p(b) - 1
        status, states, incs = replay(m, Tprime(b))
        ck(status == "OK" and states[-1] == ((-1 - b, -b), (0, 1), (5, 4 * m)),
           "X3.4 hole state (b=%d)" % b)
        ck(sum(incs) == incp(b, m), "X3.4 hole inc-on-law (b=%d)" % b)
        m = m0_p(b) - 2
        status, states, incs = replay(m, Tprime(b))
        ck(status == "OK" and states[-1] == ((-1 - b, -b), (0, 1), (5, 4 * m - 1),
                                             (4 * m + 1, 4 * m + 1)),
           "X3.4 prefix state (b=%d)" % b)
        ck(sum(incs) == incp(b, m) + 16 * b + 66, "X3.4 prefix total law+16b+66 (b=%d)" % b)
        m = m0_p(b) - 3
        status, states, incs = replay(m, Tprime(b))
        ck(status == "SKIP", "X3.4 skip at m0-3 (b=%d)" % b)
        ck(len(incs) == 2 * b + 4, "X3.4 skip at (2,2) push idx 2b+4 (b=%d)" % b)
        last = states[-1]
        ck(last[2] == (3, 3), "X3.4 skip x==y==3 (b=%d)" % b)
    # X3.5 F3 footprint
    for m in grid_ms(m0_p(2), lo=20):
        ck(20 * m - incp(2, m) == 100, "X3.5 b=2 cap diff constant 100 (m=%d)" % m)
    for b, wlo, whi in [(3, 17, 33), (4, 19, 21)]:
        for m in range(m0_p(b), 111):
            seen, par = CEN[m]
            G = Gp(b, m)
            ck((G in seen) == (wlo <= m <= whi), "X3.5 b=%d window (m=%d)" % (b, m))
            if G in seen:
                ck(seen[G] == incp(b, m), "X3.5 b=%d BFS inc (m=%d)" % (b, m))
                ck(canon_of(G, par) == [[i, j] for (i, j) in Tprime(b)],
                   "X3.5 b=%d canon (m=%d)" % (b, m))
    for b in range(5, 9):
        for m in range(m0_p(b), 111):
            ck(Gp(b, m) not in CEN[m][0], "X3.5 b=%d empty (m=%d)" % (b, m))
    for m in range(15, 111):
        seen, par = CEN[m]
        G = Gp(2, m)
        ck(G in seen and seen[G] == incp(2, m), "X3.5 b=2 quasi ray (m=%d)" % m)
    # groups[55]/[124]/[200] byte-equal
    g55 = b4log["groups"][55]; g124 = b4log["groups"][124]; g200 = b4log["groups"][200]
    ck(g55["canon"] == [[i, j] for (i, j) in Tprime(2)], "X3.5 g55 canon == T'(2)")
    ck(g55["schema"] == [[[0, -3], [0, -2]], [[0, 0], [0, 1]],
                         [[0, 4], [1, -11]], [[1, -9], [4, 0]]], "X3.5 g55 schema")
    ck(g55["inc"] == [20, -100], "X3.5 g55 inc law")
    ck(g55["mlo"] == 13 and g55["mhi"] == 110 and g55["holes"] == [14]
       and g55["n_ray"] == 96 and g55["kind"] == "quasi", "X3.5 g55 quasi records")
    ck(g55["anomalous_prefix"] == [[13, [[-3, -2], [0, 1], [5, 51], [53, 53]], 258]],
       "X3.5 g55 anomalous_prefix byte-equal")
    ck(g124["canon"] == [[i, j] for (i, j) in Tprime(3)], "X3.5 g124 canon == T'(3)")
    ck(g124["inc"] == [24, -132] and g124["mlo"] == 17 and g124["mhi"] == 33
       and g124["holes"] == [] and g124["kind"] == "ray", "X3.5 g124 ray records")
    ck(g200["canon"] == [[i, j] for (i, j) in Tprime(4)], "X3.5 g200 canon == T'(4)")
    ck(g200["inc"] == [28, -168] and g200["mlo"] == 19 and g200["mhi"] == 21
       and g200["holes"] == [] and g200["kind"] == "ray", "X3.5 g200 ray records")
    # T'(b) canon absent for b in [5,8]
    for b in range(5, 9):
        w = [[i, j] for (i, j) in Tprime(b)]
        ck(all(g["canon"] != w for g in b4log["groups"]), "X3.5 T'(%d) canon absent" % b)
    # X3.6 F1 footprint
    for m in grid_ms(3, lo=20):
        ck(20 * m - incpp(1, m) == 4 * m, "X3.6 e=1 cap diff 4m (m=%d)" % m)
    for e in range(2, 13):
        for m in range(m0_pp(e), 1001):
            ck(incpp(e, m) > 20 * m, "X3.6 e=%d empty (m=%d)" % (e, m))
    g1 = b4log["groups"][1]
    ck(g1["canon"] == [[0, 1], [1, 2]], "X3.6 g1 canon == T''(1)")
    ck(g1["schema"] == [[[0, -1], [0, 0]], [[0, 2], [1, -1]],
                        [[1, 1], [4, -2]], [[4, 0], [4, 1]]], "X3.6 g1 schema")
    ck(g1["inc"] == [16, 0] and g1["mlo"] == 1 and g1["mhi"] == 110
       and g1["holes"] == [2] and g1["n_ray"] == 108 and g1["kind"] == "quasi",
       "X3.6 g1 quasi records")
    ck(g1["anomalous_prefix"] == [[1, [[-1, -1], [1, 1], [3, 3], [6, 6]], 18]],
       "X3.6 g1 anomalous_prefix byte-equal")
    for e in range(2, 13):
        w = [[i, j] for (i, j) in Tppword(e)]
        ck(all(g["canon"] != w for g in b4log["groups"]), "X3.6 T''(%d) canon absent" % e)
    # X3.7 uniformity C2 over the 3 quasi groups
    for gi, m0 in [(1, 3), (27, 12), (55, 15)]:
        g = b4log["groups"][gi]
        ck(g["mlo"] == m0 - 2, "X3.7 g%d mlo == m0-2" % gi)
        ck(g["holes"] == [m0 - 1], "X3.7 g%d holes == [m0-1]" % gi)
        ck(g["n_ray"] == 110 - m0 + 1, "X3.7 g%d n_ray == 110-m0+1" % gi)
        ck(g["kind"] == "quasi", "X3.7 g%d kind quasi" % gi)
    # quasi iff prefix visible (margins)
    gfun = lambda e: -6 * e * e + 10 * e - 2
    hfun = lambda e: -6 * e * e + 4 * e + 10
    f3fun = lambda b: -6 * b * b - 14 * b + 54
    for e in range(1, 13):
        if e >= 2:
            m = e
            ck(20 * m - (incpp(e, m) + 2 * e) == gfun(e), "X3.7 g identity (e=%d)" % e)
        ck(20 * (e + 1) - (6 * (e + 1) ** 2 + 4 * (e + 1)) == hfun(e),
           "X3.7 h identity (e=%d)" % e)
        if e < 12:
            ck(gfun(e + 1) - gfun(e) == -12 * e + 4, "X3.7 g decreasing (e=%d)" % e)
            ck(hfun(e + 1) - hfun(e) == -12 * e - 2, "X3.7 h decreasing (e=%d)" % e)
    ck(gfun(1) == 2 and gfun(2) == -6, "X3.7 g(1)=2, g(2)=-6")
    ck(hfun(1) == 8 and hfun(2) == -6, "X3.7 h(1)=8, h(2)=-6")
    for b in range(2, 9):
        m = m0_p(b) - 2
        ck(20 * m - (incp(b, m) + 16 * b + 66) == f3fun(b), "X3.7 f3 identity (b=%d)" % b)
    ck(f3fun(2) == 2 and f3fun(3) == -42, "X3.7 f3(2)=2, f3(3)=-42")
    for b in range(2, 12):
        ck(f3fun(b + 1) - f3fun(b) == -(12 * b + 20), "X3.7 f3 decreasing (b=%d)" % b)
    print("X3 quasi-uniform: done")

    # ================= X4: F1 (K2343) =================
    pts = 0
    for e in range(1, 9):
        for m in grid_ms(m0_pp(e)):
            status, states, incs = replay(m, Tppword(e))
            ck(status == "OK", "X4.1 status (e=%d,m=%d)" % (e, m))
            ck(states[-1] == Gpp(e, m), "X4.1 final (e=%d,m=%d)" % (e, m))
            ck(incs == [8 * m + 2] + [8 * m - 4 * t + 2 for t in range(1, e + 1)],
               "X4.1 per-step (e=%d,m=%d)" % (e, m))
            ck(sum(incs) == incpp(e, m), "X4.1 total (e=%d,m=%d)" % (e, m))
            ck(norm(Gpp(e, m)) - norm(W_of(m)) == incpp(e, m),
               "X4.1 norm identity (e=%d,m=%d)" % (e, m))
            ck(all(valid_state(s) for s in states), "X4.1 valid (e=%d,m=%d)" % (e, m))
            ck(all(t >= 6 for t in incs), "X4.1 inc>=6 (e=%d,m=%d)" % (e, m))
            pts += 1
    ck(pts == 272, "X4.1 grid points == 272 (published r1.points)")
    res["x4_replay_points"] = pts
    # X4.2 hole/prefix for e in [1,8] (same as X3.2 extended)
    for e in range(1, 9):
        m = m0_pp(e) - 1
        status, states, incs = replay(m, Tppword(e))
        ck(status == "OK" and states[-1] == D_hole(m), "X4.2 hole (e=%d)" % e)
        ck(sum(incs) == incpp(e, m) and incs[-1] == 4 * m + 6, "X4.2 hole inc (e=%d)" % e)
        m = m0_pp(e) - 2
        status, states, incs = replay(m, Tppword(e))
        ck(status == "OK", "X4.2 prefix status (e=%d)" % e)
        if e == 1:
            ck(states[-1] == ((-1, -1), (1, 1), (3, 3), (6, 6)) and sum(incs) == 18,
               "X4.2 e=1 prefix")
        else:
            ck(states[-1] == P_prefix(m) and sum(incs) == incpp(e, m) + 2 * e
               and incs[-1] == 6 * m + 2, "X4.2 prefix (e=%d)" % e)
    # X4.4 immortality / empty windows
    for m in range(3, 1001):
        ck(incpp(1, m) <= 20 * m, "X4.4 e=1 oracle (m=%d)" % m)
    # (e>=2 emptiness already swept in X3.6 over m in [m0,1000])
    # X4.6 E2 sub-prefix
    for e in range(2, 13):
        for m in range(1, e):
            status, states, incs = replay(m, Tppword(e))
            start = 2 if m <= 2 else m - 1
            # the word may stall AFTER the escape point (the family is longer
            # than small m supports); what E2 needs is that the path reaches
            # and passes the escape push:
            ck(len(incs) > start,
               "X4.6 path reaches the escape push (e=%d,m=%d)" % (e, m))
            cum = []
            t = 0
            for v in incs:
                t += v; cum.append(t)
            for idx in range(start, len(cum)):
                ck(cum[idx] > 20 * m, "X4.6 escape (e=%d,m=%d,idx=%d)" % (e, m, idx))
            for idx in range(start + 1, len(incs)):
                ck(incs[idx] >= 6, "X4.6 later steps >=6 (e=%d,m=%d,idx=%d)" % (e, m, idx))
            if m == 1:
                ck(cum[1] == 18 and states[2] == ((-1, -1), (1, 1), (3, 3), (6, 6)),
                   "X4.6 m=1: e=1 prefix state mid-path, cum 18")
                ck(cum[2] == 24, "X4.6 m=1 cumulative 24 at the escape push")
            elif m == 2:
                ck(cum[1] == 32 and states[2] == D_hole(2),
                   "X4.6 m=2 E1 push -> D(2), cum 32")
                ck(cum[2] == 46, "X4.6 m=2 cumulative 46 at E1b")
            else:
                ck(cum[m - 1] == 6 * m * m + 4 * m,
                   "X4.6 E1 cumulative 6m^2+4m (m=%d)" % m)
                ck(states[m] == D_hole(m), "X4.6 E1 state == D(m) (m=%d)" % m)
    # X4.7 R2 footprint
    kept1 = 0
    seen, _ = CEN[1]
    st1 = ((-1, -1), (1, 1), (3, 3), (6, 6))
    ck(st1 in seen and seen[st1] == 18, "X4.7 e=1 prefix kept @1")
    seen, _ = CEN[2]
    ck(D_hole(2) in seen and seen[D_hole(2)] == 32, "X4.7 e=1 hole kept @2")
    for m in range(3, 111):
        seen, par = CEN[m]
        G = Gpp(1, m)
        ck(G in seen and seen[G] == incpp(1, m), "X4.7 e=1 ray kept (m=%d)" % m)
        ck(canon_of(G, par) == [[0, 1], [1, 2]], "X4.7 e=1 canon (m=%d)" % m)
        kept1 += 1
    ck(kept1 == 108, "X4.7 e=1 kept at every m in [3,110]")
    ge2kept = 0
    for e in range(2, 13):
        for m in range(m0_pp(e), 111):
            ck(Gpp(e, m) not in CEN[m][0], "X4.7 e=%d ray never kept (m=%d)" % (e, m))
        ck(D_hole(e + 1) not in CEN[e + 1][0], "X4.7 e=%d hole never kept" % e)
        ck(P_prefix(e) not in CEN[e][0], "X4.7 e=%d prefix never kept" % e)
    ck(ge2kept == 0, "X4.7 e>=2 kept == 0 (published r2)")
    # X4.8 R3
    ck(pubF1["r1"]["points"] == 272 and pubF1["r1"]["mismatches"] == 0,
       "X4.8 published r1 fields consistent")
    ck(pubF1["r2"]["e1_kept_all"] is True and pubF1["r2"]["e_ge2_kept"] == 0,
       "X4.8 published r2 fields consistent")
    ck(pubF1["r3"]["absent_e"] == [2, 12] and pubF1["r3"]["groups1_tied"] is True,
       "X4.8 published r3 fields consistent")
    print("X4 F1: done")

    # ================= verdict =================
    res["checks"] = CHECKS
    res["failures"] = FAILS
    res["published_kit_checks"] = {
        "b4t7": pub7["checks"], "b4t6": pub6["checks"],
        "quasi": json.load(open(os.path.join(QUASI, "output/quasi_uniform_output.json")))["checks"],
        "f1": pubF1["checks"],
    }
    out = os.path.join(KIT, "output", "xcheck_output.json")
    with open(out, "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print("checks:", CHECKS, "failures:", len(FAILS))
    if FAILS:
        print("XCHECK1645Z_FAIL")
        sys.exit(1)
    print("XCHECK1645Z_OK checks=%d" % CHECKS)

if __name__ == "__main__":
    main()
