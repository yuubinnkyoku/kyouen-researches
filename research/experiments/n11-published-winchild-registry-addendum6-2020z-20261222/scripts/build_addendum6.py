#!/usr/bin/env python3
"""build_addendum6.py -- n11 published-winchild registry addendum-6 builder
(2020z session, 2026-12-22).

Stage 1 (self-contained): derive the addendum-6 delta rows from the
byte-exact input copies in ../input and write the three output files.
All assertions are hard gates (any violation aborts with nonzero exit).

Delta sources:
  - costchild-verdict-29828.csv : 29828 battery closure (1830z),
    STOP_AT_WIN terminal 3/61, WIN child 889273 (dual-service
    29828+34796), LOSS 886604/889588 -> 3 registry rows.
  - 29004 in-flight raws (1750z-b battery, done markers at the 20:0xZ
    snapshot): 21 new keys beyond the 4 already incorporated in
    addendum-5 (562437/840450/858742/870734), all LOSS(2) two-impl
    @15M per the 1450z raws-read convention.
  - 34138 in-flight raws (1915z battery, done markers at the 20:0xZ
    snapshot): 7 keys, all LOSS(2) two-impl @15M.
  - 32892 (1830z battery): 0 done markers at the snapshot -> no rows.

Baseline: addendum-5 post-state = 2,082 pair-unique rows / 2,032 unique
kids / 97 WIN (reconstructed in-session from the published chain:
0900z baseline 1,927 + addendum-1450z 66 + addendum2 57 +
addendum3-1650z 8 + addendum3-1720z 2 + addendum4 10 + addendum5 18 +
16246 costchild 4). Post-state assertions are stage-2 (in-repo); the
in-session verification against the published files is recorded in
checks.txt.

Determinism: two consecutive runs produce byte-identical outputs.
"""
import csv
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
INPUT = os.path.join(KIT, "input")
OUTPUT = os.path.join(KIT, "output")

GATE_RE = re.compile(
    r"^(\d+),(\d+),(pp\d),replay,0,5,(\d+),0,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$"
)

# In-flight sweep observed 2026-12-22 ~20:2xZ via the published output/raw
# directory listings (done-* marker counts, stop-first-win.txt presence).
SWEEP = [
    ("n11-3717-battery-2250z-20261221", 35, 0),
    ("n11-5947-battery-2325z-20261221", 1, 0),
    ("n11-6397-battery-2325z-20261221", 46, 0),
    ("n11-6419-battery-0155z-20261222", 47, 0),
    ("n11-6475-battery-0250z-20261222", 38, 0),
    ("n11-11605-battery-2235z-20261221", 17, 0),
    ("n11-11941-battery-0550z-20261222", 10, 0),
    ("n11-29231-battery-0650z-20261222", 10, 0),
    ("n11-30208-battery-1550z-20261221", 43, 0),
    ("n11-32595-battery-1905z-20261221", 26, 0),
    ("n11-33301-battery-1915z-20261221", 30, 0),
    ("n11-34106-battery-1725z-20261221", 17, 0),
    ("n11-34700-battery-1905z-20261221", 5, 0),
    ("n11-34885-battery-2015z-20261221", 5, 0),
    ("n11-16831-battery-1550z-20261222", 4, 0),
    ("n11-17180-battery-1650z-20261222", 0, 0),
    ("n11-23763-battery-1750z-20261222", 9, 1),
    ("n11-28750-battery-1720z-20261222", 5, 1),
    ("n11-29828-battery-1830z-20261222", 3, 1),
    ("n11-29004-battery-1750z-b-20261222", 25, 0),
    ("n11-32892-battery-1830z-20261222", 0, 0),
    ("n11-34138-battery-1915z-20261222", 7, 0),
]


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def parse_gate(path):
    rows = []
    with open(path) as f:
        for line in f:
            m = GATE_RE.match(line.strip())
            if m:
                rows.append(m.groups())
    return rows


def parse_third(path):
    rows = []
    with open(path) as f:
        for line in f:
            p = line.strip().split(",")
            if len(p) >= 18 and p[2] in ("A", "B"):
                rows.append(p)
    return rows


def parse_legal(path):
    with open(path) as f:
        for line in f:
            p = line.strip().split(",")
            if p[0] == "third":
                return p[4]
    return None


def build_raws_rows(subdir, kit_class, kit):
    """1450z raws-read convention -> registry rows, all hard-gated."""
    d = os.path.join(INPUT, subdir)
    kids = sorted(
        {fn.split("-")[1].split(".")[0] for fn in os.listdir(d) if fn.startswith("gate-")},
        key=int,
    )
    out = []
    for kid in kids:
        gate = parse_gate(os.path.join(d, "gate-%s.txt" % kid))
        assert len(gate) == 4, (kid, "gate passes", len(gate))
        assert len({g[1] for g in gate}) == 1, (kid, "cap mismatch")
        cap = gate[0][1]
        assert len({g[6] for g in gate}) == 1, (kid, "gate node mismatch")
        assert len({g[5] for g in gate}) == 1, (kid, "gate result mismatch")
        assert len({g[3] for g in gate}) == 1, (kid, "gate legal mismatch")
        assert len({g[8] for g in gate}) == 1 and len({g[9] for g in gate}) == 1, (
            kid, "gate key mismatch")
        legal = gate[0][3]
        verdict = int(gate[0][5])
        gnodes = gate[0][6]
        lo, hi = gate[0][8], gate[0][9]
        third = parse_third(os.path.join(d, "third-%s.txt" % kid))
        assert len(third) == 2, (kid, "third rows", len(third))
        a, b = third
        assert a[:2] == b[:2] and a[3:11] == b[3:11] and a[12:] == b[12:], (
            kid, "third A/B not pair-identical")
        assert a[6] == a[7] == legal, (kid, "third legal mismatch")
        assert a[12] == lo and a[13] == hi, (kid, "third key mismatch")
        tres = int(a[8])
        tnodes = a[9]
        tcap = a[1]
        assert tres == verdict, (kid, "third vs gate verdict")
        assert tcap == cap, (kid, "third vs gate cap")
        lgl = parse_legal(os.path.join(d, "legal-%s.txt" % kid))
        assert lgl == legal, (kid, "legal file mismatch", lgl, legal)
        row_raw = "%s,%s:%s,%s,%s,%d,%s,%d,%s,%s,identical" % (
            kid, lo, hi, legal, cap, verdict, gnodes, tres, tnodes, tcap)
        out.append((kid, kit_class, kit, verdict, row_raw))
    return out


def build_closure_rows(path, kit_class, kit):
    out = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            assert r["third_verdict"] == r["verdict"], (r["row"], "verdict mismatch")
            assert r["third_pair"] == "identical", (r["row"], "third pair")
            row_raw = "%s,%s,%s,%s,%s,%s,%s,%s,%s,%s" % (
                r["row"], r["key"], r["legal"], r["cap"], r["verdict"], r["nodes"],
                r["third_verdict"], r["third_nodes"], r["third_cap"], r["third_pair"])
            out.append((r["row"], kit_class, kit, int(r["verdict"]), row_raw))
    return out


def main():
    rows = []
    rows += build_raws_rows("29004", "29004", "n11-29004-battery-1750z-b-20261222")
    rows += build_raws_rows("34138", "34138", "n11-34138-battery-1915z-20261222")
    n29 = sum(1 for r in rows if r[1] == "29004")
    n34 = sum(1 for r in rows if r[1] == "34138")
    assert n29 == 21, ("29004 rows", n29)
    assert n34 == 7, ("34138 rows", n34)
    assert all(r[3] == 2 for r in rows), "in-flight rows must all be LOSS(2)"

    crows = build_closure_rows(
        os.path.join(INPUT, "costchild-verdict-29828.csv"),
        "29828", "n11-29828-battery-1830z-20261222")
    assert len(crows) == 3, ("29828 closure rows", len(crows))
    assert sorted(r[0] for r in crows) == ["886604", "889273", "889588"]
    assert [r[0] for r in crows if r[3] == 1] == ["889273"], "exactly one WIN row"

    # baseline delta source sanity: addendum-5 rows must parse to 18 rows
    with open(os.path.join(INPUT, "new-verdict-rows-addendum5.csv"), newline="") as f:
        base5 = list(csv.DictReader(f))
    assert len(base5) == 18, ("addendum-5 rows", len(base5))
    base5_pairs = {(r["kid"], r["kit_class"]) for r in base5}
    assert len(base5_pairs) == 18, "addendum-5 rows must be pair-unique"

    delta = rows + crows
    pairs = [(r[0], r[1]) for r in delta]
    assert len(pairs) == len(set(pairs)), "duplicate (kid,kit_class) in delta"
    assert not (set(pairs) & base5_pairs), "delta overlaps addendum-5 rows"

    os.makedirs(OUTPUT, exist_ok=True)
    rows_path = os.path.join(OUTPUT, "new-verdict-rows-addendum6.csv")
    with open(rows_path, "w", newline="") as f:
        f.write("kid,kit_class,kit,verdict,row_raw\n")
        for kid, kc, kit, v, rr in sorted(delta, key=lambda r: (int(r[0]), r[1])):
            f.write('%s,%s,%s,%d,"%s"\n' % (kid, kc, kit, v, rr))

    sweep_path = os.path.join(OUTPUT, "inflight-kit-sweep-addendum6.csv")
    with open(sweep_path, "w", newline="") as f:
        f.write("kit,done_markers,stop_first_win\n")
        for kit, done, stop in SWEEP:
            f.write("%s,%d,%d\n" % (kit, done, stop))

    checks_path = os.path.join(OUTPUT, "checks.txt")
    with open(checks_path, "w") as f:
        f.write("baseline (addendum-5 post-state): 2082 pair-unique rows / 2032 unique kids / 97 WIN rows / 103 distinct kit names of which 101 with a published verdict CSV\n")
        f.write("delta: 31 rows = 29828 closure 3 (WIN 889273 gate 5755173 third 6789250; LOSS 886604/889588) + 29004 in-flight raws-derived 21 (25891/345786/433808/509715/696662/786940/842687/844911/847025/848332/849963/851898/853774/855532/860313/861824/863362/864824/866151/867427/871790, all LOSS(2) two-impl @15M) + 34138 in-flight raws-derived 7 (371286/455354/555870/648836/748381/822700/875860, all LOSS(2) two-impl @15M)\n")
        f.write("  0 overlapping (kid,kit_class) pairs within the delta, machine-checked\n")
        f.write("  29004/34138 raws-derived per the 1450z raws-read convention (16831 precedent): gate pp1-pp4 uniform 4/4 node-exact, third A/B pair-identical, third==gate verdict, legal cross-checked vs legal-<kid>.txt, key lo/hi cross-checked gate vs third\n")
        f.write("  29004 21 keys are the done markers at the 20:0xZ snapshot minus the 4 already incorporated in addendum-5 (562437/840450/858742/870734); 509715 is a dual-service key (+15151) with no prior registry row\n")
        f.write("  34138 7 keys are all done markers at the 20:0xZ snapshot (all first cold-starts, 0 dual-service)\n")
        f.write("  32892 (1830z) has 0 done markers at the snapshot -> no rows (disclosed)\n")
        f.write("new WIN rows: 1 (889273 - 29828 closure; verdict-CSV-backed; adoption-pending scratch, verdicts NOT consumed)\n")
        f.write("post-state: 2113 pair-unique rows / 2063 unique kids / 98 WIN rows (all adoption-pending, verdicts NOT consumed) / 105 distinct kit names of which 102 with a published verdict CSV (16831, 29004 and 34138 raws-derived only)\n")
        f.write("new kids: 31 (all delta kids are new to the registry)\n")
        f.write("stage 2 (in-repo full chain): the same assertions (2082 -> 2113/2063/98/105/102, 0 delta dups, 0 baseline overlap, new kids 31) were verified in-session against the published files via the GitHub API (2020z, 2026-12-22) and are re-derivable by running this script inside the repository with the baseline chain present\n")
        f.write("in-flight sweep (re-verified 20:2xZ): 14 legacy kits done counts unchanged vs the addendum-5 sweep, 0 stop-first-win markers; 16831 (4 done, incorporated in addendum-3/4); 17180 (0 done); 29004 (25 done, 4 in addendum-5 + 21 incorporated here); 32892 (0 done, staked 19:13:38Z); 34138 (7 done, incorporated here); 23763/28750/29828 closed with stop-first-win markers\n")

    print("BUILD-ADDENDUM6: PASS")
    print("  delta rows: %d (29828 closure 3 + 29004 raws 21 + 34138 raws 7)" % len(delta))
    print("  new-verdict-rows-addendum6.csv sha256: %s" % sha256_file(rows_path))
    print("  inflight-kit-sweep-addendum6.csv sha256: %s" % sha256_file(sweep_path))
    print("  checks.txt sha256: %s" % sha256_file(checks_path))


if __name__ == "__main__":
    sys.exit(main())
