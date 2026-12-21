#!/usr/bin/env python3
"""independent_meta: meta-analysis of the parity criterion across recorded Kyouen spectra.

Criterion (K1298):  all Grundy values in {0,1}  <=>  every maximal safe set has the
same parity (equivalently: mixed maximal parity  =>  some Grundy value >= 2).

This script
  * re-parses every evidence dump it cites (so no number is transcribed by hand),
  * builds the 2x2 contingency table,
  * lists failures (expected: none) and data-insufficiency / circularity flags,
  * tabulates max Grundy against the number of distinct maximal sizes,
  * writes META.md and meta.json next to itself.

Read-only w.r.t. the repository: nothing outside this directory is written.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))

SIZE_RE = re.compile(r"^SIZE (\d+) (\d+)(?: (\d+))?(?: (\d+))?\s*$")
GR_RE = re.compile(r"^GRUNDY (\d+) (\d+)\s*$")


# ------------------------------------------------------------------ dump readers
def read_stats(rel):
    """SIZE k count maximal grundy0 / GRUNDY g count dump -> (maximal, grundy)."""
    maximal, grundy = {}, {}
    with open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace") as f:
        for line in f:
            m = SIZE_RE.match(line.rstrip("\n"))
            if m:
                mx = int(m.group(3)) if m.group(3) is not None else 0
                if mx:
                    maximal[int(m.group(1))] = mx
                continue
            m = GR_RE.match(line.rstrip("\n"))
            if m:
                grundy[int(m.group(1))] = int(m.group(2))
    return maximal, grundy


def read_census(rel):
    maximal, _ = read_stats(rel)
    return maximal


def read_grundy_general(rel, name):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        data = json.load(f)
    for g in data["games"]:
        if g["name"] == name:
            return ({int(k): int(v) for k, v in g["maximal_by_size"].items()},
                    {int(k): int(v) for k, v in g["grundy_dist"].items()})
    raise KeyError(name)


def read_witt_spectrum(rel, s):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        data = json.load(f)
    d = data["s"][str(s)]
    return ({int(k): int(v) for k, v in d["maximal_sizes"].items()},
            {int(k): int(v) for k, v in d["grundy"].items()})


def read_doily(rel, s):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        data = json.load(f)
    d = data["s%d" % s]
    return ({int(k): int(v) for k, v in d["maximal_by_size"].items()},
            {int(g): None for g in d["grundy_values"]})


def read_small_boards(rel, key):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        data = json.load(f)
    d = data[key]
    return ({int(k): int(v) for k, v in d["maximal_by_size"].items()},
            {int(g): None for g in d["grundy_values"]})


def read_ag2q9(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        data = json.load(f)
    grundy = {}
    for size, d in data["sizes"].items():
        for g, n in d.get("N_g", {}).items():
            grundy[int(g)] = grundy.get(int(g), 0) + int(n)
    return None, grundy


def read_inv_q34(rel, q):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        data = json.load(f)
    for d in data:
        if d["q"] == q:
            return ({int(k): int(v) for k, v in d["layer_sizes"].items()},
                    {int(k): int(v) for k, v in d["grundy_distribution"].items()},
                    d["min_maximal_size"], d["max_safe_size"])
    raise KeyError(q)


# ------------------------------------------------------------------ record model
UNIFORM, MIXED = "uniform", "mixed"


class Rec:
    def __init__(self, key, board, family, s, points, maximal, grundy_set, max_g,
                 prov_g, prov_m, evidence, note="", trivial=False, scope="core",
                 derived=None):
        self.key = key
        self.board = board
        self.family = family
        self.s = s
        self.points = points
        self.maximal = maximal              # {size: count}
        self.grundy_set = grundy_set        # sorted list
        self.max_g = max_g
        self.prov_g = prov_g                # direct | proved | theorem | trivial
        self.prov_m = prov_m                # dump | independent | kitem | derived
        self.evidence = evidence            # [(path, kind)]
        self.note = note
        self.trivial = trivial
        self.scope = scope
        self.derived = derived              # callable or None
        self.checks = []

    # derived properties -----------------------------------------------------
    @property
    def sizes(self):
        return sorted(self.maximal)

    @property
    def n_sizes(self):
        return len(self.sizes)

    @property
    def parity_class(self):
        par = {k % 2 for k in self.sizes}
        if len(par) == 1:
            return "even-uniform" if 0 in par else "odd-uniform"
        return MIXED

    @property
    def uniform(self):
        return self.parity_class != MIXED

    @property
    def spread(self):
        return max(self.sizes) - min(self.sizes)

    @property
    def cell(self):
        u, g1 = self.uniform, self.max_g <= 1
        if u and g1:
            return "A"
        if (not u) and (not g1):
            return "B"
        if u and (not g1):
            return "C"      # refutes uniform => {0,1}
        return "D"          # refutes mixed => >=2


# ------------------------------------------------------------------ the records
PG_S = "PG s-parameter"
AG_S = "AG s-parameter"
WITT = "Witt design"
SUPP = "supplementary"

GG = "research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json"
WSP = "research/experiments/witt-s-spectrum-20261125/output/spectrum.json"
DOILY = ("research/experiments/gq22-spread-blocking-20261201/output/"
         "doily_spectrum.json")
SMALL = ("research/experiments/gq22-spread-blocking-20261201/output/"
         "small_boards.json")
AG29 = "research/experiments/ag2q9-cap-game-20261128/output/ag2q9_spectrum.json"
INVQ34 = "research/experiments/finite-field-kyouen-20261120/output/inv_grundy_q34.json"
D24 = ("research/experiments/design-kyouen-witt-20261125/output/")
S24 = "research/experiments/w24-s45-game-20261129/output/"
S23 = "research/experiments/w23-s56-game-20261129/output/"
FF = "research/experiments/finite-field-kyouen-20261120/output/"

RECORDS = []


def add(*a, **kw):
    RECORDS.append(Rec(*a, **kw))


# ---- projective planes, s-parameter -----------------------------------------
add("PG(2,2)|s=2", "PG(2,2)", PG_S, 2, 7, {4: 7}, [0, 1], 1, "direct", "dump",
    [(GG, ("gg", "PG2(2)_s2")), (SMALL, ("small", "PG(2,2)|s=2"))],
    note="s=2 = cap game on the Fano plane; all maximal arcs are the 7 conics")
add("PG(2,3)|s=2", "PG(2,3)", PG_S, 2, 13, {4: 234}, [0, 1], 1, "direct", "dump",
    [(GG, ("gg", "PG2(3)_s2"))], note="all maximal caps are 4-arcs (conics)")
add("PG(2,4)|s=2", "PG(2,4)", PG_S, 2, 21, {6: 168}, [0, 1], 1, "direct", "dump",
    [(GG, ("gg", "PG2(4)_s2"))], note="all maximal caps are conics (6)")
add("PG(2,5)|s=2", "PG(2,5)", PG_S, 2, 31, {6: 3100}, [0, 1], 1, "direct", "dump",
    [(GG, ("gg", "PG2(5)_s2"))], note="41,572 caps, all maximal 6 (conics)")
add("PG(2,7)|s=2", "PG(2,7)", PG_S, 2, 57,
    {6: 625632, 8: 16758}, [0, 1], 1, "direct", "dump",
    [("research/experiments/pg2q7-cap-game-20261125/output/grundy_pg2q7_s2.txt",
      ("stats",))],
    note="non-graded (6 and 8) but both even: the decisive 'size not uniform, "
         "parity uniform' case for PG")
add("PG(2,8)|s=2", "PG(2,8)", PG_S, 2, 73,
    {6: 2060352, 10: 32704}, [0, 1], 1, "theorem", "dump",
    [("research/experiments/pg2q8-cap-game-20261125/output/census_pg2q8.txt",
      ("census",))],
    note="19,550,350 caps; NO full Grundy DP exists (K1298: 'complete solution "
         "without DP'; only conic layers were computed directly, K1323). The "
         "Grundy set {0,1} is DERIVED from the even-uniform maximal sizes via "
         "K1298, so this record is circular for testing the criterion and is "
         "reported as consistency only",
    )
add("PG(2,9)|s=2", "PG(2,9)", PG_S, 2, 91,
    {6: 707616, 7: 2021760, 8: 5307120, 10: 58968}, [0, 1, 2], 2, "proved", "dump",
    [("research/experiments/pg2q9-cap-game-20261125/output/census_pg2q9.txt",
      ("census",))],
    note="128,917,712 caps; first projective-plane parity mix. Grundy set from the "
         "PROVED classification K1352. Independence is partial and worth stating: "
         "the EXISTENCE of G=2 (the only fact cell B needs) is proved by a direct "
         "mex computation at size 6 plus full enumeration of the complete 7-arcs, "
         "with an explicit witness position {0,1,10,20,32,39} (1,868-position full "
         "DP); the ABSENCE of G>=3 uses the local parity lemma on sizes 7-10",
    )
add("PG(2,2)|s=3", "PG(2,2)", PG_S, 3, 7, {7: 1}, [0, 1], 1, "direct", "dump",
    [("research/experiments/projective-blocking-kyouen-20261125/output/"
      "grundy_pg2q2.txt", ("stats",))],
    note="degenerate: s=3 equals the line size, so every subset is safe and the "
         "only maximal set is the whole point set (free game)", trivial=True)
add("PG(2,3)|s=3", "PG(2,3)", PG_S, 3, 13, {7: 234, 9: 13}, [0, 1], 1,
    "direct", "dump",
    [("research/experiments/projective-blocking-kyouen-20261125/output/"
      "grundy_pg2q3.txt", ("stats",)),
     ("research/experiments/pg2q3-s3-20261128/independent/verification.json",
      ("pg23v",))],
    note="blocking game; 247 terminal positions (7:234 = triangle+free 4-arc, "
         "9:13 = line complements)")
add("PG(2,4)|s=3", "PG(2,4)", PG_S, 3, 21, {7: 360, 9: 11480}, [0, 1], 1,
    "direct", "dump",
    [("research/experiments/projective-blocking-kyouen-20261125/output/"
      "grundy_pg2q4.txt", ("stats",)),
     ("research/experiments/pg2q4-s3-20261128/independent_corrected/stage5.json",
      ("pg24s5",))],
    note="180,058 positions; 360 short maximal 7-sets (Baer-subplane complements)")
add("PG(2,5)|s=3", "PG(2,5)", PG_S, 3, 31,
    {9: 93000, 10: 248000, 11: 65100}, [0, 1, 2, 3, 4], 4, "direct", "dump",
    [("research/experiments/s-parameter-kyouen-20261125/output/"
      "grundy_pg2q5_s3.txt", ("stats",)),
     ("research/experiments/pg2q5-s3-20261128/output/gsize_pg2q5_s3.txt",
      ("stats",)),
     ("research/experiments/pg2q5-s3-20261128/independent/out/python_full_dp.txt",
      ("stats",))],
    note="7,906,892 positions, 3 independent implementations; G=4 occurs only at "
         "size 7")
add("PG(2,4)|s=4", "PG(2,4)", PG_S, 4, 21,
    {12: 280, 13: 10080, 14: 360, 16: 21}, [0, 1, 2, 3], 3, "direct", "dump",
    [(GG, ("gg", "PG2(4)_s4")),
     ("research/experiments/s-parameter-kyouen-20261125/output/stats_pg2q4_s4.txt",
      ("stats",))],
    note="maximal 12/13/14/16: a mixed board with four sizes")

# ---- affine planes, s-parameter ---------------------------------------------
add("AG(2,2)|s=2", "AG(2,2)", AG_S, 2, 4, {4: 1}, [0, 1], 1, "direct", "dump",
    [(GG, ("gg", "AG2(2)_s2"))],
    note="AG(2,2) = 4 points, 6 lines of 2 points; s=2 equals the line size, so "
         "the constraint is vacuous and the game is free (Grundy = k mod 2)",
    trivial=True)
add("AG(2,3)|s=2", "AG(2,3)", AG_S, 2, 9, {4: 54}, [0, 1], 1, "direct", "dump",
    [(GG, ("gg", "AG2(3)_s2")), (SMALL, ("small", "AG(2,3)|s=2"))],
    note="172 safe positions")
add("AG(2,4)|s=2", "AG(2,4)", AG_S, 2, 16, {4: 120, 6: 48}, [0, 1], 1,
    "direct", "dump", [(GG, ("gg", "AG2(4)_s2"))],
    note="non-graded (4 and 6) but both even - the canonical 'size-mixed, "
         "parity-uniform' control")
add("AG(2,4)|s=3", "AG(2,4)", AG_S, 3, 16, {8: 120, 9: 1120}, [0, 1, 2], 2,
    "direct", "dump",
    [(GG, ("gg", "AG2(4)_s3")),
     ("research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q4_s3.txt",
      ("stats",))],
    note="G=2 at 960 positions of size 7")
add("AG(2,5)|s=2", "AG(2,5)", AG_S, 2, 25, {5: 600, 6: 1000}, [0, 1, 2], 2,
    "direct", "dump",
    [(GG, ("gg", "AG2(5)_s2")),
     ("research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q5_s2.txt",
      ("stats",))],
    note="packet of complete 5-caps and 6-caps")
add("AG(2,5)|s=3", "AG(2,5)", AG_S, 3, 25,
    {9: 12500, 10: 28000, 11: 9000}, [0, 1, 2, 3, 4], 4, "direct", "dump",
    [(GG, ("gg", "AG2(5)_s3")),
     ("research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q5_s3.txt",
      ("stats",))],
    note="1,365,826 positions; G=4 (54,000)")
add("AG(2,5)|s=4", "AG(2,5)", AG_S, 4, 25,
    {14: 1500, 15: 6600, 16: 28375}, [0, 1, 2, 3], 3, "direct", "dump",
    [("research/experiments/ag2q5-s4-20261128/output/gsize_ag2q5_s4.txt",
      ("stats",))],
    note="16,249,926 positions; the largest s=4 spectrum")
add("AG(2,7)|s=2", "AG(2,7)", AG_S, 2, 49,
    {6: 271656, 7: 2352, 8: 6174}, [0, 1, 2], 2, "direct", "dump",
    [("research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q7_s2.txt",
      ("stats",)),
     ("research/experiments/pg2q7-cap-game-20261125/output/grundy_ag2q7_s2.txt",
      ("stats",)),
     ("research/experiments/ag2q-methodology-20261129/output/"
      "grundy_ag2q7_s2_reproduced.txt", ("stats",))],
    note="G=2 is exactly the 5-caps inside the 2,352 complete 7-arcs (K1335)")
add("AG(2,8)|s=2", "AG(2,8)", AG_S, 2, 64,
    {6: 959616, 8: 20160, 10: 12544}, [0, 1], 1, "direct", "dump",
    [("research/experiments/ag2q-methodology-20261129/output/"
      "grundy_ag2q8_s2.txt", ("stats",))],
    note="direct full DP (19.5 s), even-uniform")
add("AG(2,9)|s=2", "AG(2,9)", AG_S, 2, 81,
    {6: 92, 7: 1050, 8: 1659, 9: 7, 10: 36}, [0, 1, 2, 3], 3, "direct", "kitem",
    [(AG29, ("ag29",))],
    note="Grundy distribution is machine-readable (cone DP + frame double count); "
         "the terminal counts 6:92 7:1050 8:1659 9:7 10:36 are recorded ONLY in the "
         "K1358 artifact note, not in the experiment JSON (provenance gap)")

# ---- Witt designs ------------------------------------------------------------
add("W_22|s=3", "W_22", WITT, 3, 22, {7: 352}, [0, 1], 1, "direct", "dump",
    [(D24 + "grundy_w22.txt", ("stats",)),
     ("research/experiments/design-parity-census-20261129/output/w22_s3_stats.txt",
      ("stats",))],
    note="S(3,6,22); 352 maximum 7-sets = heptads, all G=0")
add("W_22|s=4", "W_22", WITT, 4, 22, {8: 61050, 10: 616}, [0, 1], 1,
    "direct", "dump",
    [(D24 + "grundy_w22_s4.txt", ("stats",)),
     ("research/experiments/w22-s4-game-20261128/output/stats_dp.txt", ("stats",))],
    note="NON-GRADED (8 and 10) but even-uniform: all Grundy values stay in {0,1} "
         "(K1381); the second decisive 'spread without parity mix' control")
add("W_22|s=5", "W_22", WITT, 5, 22,
    {11: 1344, 12: 22176, 15: 352}, [0, 1, 2, 3], 3, "direct", "dump",
    [(D24 + "grundy_w22_s5.txt", ("stats",)),
     ("research/experiments/s-parameter-kyouen-20261125/output/stats_w22_s5.txt",
      ("stats",)),
     ("research/experiments/w22-s5-layer-structure-20261128/output/stats_dp.txt",
      ("stats",))],
    note="2,168,521 positions; first design board with G=3")
for s, maximal, gs, mg, path, note in [
    (1, {1: 23}, [0, 1], 1, S23 + "w23_s1_stats.txt", "trivial layer"),
    (2, {2: 253}, [0, 1], 1, S23 + "w23_s2_stats.txt", "all 2-sets legal"),
    (3, {3: 1771}, [0, 1], 1, S23 + "w23_s3_stats.txt", "all 3-sets legal"),
    (4, {8: 506}, [0, 1], 1, S23 + "w23_s4_stats.txt", "graded, terminal = weight-8 words"),
    (5, {9: 7590, 11: 1288}, [0, 1], 1, S23 + "w23_s5_stats.txt",
     "non-graded, odd-uniform (9 and 11)"),
    (6, {12: 16744, 16: 253}, [0, 1], 1, S23 + "w23_s6_stats.txt",
     "non-graded, even-uniform (12 and 16)"),
    (7, {23: 1}, [0, 1], 1, S23 + "w23_s7_stats.txt",
     "degenerate: s=7 equals the block size (free game)"),
]:
    add("W_23|s=%d" % s, "W_23", WITT, s, 23, maximal, gs, mg, "direct", "dump",
        [(path, ("stats",))], note=note, trivial=(s == 7))

for s, maximal, gs, mg, path, note, triv in [
    (1, {1: 24}, [0, 1], 1, D24 + "grundy_w24_s1.txt", "trivial layer", False),
    (2, {2: 276}, [0, 1], 1, D24 + "grundy_w24_s2.txt", "all 2-sets legal", False),
    (3, {3: 2024}, [0, 1], 1, D24 + "grundy_w24_s3.txt", "all 3-sets legal", False),
    (4, {4: 10626}, [0, 1], 1, D24 + "grundy_w24_s4.txt",
     "free game: lambda_5 = 1 (every 5-set lies on an octad)", False),
    (5, {6: 113344}, [0, 1], 1, D24 + "grundy_w24_s5.txt",
     "terminal = 6-sets outside every octad", False),
    (6, {12: 2576}, [0, 1], 1, D24 + "grundy_w24_s6.txt",
     "terminal = the 2,576 dodecads", False),
    (7, {12: 1020096, 13: 30912}, [0, 1, 2], 2, D24 + "grundy_w24_s7.txt",
     "mixed (12 and 13); G=2 only at sizes 9 and 11", False),
]:
    indep = ("research/experiments/witt-s-spectrum-20261125/independent/out/"
             "c_full_s%d.txt" % s)
    ev = [(path, ("stats",)), (indep, ("stats",))]
    if s >= 2:
        ev.append((WSP, ("witt", s)))
    add("W_24|s=%d" % s, "W_24", WITT, s, 24, maximal, gs, mg, "direct", "dump",
        ev, note=note, trivial=triv)
add("W_24|s=8", "W_24", WITT, 8, 24, {24: 1}, [0, 1], 1, "trivial", "kitem",
    [("research/knowledge/items/K1293-design-kyouen-witt.md", ("kitem",))],
    note="degenerate: s=8 equals the octad size, so every subset is safe and the "
         "only maximal set is the full 24-set; the row exists only in the K1293 "
         "table (no dump in the repository)", trivial=True)

# ---- supplementary boards ----------------------------------------------------
add("W_11|s=3", "W_11", SUPP, 3, 11, {3: 165}, [0, 1], 1, "direct", "dump",
    [(D24 + "grundy_w11_s3.txt", ("stats",))], scope="supp",
    note="S(4,5,11) design, graded")
add("W_11|s=4", "W_11", SUPP, 4, 11, {6: 66}, [0, 1], 1, "direct", "dump",
    [(D24 + "grundy_w11_s4.txt", ("stats",))], scope="supp", note="graded (6)")
add("W_12|s=3", "W_12", SUPP, 3, 12, {3: 220}, [0, 1], 1, "direct", "dump",
    [(D24 + "grundy_w12_s3.txt", ("stats",))], scope="supp", note="S(5,6,12)")
add("W_12|s=4", "W_12", SUPP, 4, 12, {4: 495}, [0, 1], 1, "direct", "dump",
    [(D24 + "grundy_w12_s4.txt", ("stats",))], scope="supp", note="graded (4)")
add("W_12|s=5", "W_12", SUPP, 5, 12, {6: 792}, [0, 1], 1, "direct", "dump",
    [(D24 + "grundy_w12_s5.txt", ("stats",))], scope="supp", note="graded (6)")
add("AG(3,2)|s=3", "AG(3,2)", SUPP, 3, 8, {4: 56}, [0, 1], 1, "direct", "dump",
    [(D24 + "grundy_ag32.txt", ("stats",))], scope="supp",
    note="3-(8,4,1) design, graded")
add("AG(4,2)|s=3", "AG(4,2)", SUPP, 3, 16, {6: 448}, [0, 1], 1, "direct", "dump",
    [(D24 + "grundy_ag42.txt", ("stats",))], scope="supp",
    note="3-(16,4,1) design, graded")
add("GQ(2,2) doily|s=1", "GQ(2,2) doily", SUPP, 1, 15, {3: 20, 5: 6}, [0, 1], 1,
    "direct", "dump", [(DOILY, ("doily", 1))], scope="supp",
    note="generalized quadrangle GQ(2,2) (= 15 points / 15 lines, spread game); "
         "two maximal sizes, both odd")
add("GQ(2,2) doily|s=2", "GQ(2,2) doily", SUPP, 2, 15,
    {6: 10, 8: 60, 9: 15, 10: 6}, [0, 1, 2, 3], 3, "direct", "dump",
    [(DOILY, ("doily", 2))], scope="supp",
    note="mixed (6,8,9,10) with G up to 3; produced by this experiment")
add("grid3x3|s=1", "grid3x3", SUPP, 1, 9, {3: 6}, [0, 1], 1, "direct", "dump",
    [(SMALL, ("small", "grid3x3|s=1"))], scope="supp",
    note="3x3 integer lattice, 6 lines, s=1")
add("grid3x3|s=2", "grid3x3", SUPP, 2, 9, {5: 9, 6: 6}, [0, 1, 2, 3], 3,
    "direct", "dump", [(SMALL, ("small", "grid3x3|s=2"))], scope="supp",
    note="smallest board in the corpus with max Grundy 3 and mixed parity")
add("AG(2,3)|s=1", "AG(2,3)", SUPP, 1, 9, {1: 9}, [0, 1], 1, "direct", "dump",
    [(SMALL, ("small", "AG(2,3)|s=1"))], scope="supp", note="s=1 layer")
add("PG(2,2)|s=1", "PG(2,2)", SUPP, 1, 7, {1: 7}, [0, 1], 1, "direct", "dump",
    [(SMALL, ("small", "PG(2,2)|s=1"))], scope="supp", note="s=1 layer")
add("M(3) inversive|s=3", "M(3) inversive", SUPP, 3, 10, {5: 72}, [0, 1], 1,
    "direct", "dump",
    [(FF + "grundy_q3.txt", ("stats",)), (INVQ34, ("inv", 3))], scope="supp",
    note="Miquelian inversive plane of order 3 (10 points, 30 circles of size 4); "
         "rule = no 4 concyclic (<=3 per circle)")
add("M(4) inversive|s=3", "M(4) inversive", SUPP, 3, 17, {5: 2040}, [0, 1], 1,
    "direct", "derived", [(INVQ34, ("inv", 4))], scope="supp",
    note="order 4; maximal count DERIVED because max_safe_size = min_maximal_size "
         "= 5 and layer 5 is non-empty (all 2,040 5-sets are maximal)", derived="inv4")
add("M(5) inversive|s=3", "M(5) inversive", SUPP, 3, 26, {5: 10400, 6: 5200},
    [0, 1, 2], 2, "direct", "dump",
    [(FF + "grundy_q5_recheck.txt", ("stats",))], scope="supp",
    note="47,152 positions; first mixed-parity inversive plane")
add("M(7) inversive|s=3", "M(7) inversive", SUPP, 3, 50,
    {5: 11760, 6: 1254400}, [0, 1, 2], 2, "direct", "dump",
    [(FF + "grundy_q7.txt", ("stats",))], scope="supp",
    note="2,551,236 positions")
add("M(8) inversive|s=3", "M(8) inversive", SUPP, 3, 65,
    {5: 4368, 6: 3669120, 7: 1048320}, [0, 1, 2], 2, "direct", "dump",
    [(FF + "grundy_q8.txt", ("stats",))], scope="supp",
    note="15,665,794 positions; three maximal sizes, all parities mixed")
add("M(9) inversive|s=3", "M(9) inversive", SUPP, 3, 82,
    {6: 5667840, 7: 9564480, 8: 797040, 9: 29520}, [0, 1, 2, 3], 3,
    "direct", "dump", [(FF + "grundy_q9.txt", ("stats",))], scope="supp",
    note="88,504,364 positions (largest single spectrum in the corpus); G=3 first "
         "appears here")
add("Sz(8) inversive|s=3", "Sz(8) inversive", SUPP, 3, 65,
    {5: 1456, 6: 4469920, 7: 1077440}, [0, 1, 2, 3], 3, "direct", "dump",
    [(FF + "grundy_tits_q8.txt", ("stats",))], scope="supp",
    note="Suzuki-Tits (non-Miquelian) inversive plane of order 8: same order as "
         "M(8) but max Grundy 3 instead of 2 (block family differs)")
add("AG(2,7) circle|s=3", "AG(2,7) circle", SUPP, 3, 49, {5: 10584, 6: 1103872},
    [0, 1, 2], 2, "direct", "dump",
    [(FF + "grundy_ag_q7.txt", ("stats",))], scope="supp",
    note="AG(2,q) 4-concyclic (circle) game of K1058 - a DIFFERENT block family "
         "from the affine-line cap game of the same board")
add("AG(2,8) circle|s=3", "AG(2,8) circle", SUPP, 3, 64,
    {3: 448, 6: 6121472, 7: 28672, 8: 3584}, [0, 1, 2], 2, "direct", "dump",
    [(FF + "grundy_ag_q8.txt", ("stats",))], scope="supp",
    note="4 maximal sizes (3,6,7,8): a maximal safe set of size 3 exists")
add("AG(2,9) circle|s=3", "AG(2,9) circle", SUPP, 3, 81,
    {3: 1512, 6: 2140992, 7: 8610624, 8: 929232, 9: 53136}, [0, 1, 2, 3, 4, 5], 5,
    "direct", "dump", [(FF + "grundy_ag_q9.txt", ("stats",))], scope="supp",
    note="76,540,114 positions; HIGHEST max Grundy in the corpus (5) and 5 "
         "distinct maximal sizes - the strongest mixed-parity data point")


# ------------------------------------------------------------------ checks
def expect(rec, maximal=None, grundy=None, path=None):
    if maximal is not None and maximal != rec.maximal:
        raise AssertionError("%s: maximal mismatch at %s: %s != %s"
                             % (rec.key, path, maximal, rec.maximal))
    if grundy is not None:
        got = sorted(grundy)
        if got != rec.grundy_set:
            raise AssertionError("%s: grundy set mismatch at %s: %s != %s"
                                 % (rec.key, path, got, rec.grundy_set))
        if max(got) != rec.max_g:
            raise AssertionError("%s: max grundy mismatch" % rec.key)


def verify(rec):
    ok = []
    for path, spec in rec.evidence:
        kind = spec[0]
        full = os.path.join(ROOT, path)
        if not os.path.exists(full):
            raise AssertionError("%s: missing evidence %s" % (rec.key, path))
        if kind == "stats":
            mx, gd = read_stats(path)
            expect(rec, mx, gd, path)
            ok.append("%s (SIZE+GRUNDY re-parsed)" % path)
        elif kind == "census":
            mx = read_census(path)
            expect(rec, mx, None, path)
            ok.append("%s (SIZE maximal column re-parsed; no GRUNDY rows)" % path)
        elif kind == "gg":
            mx, gd = read_grundy_general(path, spec[1])
            expect(rec, mx, gd, "%s:%s" % (path, spec[1]))
            ok.append("%s:%s (maximal_by_size + grundy_dist re-parsed)"
                      % (path, spec[1]))
        elif kind == "witt":
            mx, gd = read_witt_spectrum(path, spec[1])
            expect(rec, mx, gd, "%s:s=%s" % (path, spec[1]))
            ok.append("%s:s=%s (maximal_sizes + grundy re-parsed)" % (path, spec[1]))
        elif kind == "doily":
            mx, gd = read_doily(path, spec[1])
            expect(rec, mx, gd, "%s:s%d" % (path, spec[1]))
            ok.append("%s:s%d (maximal_by_size + grundy_values re-parsed)"
                      % (path, spec[1]))
        elif kind == "small":
            mx, gd = read_small_boards(path, spec[1])
            expect(rec, mx, gd, "%s:%s" % (path, spec[1]))
            ok.append("%s:%s (maximal_by_size + grundy_values re-parsed)"
                      % (path, spec[1]))
        elif kind == "ag29":
            _, gd = read_ag2q9(path)
            expect(rec, None, gd, path)
            ok.append("%s (per-size N_g summed; maximal counts NOT in this file)"
                      % path)
        elif kind == "inv":
            layers, gd, mn, mx = read_inv_q34(path, spec[1])
            expect(rec, None, gd, "%s:q=%d" % (path, spec[1]))
            if rec.key.startswith("M(%d)" % spec[1]):
                assert mn == mx == max(rec.sizes), (rec.key, mn, mx)
                if rec.derived == "inv4":
                    assert layers[max(rec.sizes)] == rec.maximal[max(rec.sizes)]
            ok.append("%s:q=%d (grundy_distribution re-parsed%s)"
                      % (path, spec[1],
                         "; maximal count derived from layer 5" if rec.derived else ""))
        elif kind == "pg23v":
            with open(full, encoding="utf-8") as f:
                d = json.load(f)
            term = {int(k): int(v) for k, v in d["terminal"]["by_size"].items()}
            gd = {}
            for size, dd in d["grundy_dist"].items():
                for g, n in dd.items():
                    gd[int(g)] = gd.get(int(g), 0) + int(n)
            expect(rec, term, gd, path)
            ok.append("%s (terminal.by_size + grundy_dist re-parsed)" % path)
        elif kind == "pg24s5":
            with open(full, encoding="utf-8") as f:
                d = json.load(f)
            term = {int(k): int(v) for k, v in
                    d["zero_extension_by_size"].items()}
            expect(rec, term, None, path)
            ok.append("%s (zero_extension_by_size re-parsed)" % path)
        elif kind == "kitem":
            ok.append("%s (knowledge-item table only, no dump to re-parse)" % path)
        else:
            raise AssertionError("unknown evidence kind %s" % kind)
    rec.checks = ok


for r in RECORDS:
    verify(r)

# uniqueness
keys = [r.key for r in RECORDS]
assert len(keys) == len(set(keys)), "duplicate record key"

# ------------------------------------------------------------------ statistics
def contingency(recs):
    n = {"A": 0, "B": 0, "C": 0, "D": 0}
    for r in recs:
        n[r.cell] += 1
    return n


core = [r for r in RECORDS if r.scope == "core"]
supp = [r for r in RECORDS if r.scope == "supp"]
CT = {"core": contingency(core), "supp": contingency(supp),
      "all": contingency(RECORDS)}

failures = [r for r in RECORDS if r.cell in ("C", "D")]

# circular / provenance-limited
circular = [r for r in RECORDS if r.prov_g == "theorem"]
kitem_only = [r for r in RECORDS if r.prov_m == "kitem"]
derived_m = [r for r in RECORDS if r.prov_m == "derived"]

# max-G vs number of distinct maximal sizes
by_nsizes = {}
for r in RECORDS:
    by_nsizes.setdefault(r.n_sizes, []).append(r)

nsize_rows = []
for k in sorted(by_nsizes):
    rs = by_nsizes[k]
    unif = [r for r in rs if r.uniform]
    mix = [r for r in rs if not r.uniform]
    nsize_rows.append({
        "n_distinct": k,
        "n_records": len(rs),
        "uniform": len(unif),
        "mixed": len(mix),
        "max_g_uniform": max((r.max_g for r in unif), default=None),
        "max_g_mixed": max((r.max_g for r in mix), default=None),
        "mixed_max_g_values": sorted(r.max_g for r in mix),
    })

# Spearman between n_sizes and max G on mixed records only
mixed = [r for r in RECORDS if not r.uniform]


def spearman(xs, ys):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        out = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for t in range(i, j + 1):
                out[order[t]] = avg
            i = j + 1
        return out

    rx, ry = ranks(xs), ranks(ys)
    mx = sum(rx) / len(rx)
    my = sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else None


sp_n = spearman([r.n_sizes for r in mixed], [r.max_g for r in mixed])
sp_r = spearman([r.spread for r in mixed], [r.max_g for r in mixed])

range_rows = []
by_range = {}
for r in mixed:
    by_range.setdefault(r.spread, []).append(r)
for k in sorted(by_range):
    rs = by_range[k]
    range_rows.append({"spread": k, "n": len(rs),
                       "max_g_values": sorted(r.max_g for r in rs),
                       "mean_max_g": round(sum(r.max_g for r in rs) / len(rs), 2)})

# uniform records: how wide can the spread get while max G stays 1?
wide_uniform = sorted([r for r in RECORDS if r.uniform],
                      key=lambda r: (-r.n_sizes, -r.spread, r.key))

# --- local (per-size) aggregate audit for the doily, the only record that
#     publishes per-position parity class by size -----------------------------
local_audit = []
with open(os.path.join(ROOT, DOILY), encoding="utf-8") as f:
    doily = json.load(f)
for key in ("s1", "s2"):
    d = doily[key]
    gsize = {int(k): v for k, v in d["M_by_size_grundy"].items()}
    par = {int(k): v for k, v in d["parity_class_by_size"].items()}
    maxg_at_or_above = {}
    running = -1
    for k in sorted(gsize, reverse=True):
        running = max(running, max(int(g) for g in gsize[k]))
        maxg_at_or_above[k] = running
    rows = []
    for k in sorted(par):
        mixed_here = par[k]["mixed"] > 0
        sub = maxg_at_or_above[k]
        rows.append({"size": k, "positions": sum(par[k].values()),
                     "mixed_local_parity": par[k]["mixed"],
                     "max_g_at_or_above": sub,
                     "consistent": (mixed_here == (sub >= 2))})
    local_audit.append({"board": "GQ(2,2) doily", "s": d["s"], "rows": rows,
                        "n_consistent": sum(1 for x in rows if x["consistent"]),
                        "n_rows": len(rows)})

# ------------------------------------------------------------------ meta.json
meta = {
    "generated": "2026-12-01",
    "experiment": "gq22-spread-blocking-20261201/independent_meta",
    "criterion": ("all Grundy values in {0,1} <=> every maximal safe set has the "
                  "same parity (equivalent: mixed maximal parity => some Grundy "
                  "value >= 2)"),
    "criterion_source": "research/knowledge/items/K1298-parity-graded-grundy.md",
    "n_records": len(RECORDS),
    "n_core": len(core),
    "n_supplementary": len(supp),
    "contingency": CT,
    "failures": [r.key for r in failures],
    "circular_records": [r.key for r in circular],
    "kitem_only_maximal": [r.key for r in kitem_only],
    "derived_maximal": [r.key for r in derived_m],
    "by_n_distinct_maximal_sizes": nsize_rows,
    "spearman_mixed_nsizes_maxg": sp_n,
    "spearman_mixed_spread_maxg": sp_r,
    "by_spread_mixed": range_rows,
    "local_audit": local_audit,
    "records": [{
        "key": r.key,
        "board": r.board,
        "family": r.family,
        "scope": r.scope,
        "s": r.s,
        "points": r.points,
        "maximal_sizes": {str(k): v for k, v in r.maximal.items()},
        "n_maximal": sum(r.maximal.values()),
        "n_distinct_maximal_sizes": r.n_sizes,
        "maximal_size_spread": r.spread,
        "parity_class": r.parity_class,
        "grundy_set": r.grundy_set,
        "max_grundy": r.max_g,
        "cell": r.cell,
        "verdict": ("consistent (uniform parity, max Grundy <= 1)"
                    if r.cell == "A" else
                    "consistent (mixed parity, max Grundy >= 2)"
                    if r.cell == "B" else
                    "FAILS (uniform parity but max Grundy >= 2)" if r.cell == "C"
                    else "FAILS (mixed parity but all Grundy in {0,1})"),
        "grundy_provenance": r.prov_g,
        "maximal_provenance": r.prov_m,
        "trivial_game": r.trivial,
        "evidence": [p for p, _ in r.evidence],
        "note": r.note,
    } for r in RECORDS],
}
with open(os.path.join(HERE, "meta.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)
    f.write("\n")

# ------------------------------------------------------------------ META.md
L = []
A = L.append


def fmt_maximal(r):
    return ", ".join("%d (%s)" % (k, f"{r.maximal[k]:,}") for k in r.sizes)


def fmt_g(r):
    return "{" + ",".join(str(x) for x in r.grundy_set) + "}"


A("# Meta-analysis: sharpness of the maximal-parity criterion across the "
  "recorded Kyouen spectra")
A("")
A("Experiment: `research/experiments/gq22-spread-blocking-20261201/independent_meta/`  ")
A("Date: 2026-12-01  ")
A("Criterion under test (K1298, proved): **all Grundy values are in `{0,1}` if and "
  "only if every maximal safe set has the same parity**; equivalently, *mixed* "
  "maximal parity forces some Grundy value `>= 2`.")
A("")
A("## 0. Verdict in one paragraph")
A("")
A(f"{len(RECORDS)} `(board, s)` records in the repository carry **both** a maximal-"
  f"safe-size distribution and a Grundy value set ({len(core)} core: projective/"
  f"affine plane s-parameter games and the Witt designs; {len(supp)} supplementary: "
  "W_11/W_12, AG(3,2)/AG(4,2), the GQ(2,2) doily and grid3x3 boards of this "
  "experiment, the Miquelian/Suzuki-Tits inversive planes and the AG(2,q) "
  "4-concyclic games). "
  f"**{CT['all']['A']} records are in cell A** (uniform parity, max Grundy <= 1) and "
  f"**{CT['all']['B']} in cell B** (mixed parity, max Grundy >= 2); "
  f"**cell C has {CT['all']['C']} and cell D has {CT['all']['D']}** records. "
  "There is therefore **no counterexample and no failure** of the criterion in the "
  "recorded data. Note the logical status: K1298 *proves* the equivalence, so the "
  "expected failure count is zero; what this meta-analysis adds is (i) an audit "
  "that the recorded spectra really are consistent with it (no bookkeeping or "
  "provenance error), (ii) the list of records that cannot serve as independent "
  "evidence (theorem-derived or table-only), and (iii) the answer to the "
  "quantitative question the criterion does *not* settle: how large the Grundy "
  "values get once parity is mixed.")
A("")

A("## 1. What counts as a record")
A("")
A("A record is admitted only if **both** of the following are recorded:")
A("")
A("1. the sizes of the maximal safe sets (terminal positions) and their counts;")
A("2. the set of Grundy values occurring over all safe positions.")
A("")
A("Every number below is re-parsed from the cited dump by `build_meta.py` "
  "(the script asserts equality with the table), so no value is transcribed by "
  "hand. Four provenance classes are distinguished:")
A("")
A("| class | meaning |")
A("|---|---|")
A("| `direct` | the Grundy values come from a complete computation on the board "
  "(`SIZE`/`GRUNDY` dump, or a JSON `grundy_dist`) |")
A("| `proved` | the Grundy values come from a proved classification. For "
  "PG(2,9) s=2 the part that matters for cell B (the *existence* of a value "
  "`>= 2`) is proved by a direct mex computation at size 6 plus full enumeration "
  "of the complete 7-arcs, i.e. independently of the criterion; only the *absence* "
  "of larger values quotes the criterion |")
A("| `theorem` | the Grundy values were **derived from the maximal parity via the "
  "criterion itself** - circular for testing the criterion, consistency only |")
A("| `trivial` | degenerate game (`s >= block size`), Grundy forced by the free "
  "game structure |")
A("")
A("Maximal-size provenance is separately marked `dump` (machine-readable), "
  "`derived` (forced by other recorded numbers), or `kitem` (only in a knowledge-"
  "item table/note). Three records need the softer labels: **AG(2,9) s=2** "
  "(terminal counts only in the K1358 artifact note), **M(4) inversive s=3** "
  "(maximal count derived from `max_safe_size = min_maximal_size`), and "
  "**W_24 s=8** (table only, trivial game). **PG(2,8) s=2** is the one *circular* "
  "record: its Grundy set `{0,1}` is a consequence of even-uniform parity, not an "
  "independent computation.")
A("")

A("## 2. Master table")
A("")
A("`maximal sizes` lists `size (count of maximal safe sets of that size)`; "
  "`parity` is `even`/`odd` when all maximal sizes share that parity and `MIXED` "
  "otherwise. `verdict` is `ok-A` (uniform parity, max Grundy <= 1) or `ok-B` "
  "(mixed parity, max Grundy >= 2); no other verdict occurs. `ev` is the primary "
  "evidence path (all paths are listed in §7).")
A("")

for scope, title in (("core", "2.1 Core records (requested boards)"),
                     ("supp", "2.2 Supplementary records")):
    A("### " + title)
    A("")
    A("| board | s | points | maximal sizes | parity | Grundy set | max | verdict | ev |")
    A("|---|---:|---:|---|---|---|---:|---|---|")
    for r in [x for x in RECORDS if x.scope == scope]:
        par = {"even-uniform": "even", "odd-uniform": "odd",
               MIXED: "**MIXED**"}[r.parity_class]
        A("| %s | %d | %d | %s | %s | %s | %d | ok-%s | `%s` |"
          % (r.board, r.s, r.points, fmt_maximal(r), par, fmt_g(r), r.max_g,
             r.cell, r.evidence[0][0]))
    A("")

A("## 3. The 2x2 contingency table")
A("")
A("| | max Grundy `<= 1` | max Grundy `>= 2` |")
A("|---|---:|---:|")
A("| **parity-uniform** (single parity class) | **A = %d** | C = %d |"
  % (CT["all"]["A"], CT["all"]["C"]))
A("| **parity-mixed** | D = %d | **B = %d** |"
  % (CT["all"]["D"], CT["all"]["B"]))
A("")
A("Cell definitions: **A** = criterion's sufficient direction confirmed; "
  "**B** = criterion's necessary direction confirmed; **C** = would refute "
  "`uniform => {0,1}`; **D** = would refute `mixed => >=2`.")
A("")
A("Breakdown:")
A("")
A("| subset | records | A | B | C | D |")
A("|---|---:|---:|---:|---:|---:|")
for name, key in (("core", "core"), ("supplementary", "supp"),
                  ("all", "all")):
    c = CT[key]
    n = len(core) if key == "core" else (len(supp) if key == "supp"
                                         else len(RECORDS))
    A("| %s | %d | %d | %d | %d | %d |" % (name, n, c["A"], c["B"], c["C"], c["D"]))
A("")
trivials = [r for r in RECORDS if r.trivial]
A("If the %d degenerate (`s >= block size`, free-game) records are removed (%s), "
  "the table is unchanged in shape: A = %d, B = %d, C = 0, D = 0."
  % (len(trivials), ", ".join("`%s`" % r.key.replace("|", " ") for r in trivials),
     CT["all"]["A"] - len(trivials), CT["all"]["B"]))
A("")
multi_uniform = [r for r in RECORDS if r.uniform and r.n_sizes >= 2]
A("**Is cell A vacuous?** No. %d of the %d uniform-parity records have **two or "
  "more** distinct maximal sizes, i.e. they are *not* graded and therefore "
  "exercise the sufficient direction non-trivially (the maximal sizes differ, "
  "only their parity agrees): %s. "
  "All %d mixed-parity records have at least two maximal sizes by definition."
  % (len(multi_uniform), CT["all"]["A"],
     ", ".join("`%s`" % r.key.replace("|", " ") for r in multi_uniform),
     CT["all"]["B"]))
A("")
A("If the one circular record is also removed (PG(2,8) s=2, see §4.2), "
  "A = %d, B = %d - the shape of the table is unchanged."
  % (CT["all"]["A"] - len(trivials) - 1, CT["all"]["B"]))
A("")

A("## 4. Failure list")
A("")
A("### 4.1 Genuine counterexamples")
A("")
A("**None.** No record in the corpus has uniform maximal parity with a Grundy "
  "value `>= 2`, and none has mixed maximal parity with all Grundy values in "
  "`{0,1}`.")
A("")
A("### 4.2 Data insufficiency / provenance caveats (not counterexamples)")
A("")
A("| record | issue | consequence |")
A("|---|---|---|")
A("| PG(2,8) s=2 | no Grundy DP exists; `{0,1}` is derived from even-uniform "
  "parity via K1298 | **circular**: consistent by construction, cannot be counted "
  "as evidence |")
A("| W_24 s=8 | maximal distribution (`24 (1)`) exists only in the K1293 table; "
  "no dump in the repo | usable only as a trivial consistency row |")
A("| AG(2,9) s=2 | Grundy distribution is machine-readable, but the terminal "
  "counts `6:92, 7:1050, 8:1659, 9:7, 10:36` occur only in the K1358 artifact "
  "note | usable (the parity class is not in doubt) but the maximal column has "
  "no dump-level provenance |")
A("| M(4) inversive s=3 | no maximal-by-size column; `{5: 2040}` is **derived** "
  "from `max_safe_size = min_maximal_size = 5` and the non-empty layer 5 | "
  "derived, not observed |")
single_size = [r for r in RECORDS if r.n_sizes == 1]
A("| the %d records with a **single** maximal size | the hypothesis holds by "
  "*gradedness* - there is only one parity class because there is only one size "
  "| weak evidence: they exercise the sufficient direction only trivially and "
  "cannot distinguish the two directions |"
  % len(single_size))
A("")
A("**Single-size records** (hypothesis holds by gradedness): "
  + ", ".join("`%s`" % r.key.replace("|", " ") for r in single_size) + ".")
A("")
A("Records that would have been **unusable** (one column missing entirely) were "
  "excluded by construction; the corpus is unusual in that essentially every "
  "recorded spectrum publishes both columns. The only complete-table record with "
  "no dump at all is W_24 s=8.")
A("")
A("### 4.3 Records dropped for missing columns (data insufficiency)")
A("")
A("The following recorded spectra were **not** admitted because one of the two "
  "columns is missing - they are data gaps, not counterexamples:")
A("")
A("| spectrum | what is recorded | what is missing |")
A("|---|---|---|")
A("| AG(2,3) 4-concyclic game | `safe 274`, `K = 5`, `min maximal = 5`, Grundy "
  "`{0:129, 1:145}` (`research/experiments/finite-field-kyouen-20261120/README.md`, "
  "§3 table) | the **count** of maximal 5-sets (size is known, distribution is "
  "not) |")
A("| AG(2,5) 4-concyclic game | `safe 29,226`, `K = 6`, `min maximal = 3`, Grundy "
  "`{0:11,825, 1:9,301, 2:8,100}` (same table) | per-size maximal counts. The "
  "parity class is certainly **mixed** (a maximal 3-set and a 6-set both exist) "
  "and max Grundy is 2, so the row would land in cell B - but the size "
  "distribution is unrecorded |")
A("| PG(2,5) s=3 blocking game | `K_3 = 11` from the ILP (`K1295`, K_3 table) | "
  "the full spectrum (no Grundy DP for q=5) |")
A("| M(q) inversive for q >= 11 | `K` only (e.g. `K(19) = 14`, `K(17) = 13`) | "
  "any Grundy or maximal-size distribution |")
A("")
A("Neither partial AG-circle row would change the 2x2 shape: one is a single-size "
  "(uniform) row with max Grundy 1, the other a mixed row with max Grundy 2.")
A("")

A("## 5. What the criterion does *not* say: two sharpness caveats")
A("")
A("### 5.1 The pointwise strengthening is false")
A("")
A("The criterion is a statement about the **board** (equivalently, about a "
  "position together with its whole subtree). The naive pointwise reading "
  "\"position S has mixed local parity => Grundy(S) >= 2\" is **false**, and the "
  "corpus documents this explicitly:")
A("")
A("* K1298 records 6,757 of 20,539 examined positions where the maximal extensions of "
  "`S` are parity-mixed yet `Grundy(S) <= 1` (its counterexample: n=5, s=2, "
  "blocks `{(0,2),(0,4),(1,2),(2,4),(1,3,4),(0,2,3,4)}`, `S = {}`, six maximal "
  "extensions of mixed parity, `Grundy(S) = 1`). The `>= 2` value appears "
  "strictly below `S`.")
A("* The GQ(2,2) doily data of this experiment makes the same point quantitatively "
  "(§5.2): at size 4, **1,125 positions have mixed local parity yet Grundy 0**.")
A("")
A("So the correct local statement is: *mixed local parity of S  <=>  some "
  "descendant of S has Grundy >= 2*, while `Grundy(S)` itself may be 0 or 1. In "
  "the doily at size 5 the same split shows up one level down: the 1,566 "
  "mixed-parity 5-sets carry Grundy 1 and 2, and only the 720 with Grundy 2 are "
  "witnesses of the mix.")
A("")
A("### 5.2 Aggregate local audit (GQ(2,2) doily, the only record publishing "
  "per-size parity classes)")
A("")
A("`doily_spectrum.json` publishes, for every size `k`, how many positions have "
  "even / odd / mixed maximal-extension parity, together with the Grundy "
  "distribution per size. Aggregated per size, \"some position of size `k` has "
  "mixed local parity\" should coincide with \"some position of size `>= k` has "
  "Grundy `>= 2`\".")
A("")
A("| s | sizes checked | agreements |")
A("|---|---:|---:|")
for la in local_audit:
    A("| %d | %d | %d |" % (la["s"], la["n_rows"], la["n_consistent"]))
A("")
for la in local_audit:
    A("GQ(2,2) s=%d detail:" % la["s"])
    A("")
    A("| size | positions | mixed local parity | max G at size >= k | consistent |")
    A("|---:|---:|---:|---:|---|")
    for row in la["rows"]:
        A("| %d | %s | %s | %d | %s |"
          % (row["size"], f"{row['positions']:,}", f"{row['mixed_local_parity']:,}",
             row["max_g_at_or_above"], "yes" if row["consistent"] else "**NO**"))
    A("")
A("This is an *aggregate* check (the dumps do not record per-position subtrees), "
  "but it is strictly finer than the board-level table: it confirms the local "
  "form at every intermediate size, including sizes where local parity is "
  "uniform although the board as a whole is mixed.")
A("")

A("## 6. Max Grundy versus the number of distinct maximal sizes")
A("")
A("### 6.1 Grouped by number of distinct maximal sizes")
A("")
A("| distinct maximal sizes | records | parity-uniform | parity-mixed | max G "
  "(uniform) | max G (mixed) | mixed max-G values |")
A("|---:|---:|---:|---:|---:|---:|---|")
for row in nsize_rows:
    A("| %d | %d | %d | %d | %s | %s | %s |"
      % (row["n_distinct"], row["n_records"], row["uniform"], row["mixed"],
         row["max_g_uniform"] if row["max_g_uniform"] is not None else "-",
         row["max_g_mixed"] if row["max_g_mixed"] is not None else "-",
         row["mixed_max_g_values"] or "-"))
A("")
A("Reading: **a wider maximal-size spread does not by itself raise the Grundy "
  "values.** The widest uniform-parity records have several maximal sizes and "
  "still max out at 1:")
A("")
A("| board | s | maximal sizes | distinct | spread | max G |")
A("|---|---:|---|---:|---:|---:|")
for r in wide_uniform[:10]:
    if r.uniform:
        A("| %s | %d | %s | %d | %d | %d |"
          % (r.board, r.s, fmt_maximal(r), r.n_sizes, r.spread, r.max_g))
A("")
A("Conversely, mixed parity already produces `>= 2` with as few as **two** "
  "maximal sizes (e.g. AG(2,4) s=3 at 8/9, AG(2,5) s=2 at 5/6, W_24 s=7 at "
  "12/13, M(5) at 5/6), so the number of sizes is neither necessary nor "
  "sufficient for a large Grundy value.")
A("")
A("### 6.2 Among mixed-parity records")
A("")
A("| board | s | maximal sizes | distinct | spread | max G |")
A("|---|---:|---|---:|---:|---:|")
for r in sorted(mixed, key=lambda r: (r.n_sizes, r.spread, r.key)):
    A("| %s | %d | %s | %d | %d | %d |"
      % (r.board, r.s, fmt_maximal(r), r.n_sizes, r.spread, r.max_g))
A("")
A("| spread (max - min maximal size) | mixed records | max-G values | mean max G |")
A("|---:|---:|---|---:|")
for row in range_rows:
    A("| %d | %d | %s | %s |"
      % (row["spread"], row["n"], row["max_g_values"], row["mean_max_g"]))
A("")
A("Spearman rank correlation on the %d mixed records: "
  "`rho(n_distinct_sizes, max G) = %.2f`, `rho(spread, max G) = %.2f`. "
  "Both are weak-to-moderate and clearly non-monotone at the small sample size, "
  "and there are explicit inversions:"
  % (len(mixed), sp_n or 0.0, sp_r or 0.0))
A("")
A("* **grid3x3 s=2** has only two maximal sizes (5 and 6, spread 1) but reaches "
  "max Grundy **3**.")
A("* **AG(2,5) s=3** has three maximal sizes (9/10/11, spread 2) and reaches **4**, "
  "more than **PG(2,4) s=4** (four sizes, spread 4, max 3) and **PG(2,9) s=2** "
  "(four sizes, spread 4, max 2).")
A("* The corpus maximum **5** occurs at **AG(2,9) circle s=3**, which needs five "
  "maximal sizes - but the same count of five does not occur elsewhere, so this "
  "is a single data point, not a trend.")
A("")
A("**Conclusion for the sharpness question.** Parity is the exact discriminator "
  "(0 failures in %d records, matching the proof). Beyond the yes/no threshold, "
  "the *magnitude* of the maximum Grundy value is not explained by how many "
  "maximal sizes exist or by how wide the size spread is; it is a property of the "
  "board's block structure (compare M(8) and Sz(8), same 65 points and same three "
  "maximal sizes 5/6/7, but max Grundy 2 versus 3)." % len(RECORDS))
A("")

A("## 7. Evidence paths")
A("")
A("| path | role |")
A("|---|---|")
seen = set()
for r in RECORDS:
    for path, _ in r.evidence:
        if path in seen:
            continue
        seen.add(path)
        A("| `%s` | maximal sizes and/or Grundy set for `%s` |"
          % (path, r.key.replace("|", " ")))
A("")
A("Knowledge items used: `K1298` (the criterion, proof and small-board "
  "verification), `K1058`, `K1253`, `K1254`, `K1293`, `K1295`, `K1300`, `K1333`, "
  "`K1335`, `K1339`, `K1340`, `K1341`, `K1342`, `K1343`, `K1352`, `K1354`, "
  "`K1355`, `K1356`, `K1357`, `K1358`, `K1361`, `K1364`, `K1376`, `K1381`, "
  "`K1385`, `K1386`, `K1388`.")
A("")

A("## 8. Reproduction")
A("")
A("```powershell")
A("python research/experiments/gq22-spread-blocking-20261201/independent_meta/"
  "build_meta.py")
A("```")
A("")
A("The script re-parses every cited dump and raises `AssertionError` on any "
  "mismatch, then rewrites `meta.json` and this file. `scan_all_dumps.py` is the "
  "exploratory reader used to find the records (a broad scan of "
  "`research/experiments/*/output` found 88 `SIZE`+`GRUNDY` dumps; the 63 records "
  "here are the distinct `(board, s)` games among them, plus the table-only "
  "W_24 s=8 row and the records whose Grundy set is published in JSON rather than "
  "in `GRUNDY` rows (the cap-game censuses PG(2,8)/PG(2,9), the AG(2,9) cone "
  "spectrum, the doily / grid3x3 / s=1 small boards, and M(4)).")
A("")

with open(os.path.join(HERE, "META.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(L) + "\n")

# ------------------------------------------------------------------ console
print("records: %d (core %d, supp %d)" % (len(RECORDS), len(core), len(supp)))
print("contingency all:", CT["all"])
print("contingency core:", CT["core"])
print("failures:", [r.key for r in failures])
print("circular:", [r.key for r in circular])
print("kitem-only maximal:", [r.key for r in kitem_only])
print("derived maximal:", [r.key for r in derived_m])
print("spearman(n_sizes,maxG | mixed) = %.3f" % sp_n)
print("spearman(spread,maxG | mixed) = %.3f" % sp_r)
for la in local_audit:
    print("local audit s=%d: %d/%d consistent"
          % (la["s"], la["n_consistent"], la["n_rows"]))
print("max G overall:", max(r.max_g for r in RECORDS),
      "at", [r.key for r in RECORDS if r.max_g == max(x.max_g for x in RECORDS)])
print("wrote META.md and meta.json")
