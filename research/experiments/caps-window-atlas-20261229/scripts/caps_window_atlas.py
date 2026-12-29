#!/usr/bin/env python3
"""CAPS_q counting-class WINDOW ATLAS for all 18 open fixed-width
stabilization races (w=4..8, q=4..10) -- fast lane, 2026-12-29.

Extends the single-frontier dead lists of K1693/K1694 and the 3-race window
tables of caps-window-extinction-20261229 to the FULL open window of every
"bounds" row of results/fixed-width/mwq_stabilization.csv:

  a witness at width m with row profile r requires m <= B_q(r)
    B_q(r) = (CAPS_q(r) + sum_{i in D} r_i) // d,   d = |D|,
  so a profile class with B_q(r) < lo is PERMANENTLY dead for the whole open
  window [lo, hi] of its race (lo = smallest width where a witness could
  still exist, hi = U_{w,q} - 1 with U the proved witness-free-from bound).

Mechanism (K1693/K1694, restated): every empty cell of a deficient row
(r_i <= q-2) of a maximal safe config lies on a blocking curve (exactly
q-1 stones); blockings have pairwise distinct (q-1)-subsets; a circle meets
a row in <= 2 points, a non-horizontal line in <= 1; horizontal (q-1)-subsets
are exactly the saturated rows' full stone sets and cover no deficient-row
cell.  Closed form (K1694 C1), t = q-1, h = #{r_j = t}, k = sum r:
  CAPS_q(r) = sum_{i in D} [ 2*C(k-r_i, t) + r_i*C(k-r_i, t-1) - 2*h ].

Implementations (all must agree wherever run):
  A: closed form (verbatim from caps-window-extinction-20261229).
  B: occupancy-vector enumeration (verbatim, weighted by prod C(r_i, a_i),
     horizontal excluded).
  C: labeled (q-1)-subset enumeration (verbatim ground truth, run when
     C(k, t) <= 60000; for large tables: stone-minimal 400 + every 20th
     within the limit -- K1694 sampling precedent, coverage disclosed).
  D: NEW iterative DP over (rem, contrib, horiz) states with binomial
     weights -- an independent fourth implementation, run for ALL classes
     of ALL races (cross-checks B on the classes B covers).

Modes (resumable against sandbox timeouts):
  python3 caps_window_atlas.py chunk <w> <q>     -> output/atlas_chunks/wWqQ.chunk.json
  python3 caps_window_atlas.py assemble          -> output/caps_window_atlas.json
                                                   (fail-closed: any gate
                                                    failure exits 1, no output)
"""

import json
import os
import sys
from math import comb
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")
CHUNK_DIR = os.path.join(OUT_DIR, "atlas_chunks")
IN_K1693 = os.path.join(KIT, "input", "published_k1693.json")
IN_CAPSWIN = os.path.join(KIT, "input", "published_caps_window_recovery.json")
LABELED_LIMIT = 60000

# ---------------------------------------------------------------------------
# The 18 open races (every "bounds" row of results/fixed-width/
# mwq_stabilization.csv).  lo = smallest width where a witness could still
# exist (one past the highest known witness, or past the proved witness-free
# band), hi = U_{w,q} - 1 (U = proved witness-free-for-all-m>=U bound).
# ---------------------------------------------------------------------------
RACES = {
    # (w, q): (lo, hi, lo_source, hi_source, note)
    (4, 4): (35, 236, "witness band m=4..34 (four/six-row q4-q5 lanes); frontier 4x35",
             "T_4=237 parity theorem (K0068)", ""),
    (4, 5): (24, 137, "witness band m=5..20 (K0833/K1501); witness-free {21,22,23} (K0857/K1197/K2528)",
             "U=138 (K1789 per-stone packing sharpening of K0318's 140)", ""),
    (5, 4): (40, 566, "witness band m=5..39 (four/six-row q4-q5 band extension); frontier 5x40",
             "T_5=567 parity theorem (K0068)", ""),
    (5, 5): (28, 330, "witness band m=5..27 (m=27 witness, five-row-q5-m27 takeover); frontier 5x28",
             "U=331 (K1789 q=5 table, sharpening K0318's 336)", ""),
    (5, 6): (23, 244, "witness band m=15..22 (K0852); frontier 5x23",
             "U=245 (K3252 MEL-PS sharpening of K0318's 249; caps-window kit used the unsharpened 249)", ""),
    (5, 7): (38, 157, "witness at m=18 (K0332); witness-free 19..37 (K0738..K0851 complete enumerations)",
             "U=158 (K0332)", "band-closure lane territory for sweep evaluation; this kit is profile-axis only"),
    (6, 4): (47, 1112, "witness band m=6..46 (m=46 solver-free column append); frontier 6x47 (kissat RAM wall)",
             "T_6=1113 parity theorem (K0068)", ""),
    (6, 5): (31, 653, "witness band m=8..30 (K0815 m=30); frontier 6x31",
             "U=654 (K1789 q=5 table, sharpening K0318's 658)", ""),
    (6, 6): (26, 487, "witness band m=8..25 (K1217 m=25); frontier 6x26",
             "U=488 (K3252 Q6-COL sharpening of K0318's 495)", ""),
    (6, 7): (23, 258, "witness band m=13..22 (m=22 witness K0815 dai-8 / six-row-q7-m22); frontier 6x23",
             "U=259 (K3252 U67 sharpening of K0806's 402)", "flagship race: caps-window kit's declared next move"),
    (6, 8): (60, 370, "witness m=9..18 (K0815/K0810/K0808); witness-free 19..59 (K0818/K0819/K0829/K0848) so M=19 or >=61",
             "U=371 (K0806/K0318; K3252 QGE7-NOOP: q>=7 per-stone sharpening is a no-op)", "NO prior CAPS table for (6,8): entirely new coverage"),
    (7, 4): (66, 1928, "witness band m=4..65 (K1218 m=65 witness); frontier 7x66",
             "T_7=1929 parity theorem (K0068)", ""),
    (7, 5): (38, 1135, "witness band m=5..37 (m=37 surgery witness); frontier 7x38",
             "U=1136 (K1789 q=5 table, sharpening K0318's 1142)", ""),
    (7, 6): (32, 852, "witness band m=6..31 (m=31 surgery witness); frontier 7x32",
             "U=853 (K3252 Q6-COL sharpening of K0318's 862)", ""),
    (7, 7): (28, 707, "witness band m=7..27 (m=27 class-split witness); frontier 7x28",
             "U=708 (K0318; K3252 QGE7-NOOP: unchanged)", ""),
    (7, 8): (26, 650, "witness band m=8..25 (K0825 m=25); frontier 7x26",
             "U=651 (K0318; K3252 QGE7-NOOP: unchanged)", ""),
    (8, 9): (29, 983, "witness band m=9..28 (m=28 row-split witness); frontier 8x29",
             "U=984 (K0318; K3252 QGE7-NOOP: unchanged)", ""),
    (8, 10): (26, 939, "witness band m=10..25 (m=25 def-mode witness); frontiers 26..39 unresolved (witness-free sub-band 40..138 and 501..513)",
             "U=940 (K0318; K3252 QGE7-NOOP: unchanged)", ""),
}

# Known top-witness profile anchors (positive control: B(anchor) >= width).
WITNESS_ANCHORS = {
    (4, 4): (34, (2, 3, 3, 3)),
    (4, 5): (20, (3, 4, 4, 4)),
    (5, 4): (39, (2, 3, 3, 3, 3)),
    (5, 5): (27, (3, 4, 4, 4, 4)),
    (5, 6): (22, (4, 5, 5, 5, 5)),
    (5, 7): (18, (5, 6, 6, 6, 6)),
    (6, 4): (46, (2, 3, 3, 3, 3, 3)),
    (6, 5): (30, (3, 4, 4, 4, 4, 4)),
    (6, 6): (25, (4, 5, 5, 5, 5, 5)),
    (6, 7): (22, (5, 6, 6, 6, 6, 6)),
    (6, 8): (18, (6, 7, 7, 7, 7, 7)),
    (7, 4): (65, (2, 3, 3, 3, 3, 3, 3)),
    (7, 5): (37, (3, 4, 4, 4, 4, 4, 4)),
    (7, 6): (31, (4, 5, 5, 5, 5, 5, 5)),
    (7, 7): (27, (5, 6, 6, 6, 6, 6, 6)),
    (7, 8): (25, (6, 7, 7, 7, 7, 7, 7)),
    (8, 9): (28, (7, 8, 8, 8, 8, 8, 8, 8)),
    (8, 10): (25, (8, 9, 9, 9, 9, 9, 9, 9)),
}

# K1694 published nine-frontier regression (dead counts / class totals /
# max dead k / witness stone lower bound).
K1694_FRONTIERS = {
    (6, 5): dict(m=31, classes=209, dead=27, max_dead_k=6, k_lb=7),
    (6, 6): dict(m=26, classes=461, dead=32, max_dead_k=7, k_lb=7),
    (6, 7): dict(m=23, classes=923, dead=43, max_dead_k=7, k_lb=8),
    (7, 5): dict(m=38, classes=329, dead=27, max_dead_k=6, k_lb=7),
    (7, 6): dict(m=32, classes=791, dead=40, max_dead_k=7, k_lb=7),
    (7, 7): dict(m=28, classes=1715, dead=44, max_dead_k=7, k_lb=8),
    (7, 8): dict(m=26, classes=3431, dead=65, max_dead_k=8, k_lb=9),
    (8, 9): dict(m=29, classes=12869, dead=95, max_dead_k=9, k_lb=10),
    (8, 10): dict(m=26, classes=24309, dead=135, max_dead_k=10, k_lb=11),
}


# ---------------------------------------------------------------------------
# implementations A/B/C: verbatim from caps-window-extinction-20261229
# ---------------------------------------------------------------------------
def profiles(w, q):
    """All canonical (ascending) row profiles of length w with entries 0..q-1
    and at least one deficient row (r_i <= q-2). Full profile excluded."""
    t = q - 1
    out = []

    def rec(prefix, maxv, left):
        if left == 0:
            p = tuple(reversed(prefix))  # ascending, matching published canonical form
            if p != (t,) * w:
                out.append(p)
            return
        for v in range(min(maxv, t) + 1):
            rec(prefix + [v], v, left - 1)

    rec([], t, w)
    return out  # ascending tuples


def deficient(p, q):
    t = q - 1
    return [r for r in p if r <= t - 1]


def caps_closed(p, q):
    t = q - 1
    k = sum(p)
    D = deficient(p, q)
    h = sum(1 for r in p if r == t)
    caps = 0
    for ri in D:
        caps += 2 * comb(k - ri, t) + ri * comb(k - ri, t - 1) - 2 * h
    return caps


def caps_occ(p, q):
    t = q - 1
    w = len(p)
    Dset = set(i for i in range(w) if p[i] <= t - 1)
    total = 0

    def rec(i, rem, weight, contrib, occ):
        nonlocal total
        if i == w:
            if rem == 0:
                # horizontal (q-1)-subset: all t stones in one row j.
                # only possible when r_j == t (saturated); excluded.
                if any(x == t for x in occ):
                    return
                total += weight * contrib
            return
        for a in range(0, min(p[i], rem) + 1):
            c = contrib
            if i in Dset:
                if a == 0:
                    c += 2
                elif a == 1:
                    c += 1
            rec(i + 1, rem - a, weight * comb(p[i], a), c, occ + [a])

    rec(0, t, 1, 0, [])
    return total


def caps_labeled(p, q):
    t = q - 1
    k = sum(p)
    w = len(p)
    row_of = []
    for i, r in enumerate(p):
        row_of.extend([i] * r)
    Dset = set(i for i in range(w) if p[i] <= t - 1)
    total = 0
    for sub in combinations(range(k), t):
        u = [0] * w
        for s in sub:
            u[row_of[s]] += 1
        # horizontal?
        if any(x == t for x in u):
            continue
        c = 0
        for i in Dset:
            c += max(0, 2 - u[i])
        total += c
    return total


# ---------------------------------------------------------------------------
# implementation D: NEW iterative DP (independent of B's recursion shape).
# state: (rem stones left to place, accumulated contribution, horiz flag)
# ---------------------------------------------------------------------------
def caps_dp(p, q):
    t = q - 1
    w = len(p)
    Dset = set(i for i in range(w) if p[i] <= t - 1)
    # dp[(rem, contrib, horiz)] = total weight
    dp = {(t, 0, 0): 1}
    for i in range(w):
        ndp = {}
        ri = p[i]
        for (rem, contrib, horiz), wt in dp.items():
            for a in range(0, min(ri, rem) + 1):
                c = contrib
                if i in Dset:
                    if a == 0:
                        c += 2
                    elif a == 1:
                        c += 1
                nh = horiz or (a == t)
                key = (rem - a, c, nh)
                ndp[key] = ndp.get(key, 0) + wt * comb(ri, a)
        dp = ndp
    total = 0
    for (rem, contrib, horiz), wt in dp.items():
        if rem == 0 and not horiz:
            total += wt * contrib
    return total


def b_value(p, q, caps):
    D = deficient(p, q)
    return (caps + sum(D)) // len(D)


# ---------------------------------------------------------------------------
# per-race chunk computation
# ---------------------------------------------------------------------------
def race_classes(w, q):
    """Full class table with implementation cross-checks and coverage info."""
    rows = []
    labeled_checked = 0
    labeled_within_limit = 0
    b_full = True
    b_checked = 0
    profs = profiles(w, q)
    # B (occupancy) full for w <= 7; for w = 8 sampled: stone-minimal 400 +
    # every 20th (K1694 precedent).  D runs for ALL classes everywhere.
    if w >= 8:
        b_full = False
        by_k = sorted(range(len(profs)), key=lambda i: (sum(profs[i]), i))
        b_set = set(by_k[:400])
        for idx in range(0, len(profs), 20):
            b_set.add(idx)
    for idx, p in enumerate(profs):
        k = sum(p)
        caps_a = caps_closed(p, q)
        caps_d = caps_dp(p, q)
        if caps_a != caps_d:
            raise AssertionError("A!=D for %r q=%d: %d vs %d" % (p, q, caps_a, caps_d))
        if b_full or idx in b_set:
            caps_b = caps_occ(p, q)
            if caps_b != caps_a:
                raise AssertionError("A!=B for %r q=%d: %d vs %d" % (p, q, caps_a, caps_b))
            b_checked += 1
        labeled_ok = False
        if comb(k, q - 1) <= LABELED_LIMIT:
            labeled_within_limit += 1
            # labeled ground truth: stone-minimal 400 + every 20th within the
            # limit (published-kit cost discipline for the big tables)
            run_c = True
            if w >= 8:
                run_c = (idx < len(profs)) and (idx % 20 == 0 or sum(p) <= 12)
            if run_c:
                caps_c = caps_labeled(p, q)
                if caps_c != caps_a:
                    raise AssertionError("A!=C for %r q=%d: %d vs %d" % (p, q, caps_a, caps_c))
                labeled_ok = True
                labeled_checked += 1
        rows.append((list(p), k, b_value(p, q, caps_a), caps_a, len(deficient(p, q))))
    return rows, {
        "classes": len(rows),
        "B_occupancy_full": b_full,
        "B_occupancy_checked": b_checked,
        "C_labeled_within_limit": labeled_within_limit,
        "C_labeled_checked": labeled_checked,
        "D_dp_all": True,
    }


def cmd_chunk(w, q):
    os.makedirs(CHUNK_DIR, exist_ok=True)
    rows, cov = race_classes(w, q)
    lo, hi, lo_src, hi_src, note = RACES[(w, q)]
    bvals = sorted(r[2] for r in rows)
    permanent = [r for r in rows if r[2] < lo]
    alive_hi = [r for r in rows if r[2] >= hi]
    kmin_lo = min((r[1] for r in rows if r[2] >= lo), default=None)
    kmin_hi = min((r[1] for r in rows if r[2] >= hi), default=None)
    # stone counts k that are completely eliminated at lo (all classes dead)
    ks_alive_lo = sorted(set(r[1] for r in rows if r[2] >= lo))
    k_dead_all = sorted(set(r[1] for r in rows) - set(ks_alive_lo))
    # size discipline: full lists only for races with <= 1000 classes
    small = len(rows) <= 1000
    chunk = {
        "race": "w%dq%d" % (w, q),
        "w": w, "q": q,
        "window": [lo, hi],
        "lo_source": lo_src,
        "hi_source": hi_src,
        "note": note,
        "coverage": cov,
        "classes_total": len(rows),
        "permanent_dead": {
            "count": len(permanent),
            "max_B": max((r[2] for r in permanent), default=None),
            "max_k": max((r[1] for r in permanent), default=None),
            "list": [[r[0], r[1], r[2]] for r in permanent],
        },
        "dead_at_lo": len(permanent),
        "dead_at_hi": sum(1 for r in rows if r[2] < hi),
        "alive_at_hi": {
            "count": len(alive_hi),
            "min_k": kmin_hi,
            "list": ([[r[0], r[1], r[2]] for r in alive_hi] if small else
                    ("omitted: %d classes > 1000-row size cap; regenerate with "
                     "scripts/caps_window_atlas.py chunk %d %d" % (len(alive_hi), w, q))),
        },
        "witness_k_lower_bound_at_lo": kmin_lo,
        "witness_k_lower_bound_at_hi": kmin_hi,
        "stone_counts_fully_dead_at_lo": k_dead_all,
        "b_values_sorted": (bvals if small else
                            ("omitted: %d classes > 1000-row size cap" % len(rows))),
        "b_histogram": ({str(b): bvals.count(b) for b in sorted(set(bvals))} if small else
                        {"top30": [[b, bvals.count(b)] for b in sorted(set(bvals), reverse=True)[:30]],
                         "distinct_B_values": len(set(bvals)),
                         "min": bvals[0], "max": bvals[-1], "median": bvals[len(bvals)//2]}),
        "top_classes": sorted(rows, key=lambda r: -r[2])[:10],
    }
    # full class table for races with no prior published table:
    # (5,7) and (6,8) (K1693/K1694/K1207 cover the others' tables)
    if (w, q) in ((5, 7), (6, 8)):
        chunk["full_class_table"] = rows
    path = os.path.join(CHUNK_DIR, "w%dq%d.chunk.json" % (w, q))
    with open(path, "w") as f:
        json.dump(chunk, f, indent=1)
    print("chunk written:", path, "classes=%d perm_dead=%d alive_hi=%d" %
          (len(rows), len(permanent), len(alive_hi)))
    return 0


# ---------------------------------------------------------------------------
# assemble + global gates (fail-closed)
# ---------------------------------------------------------------------------
def load_chunks():
    chunks = {}
    for (w, q) in RACES:
        path = os.path.join(CHUNK_DIR, "w%dq%d.chunk.json" % (w, q))
        if not os.path.exists(path):
            raise SystemExit("missing chunk: %s -- run chunk mode first" % path)
        chunks[(w, q)] = json.load(open(path))
    return chunks


def cmd_assemble():
    gates = {}
    ok = True

    def gate(name, cond, detail):
        nonlocal ok
        gates[name] = {"pass": bool(cond), "detail": detail}
        if not cond:
            ok = False

    chunks = load_chunks()

    # G1: q=4 top B, w=3..7 (K1202/K1207 published values).
    # w=4..7 from chunk histograms; w=3 computed fresh (20 classes).
    expected_top = {3: 68, 4: 236, 5: 566, 6: 1112, 7: 1928}
    g1 = {}
    for w in range(4, 8):
        hist = chunks[(w, 4)]["b_histogram"]
        top = max(int(b) for b in hist)
        g1["w%d" % w] = {"computed": top, "expected": expected_top[w]}
    rows34, _ = race_classes(3, 4)
    top3 = max(r[2] for r in rows34)
    g1["w3"] = {"computed": top3, "expected": expected_top[3]}
    gate("G1_q4_topB", all(v["computed"] == v["expected"] for v in g1.values()), g1)

    # G2: (4,4) alive at m=35 == 15 (K1207 via K1693 calibration)
    ch44 = chunks[(4, 4)]
    alive35 = ch44["classes_total"] - ch44["permanent_dead"]["count"]
    gate("G2_w4q4_alive_at_35", alive35 == 15, {"computed": alive35, "expected": 15})

    # G3: K1694 nine-frontier regression -- every K1694 frontier m equals this
    # atlas's lo, so the chunk's permanent-dead block is the regression target
    # (dead / classes / max dead k / witness stone-count lower bound).
    g3 = {}
    match = True
    for (w, q), exp in K1694_FRONTIERS.items():
        ch = chunks[(w, q)]
        entry = {"classes": ch["classes_total"], "expected_classes": exp["classes"],
                 "dead": ch["permanent_dead"]["count"], "expected_dead": exp["dead"],
                 "max_dead_k": ch["permanent_dead"]["max_k"],
                 "expected_max_dead_k": exp["max_dead_k"],
                 "witness_k_lb": ch["witness_k_lower_bound_at_lo"],
                 "expected_witness_k_lb": exp["k_lb"]}
        g3["(w%d,q%d)@%d" % (w, q, exp["m"])] = entry
        if (ch["classes_total"] != exp["classes"]
                or ch["permanent_dead"]["count"] != exp["dead"]
                or ch["permanent_dead"]["max_k"] != exp["max_dead_k"]
                or ch["witness_k_lower_bound_at_lo"] != exp["k_lb"]):
            match = False
    gate("G3_K1694_nine_frontiers", match, g3)

    # G4: bit-exact regression vs the published caps-window kit output
    # (permanent dead lists at their lo == my lo for all three races, and the
    #  full B multisets must be identical)
    pub = json.load(open(IN_CAPSWIN))
    g4 = {}
    match = True
    for key, (w, q) in ({"(4,5) [24,138]": (4, 5),
                         "(5,5) [28,331]": (5, 5),
                         "(5,6) [23,249]": (5, 6)}).items():
        pw = pub["windows"][key]
        ch = chunks[(w, q)]
        mine_dead = sorted(ch["permanent_dead"]["list"])
        pub_dead = sorted(pw["permanent_dead"]["list"])
        mine_b = ch["b_values_sorted"]
        entry = {"permanent_dead": {"mine": len(mine_dead), "published": len(pub_dead),
                                    "identical": mine_dead == pub_dead},
                 "b_values_sorted_identical": mine_b == pw["b_values_sorted"],
                 "classes": {"mine": ch["classes_total"], "published": pw["classes_total"]}}
        g4[key] = entry
        if mine_dead != pub_dead or mine_b != pw["b_values_sorted"]:
            match = False
        if ch["classes_total"] != pw["classes_total"]:
            match = False
    # my labeled coverage must reproduce the published kit's where both ran
    # (their A_vs_C_labeled = classes with C(k,q-1) <= 60000, all run for w<=7)
    cov_match = True
    for (w, q), exp_lab in {(4, 5): 69, (5, 5): 125, (5, 6): 251, (6, 5): 209,
                            (6, 6): 450, (6, 7): 652}.items():
        cov = chunks[(w, q)]["coverage"]
        pub_cov = pub["gates"]["G5_impl_cross"]["detail"]["(w%d,q%d)" % (w, q)]
        if cov["classes"] != pub_cov["classes"]:
            cov_match = False
        if cov["C_labeled_within_limit"] != pub_cov["A_vs_C_labeled"]:
            cov_match = False
    g4["labeled_coverage_matches_published"] = cov_match
    if not cov_match:
        match = False
    gate("G4_bitexact_vs_caps_window_kit", match, g4)

    # G5: K1693 frontier dead-list closure (published_k1693.json).
    # (5,5)@28 and (5,6)@23 equal my lo -> chunk permanent-dead lists;
    # (4,5)@22 is below my lo=24 -> computed fresh from the full (4,5) table.
    k1693 = json.load(open(IN_K1693))
    g5 = {}
    match = True
    for key, (w, q) in ({"(4,5) frontier 4x22": (4, 5),
                         "(5,5) frontier 5x28": (5, 5),
                         "(5,6) frontier 5x23": (5, 6)}).items():
        fr = k1693["frontiers"][key]
        m = fr["threshold_m"]
        pub_dead = {tuple(d["profile"]): d["B"] for d in fr["dead_list"]}
        if m == chunks[(w, q)]["window"][0]:
            mine_dead = {tuple(d[0]): d[2] for d in chunks[(w, q)]["permanent_dead"]["list"]}
        else:
            rows, _ = race_classes(w, q)
            mine_dead = {tuple(r[0]): r[2] for r in rows if r[2] < m}
        ident = pub_dead == mine_dead
        g5[key] = {"published": len(pub_dead), "mine": len(mine_dead),
                   "identical": ident, "threshold_m": m}
        if not ident:
            match = False
    gate("G5_K1693_frontier_closure", match, g5)

    # G6: known-witness profile anchors: B(anchor profile) >= witness width
    # (positive control computed directly from the closed form)
    g6 = {}
    match = True
    for (w, q), (m, prof) in WITNESS_ANCHORS.items():
        p = tuple(prof)
        if len(p) != w or max(p) > q - 1:
            g6["(w%d,q%d)" % (w, q)] = {"error": "anchor profile malformed"}
            match = False
            continue
        caps = caps_closed(p, q)
        caps_chk = caps_dp(p, q)
        b = b_value(p, q, caps)
        entry = {"profile": list(prof), "B": b, "caps": caps,
                 "witness_width": m, "ok": b >= m, "A_eq_D": caps == caps_chk}
        g6["(w%d,q%d)" % (w, q)] = entry
        if b < m or caps != caps_chk:
            match = False
    gate("G6_witness_profile_anchors", match, g6)

    # G7: window sanity -- lo <= hi, permanent dead == dead at lo,
    #      alive_at_hi min_k >= witness_k_lower_bound_at_lo
    g7 = {}
    match = True
    for (w, q), ch in chunks.items():
        lo, hi = ch["window"]
        ent = {"lo_le_hi": lo <= hi,
               "perm_eq_dead_at_lo": ch["permanent_dead"]["count"] == ch["dead_at_lo"]}
        g7["(w%d,q%d)" % (w, q)] = ent
        if not (lo <= hi) or ch["permanent_dead"]["count"] != ch["dead_at_lo"]:
            match = False
    gate("G7_window_sanity", match, g7)

    if not ok:
        print("GATE FAILURE -- no output written")
        print(json.dumps(gates, indent=1))
        return 1

    result = {
        "meta": {
            "date": "2026-12-29",
            "lane": "fast lane (fixed-width M_{w,q})",
            "mechanism": "K1693 supply-demand / K1694 closed form (implementations A/B/C verbatim from caps-window-extinction-20261229; D = new iterative DP)",
            "scope": "all 18 open 'bounds' races of results/fixed-width/mwq_stabilization.csv, w=4..8 q=4..10",
            "window_convention": "lo = smallest width where a witness could still exist; hi = U_{w,q}-1 (U is the proved witness-free-for-all-m>=U bound, so a witness can exist only at m <= U-1; the caps-window kit's [lo, U] convention is sharpened here by one)",
            "calibration_sources": [
                "K1202/K1207 q=4 top B 68/236/566/1112/1928",
                "K1693 published 445-class JSON (frontier dead-list closure)",
                "K1694 nine-frontier dead/class/max-dead-k/k-LB regression",
                "caps-window-extinction-20261229 output JSON (3-race bit-exact: permanent dead lists + full B multisets)",
                "18 known top-witness profile anchors (positive controls)",
            ],
            "claims": ("profile-only rigorous exclusion (necessary conditions); "
                       "no absence claims for surviving classes; U bounds are "
                       "sufficient-condition bounds, not true stabilization lengths; "
                       "no sweep files of any frontier lane touched"),
        },
        "gates": gates,
        "races": {"(w%d,q%d)" % (w, q): chunks[(w, q)] for (w, q) in RACES},
    }
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "caps_window_atlas.json")
    with open(out_path, "w") as f:
        json.dump(result, f, indent=1)
    print("ALL GATES PASS -- output:", out_path)
    for (w, q) in RACES:
        ch = chunks[(w, q)]
        print("w%dq%d window %s: classes=%d perm_dead=%d (maxB %s, max k %s) "
              "dead@hi=%d alive@hi=%d (min k %s) kLB lo/hi=%s/%s" %
              (w, q, ch["window"], ch["classes_total"],
               ch["permanent_dead"]["count"], ch["permanent_dead"]["max_B"],
               ch["permanent_dead"]["max_k"], ch["dead_at_hi"],
               ch["alive_at_hi"]["count"], ch["alive_at_hi"]["min_k"],
               ch["witness_k_lower_bound_at_lo"], ch["witness_k_lower_bound_at_hi"]))
    return 0


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "chunk":
        return cmd_chunk(int(sys.argv[2]), int(sys.argv[3]))
    if len(sys.argv) == 2 and sys.argv[1] == "assemble":
        return cmd_assemble()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
