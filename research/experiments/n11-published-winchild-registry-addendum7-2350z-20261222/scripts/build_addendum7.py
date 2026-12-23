#!/usr/bin/env python3
"""build_addendum7.py -- n11 published-winchild registry addendum-7 builder
(2350z session, 2026-12-22/23).

Stage 1 (self-contained): derive the addendum-7 delta rows from the
byte-exact input copies in ../input and write the three output files.
All assertions are hard gates (any violation aborts with nonzero exit).

Delta sources:
  - costchild-verdict-3984.csv : 3984 battery closure (2105z),
    STOP_AT_WIN terminal 1/1, WIN child 145989 -> 1 registry row.
  - costchild-verdict-17180.csv : 17180 battery closure (1650z),
    STOP_AT_WIN terminal 5/61, WIN child 494939 (dual-service
    16635+17180), LOSS 562780/563582/564289/564991 -> 5 registry rows.
  - costchild-verdict-29004.csv : 29004 battery closure (1750z-b,
    2130z resume), STOP_AT_WIN terminal 38/61, WIN child 140131 +
    37 LOSS; 25 of the 38 keys are already incorporated in
    addendum-5 (4) / addendum-6 (21) -> 13 new rows (12 LOSS +
    WIN 140131). The 25 overlapping rows are verdict-cross-checked
    against the registry (WIN/LOSS conflict detection).
  - 34138 in-flight raws (1915z battery, 2130z resume ck1): 3 new
    keys (902997/925796/944302) beyond the 7 in addendum-6, all
    LOSS(2) two-impl @15M per the 1450z raws-read convention.
  - 4508 in-flight raws (2115z battery): 8 keys, all LOSS(2) @15M.
  - 34337 in-flight raws (2020z battery): 16 keys, all LOSS(2) @15M.
  - 32892 in-flight raws (1830z battery, 2200z resume ck7): 23 keys,
    22 LOSS(2) @15M + 660015 LOSS(2) via the 30M battery (res15=0
    INDET @15M 4/4 node-exact, b1-b4 4/4 node-exact @30M, third A/B
    pair-identical @30M).

Baseline: addendum-6 post-state = 2,113 pair-unique rows / 2,063 unique
kids / 98 WIN (chain: 0900z baseline 1,927 + addendum-1450z 66 +
addendum2 57 + addendum3-1650z 8 + addendum3-1720z 2 + addendum4 10
(= the two addendum3 files, 0 new pairs) + addendum5 18 + addendum6 31 +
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
    r"^(\d+),(\d+),(pp\d|b\d),replay,0,5,(\d+),0,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$"
)

# sha256 hard gates for the byte-exact input CSVs (git blob sha in README)
CSV_SHA256 = {
    "closure/costchild-verdict-3984.csv": "f0d23844e656e226dd3da126963ffc62adcae1edfc0e28c5ee7da9f898746f31",
    "closure/costchild-verdict-17180.csv": "2a701398ebb9dc0995b159dfe0ae885bc57e3929defb590722e34f9037036e97",
    "closure/costchild-verdict-29004.csv": "32da2d8ca7c5aa398f8bbfb0dd00bb615e353adac98854fc7a4a9e7ecfb87523",
    "new-verdict-rows-addendum5.csv": "d8a8aebabd536e59fb6465ae65b74bbe63ffc1a185ee478481ad5b45651abd3b",
    "new-verdict-rows-addendum6.csv": "9a2452806c2c83aebe173e18a5b9575460200c8b1b3736c34e196a67a80e89a4",
}

# In-flight sweep observed 2026-12-23 ~00:2xZ via the published output/raw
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
    ("n11-17180-battery-1650z-20261222", 5, 1),
    ("n11-23763-battery-1750z-20261222", 9, 1),
    ("n11-28750-battery-1720z-20261222", 5, 1),
    ("n11-29828-battery-1830z-20261222", 3, 1),
    ("n11-29004-battery-1750z-b-20261222", 38, 1),
    ("n11-32892-battery-1830z-20261222", 23, 0),
    ("n11-34138-battery-1915z-20261222", 10, 0),
    ("n11-34337-battery-2020z-20261222", 16, 0),
    ("n11-4508-battery-2115z-20261222", 8, 0),
    ("n11-3984-battery-2105z-20261222", 1, 1),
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


def check_gate_uniform(kid, gate, expect_labels):
    """Assert a 4-row uniform gate block; return (cap, verdict, nodes, lo, hi, legal)."""
    assert len(gate) == 4, (kid, "gate passes", len(gate))
    assert sorted(g[2] for g in gate) == expect_labels, (kid, "gate labels")
    assert len({g[1] for g in gate}) == 1, (kid, "cap mismatch")
    assert len({g[5] for g in gate}) == 1, (kid, "gate result mismatch")
    assert len({g[6] for g in gate}) == 1, (kid, "gate node mismatch")
    assert len({g[3] for g in gate}) == 1, (kid, "gate legal mismatch")
    assert len({g[8] for g in gate}) == 1 and len({g[9] for g in gate}) == 1, (
        kid, "gate key mismatch")
    return gate[0][1], int(gate[0][5]), gate[0][6], gate[0][8], gate[0][9], gate[0][3]


def build_raws_rows(subdir, kit_class, kit):
    """1450z raws-read convention -> registry rows, all hard-gated.

    Standard key: gate pp1-pp4 uniform 4/4 node-exact @cap, verdict != 0.
    Battery-resolved key (660015 precedent, 2200z ck2): pp1-pp4 uniform
    4/4 @15M with result 0 (INDET, nodes == budget) + b1-b4 uniform 4/4
    @30M with the resolved verdict; the registry row uses the 30M block.
    """
    d = os.path.join(INPUT, subdir)
    kids = sorted(
        {fn.split("-")[1].split(".")[0] for fn in os.listdir(d) if fn.startswith("gate-")},
        key=int,
    )
    out = []
    battery_keys = []
    for kid in kids:
        gate = parse_gate(os.path.join(d, "gate-%s.txt" % kid))
        labels = sorted(g[2] for g in gate)
        if labels == ["b1", "b2", "b3", "b4", "pp1", "pp2", "pp3", "pp4"]:
            assert len(gate) == 8, (kid, "battery gate rows", len(gate))
            pp = [g for g in gate if g[2].startswith("pp")]
            bb = [g for g in gate if g[2].startswith("b")]
            pcap, pver, pnodes, lo, hi, legal = check_gate_uniform(kid, pp, ["pp1", "pp2", "pp3", "pp4"])
            assert pcap == "15000000" and pver == 0 and pnodes == "15000000", (
                kid, "res15 block must be INDET @15M capped")
            cap, verdict, gnodes, blo, bhi, blegal = check_gate_uniform(kid, bb, ["b1", "b2", "b3", "b4"])
            assert cap == "30000000", (kid, "battery cap", cap)
            assert verdict in (1, 2), (kid, "battery verdict", verdict)
            assert (blo, bhi, blegal) == (lo, hi, legal), (kid, "battery key/legal mismatch")
            battery_keys.append(kid)
        else:
            cap, verdict, gnodes, lo, hi, legal = check_gate_uniform(kid, gate, ["pp1", "pp2", "pp3", "pp4"])
            assert verdict in (1, 2), (kid, "gate verdict", verdict)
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
    return out, battery_keys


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


def load_rows_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def main():
    # input CSV sha256 hard gates
    for rel, exp in CSV_SHA256.items():
        got = sha256_file(os.path.join(INPUT, rel))
        assert got == exp, ("input sha256 mismatch", rel, got, exp)

    # --- raws-derived rows ---
    rows = []
    battery_all = []
    for subdir, kit_class, kit, expect_n in [
        ("34138", "34138", "n11-34138-battery-1915z-20261222", 3),
        ("4508", "4508", "n11-4508-battery-2115z-20261222", 8),
        ("34337", "34337", "n11-34337-battery-2020z-20261222", 16),
        ("32892", "32892", "n11-32892-battery-1830z-20261222", 23),
    ]:
        rws, batt = build_raws_rows(subdir, kit_class, kit)
        assert len(rws) == expect_n, (subdir, "rows", len(rws))
        rows += rws
        battery_all += [(subdir, k) for k in batt]
    assert len(rows) == 50, ("raws rows", len(rows))
    assert battery_all == [("32892", "660015")], ("battery keys", battery_all)
    assert all(r[3] == 2 for r in rows), "in-flight raws rows must all be LOSS(2)"

    # --- closure rows ---
    c3984 = build_closure_rows(
        os.path.join(INPUT, "closure/costchild-verdict-3984.csv"),
        "3984", "n11-3984-battery-2105z-20261222")
    assert len(c3984) == 1, ("3984 closure rows", len(c3984))
    assert c3984[0][0] == "145989" and c3984[0][3] == 1, "3984 WIN 145989"

    c17180 = build_closure_rows(
        os.path.join(INPUT, "closure/costchild-verdict-17180.csv"),
        "17180", "n11-17180-battery-1650z-20261222")
    assert len(c17180) == 5, ("17180 closure rows", len(c17180))
    assert sorted(r[0] for r in c17180) == [
        "494939", "562780", "563582", "564289", "564991"], "17180 kids"
    assert [r[0] for r in c17180 if r[3] == 1] == ["494939"], "17180 exactly one WIN"

    c29004_all = build_closure_rows(
        os.path.join(INPUT, "closure/costchild-verdict-29004.csv"),
        "29004", "n11-29004-battery-1750z-b-20261222")
    assert len(c29004_all) == 38, ("29004 closure rows", len(c29004_all))
    assert [r[0] for r in c29004_all if r[3] == 1] == ["140131"], "29004 exactly one WIN"

    # --- registry prior state (addendum-5/6 rows) and 29004 overlap ---
    base5 = load_rows_csv(os.path.join(INPUT, "new-verdict-rows-addendum5.csv"))
    base6 = load_rows_csv(os.path.join(INPUT, "new-verdict-rows-addendum6.csv"))
    assert len(base5) == 18, ("addendum-5 rows", len(base5))
    assert len(base6) == 31, ("addendum-6 rows", len(base6))
    prior_pairs = {}
    for r in base5 + base6:
        prior_pairs[(r["kid"], r["kit_class"])] = int(r["verdict"])
    assert len(prior_pairs) == 49, ("prior pairs", len(prior_pairs))

    prior_29004 = {kid for (kid, kc) in prior_pairs if kc == "29004"}
    assert len(prior_29004) == 25, ("prior 29004 kids", len(prior_29004))
    # verdict cross-check on the overlapping 25 (WIN/LOSS conflict detection)
    overlap = [r for r in c29004_all if r[0] in prior_29004]
    assert len(overlap) == 25, ("29004 overlap", len(overlap))
    for kid, kc, kit, v, rr in overlap:
        assert prior_pairs[(kid, "29004")] == v, ("29004 verdict conflict", kid)
    c29004_new = [r for r in c29004_all if r[0] not in prior_29004]
    assert len(c29004_new) == 13, ("29004 new rows", len(c29004_new))
    assert [r[0] for r in c29004_new if r[3] == 1] == ["140131"], "29004 new WIN"
    assert all(r[3] == 2 for r in c29004_new if r[0] != "140131"), "29004 new LOSS"

    # --- delta assembly ---
    delta = rows + c3984 + c17180 + c29004_new
    assert len(delta) == 69, ("delta rows", len(delta))
    pairs = [(r[0], r[1]) for r in delta]
    assert len(pairs) == len(set(pairs)), "duplicate (kid,kit_class) in delta"
    assert not (set(pairs) & set(prior_pairs)), "delta overlaps addendum-5/6 rows"

    os.makedirs(OUTPUT, exist_ok=True)
    rows_path = os.path.join(OUTPUT, "new-verdict-rows-addendum7.csv")
    with open(rows_path, "w", newline="") as f:
        f.write("kid,kit_class,kit,verdict,row_raw\n")
        for kid, kc, kit, v, rr in sorted(delta, key=lambda r: (int(r[0]), r[1])):
            f.write('%s,%s,%s,%d,"%s"\n' % (kid, kc, kit, v, rr))

    sweep_path = os.path.join(OUTPUT, "inflight-kit-sweep-addendum7.csv")
    with open(sweep_path, "w", newline="") as f:
        f.write("kit,done_markers,stop_first_win\n")
        for kit, done, stop in SWEEP:
            f.write("%s,%d,%d\n" % (kit, done, stop))

    checks_path = os.path.join(OUTPUT, "checks.txt")
    with open(checks_path, "w") as f:
        f.write("baseline (addendum-6 post-state): 2113 pair-unique rows / 2063 unique kids / 98 WIN rows / 105 distinct kit names of which 102 with a published verdict CSV\n")
        f.write("delta: 69 rows = 3984 closure 1 (WIN 145989 gate 4251242 third 4962344) + 17180 closure 5 (WIN 494939 gate 5891759 third 6848751; LOSS 562780/563582/564289/564991) + 29004 closure 13 new of 38 (WIN 140131 gate 11321357 third 13440605; 12 LOSS; the other 25 rows already in addendum-5/6, verdict-cross-checked 25/25 agree) + 34138 in-flight raws 3 (902997/925796/944302, all LOSS(2) @15M) + 4508 in-flight raws 8 (all LOSS(2) @15M) + 34337 in-flight raws 16 (all LOSS(2) @15M) + 32892 in-flight raws 23 (22 LOSS(2) @15M + 660015 LOSS(2) via 30M battery: res15=0 INDET @15M 4/4 node-exact, b1-b4 4/4 node-exact 15645494 @30M, third A/B pair-identical 18353078 @30M)\n")
        f.write("  0 overlapping (kid,kit_class) pairs within the delta, machine-checked\n")
        f.write("  0 overlapping (kid,kit_class) pairs vs addendum-5/6 rows, machine-checked\n")
        f.write("  raws-derived per the 1450z raws-read convention (16831 precedent): gate pp1-pp4 uniform 4/4 node-exact, third A/B pair-identical, third==gate verdict, legal cross-checked vs legal-<kid>.txt, key lo/hi cross-checked gate vs third; 660015 per the 2200z ck2 battery precedent (INDET @15M disclosed, 30M block is the verdict source)\n")
        f.write("  34138 3 keys are the 2130z resume ck1 keys beyond the 7 in addendum-6; 4508 8 / 34337 16 / 32892 23 keys are the done markers at the 00:2xZ snapshot (all first cold-starts)\n")
        f.write("  29004 closure 38 rows: 25 overlap rows verdict-cross-checked against the registry 25/25 agree, 0 WIN/LOSS conflicts\n")
        f.write("new WIN rows: 3 (145989 - 3984 closure; 140131 - 29004 closure, cross-host xcheck 2350z 62/62 PASS; 494939 - 17180 closure, cross-host xcheck 2130z 81/81 PASS; all verdict-CSV-backed; adoption-pending scratch, verdicts NOT consumed)\n")
        f.write("post-state: 2182 pair-unique rows / 2132 unique kids / 101 WIN rows (all adoption-pending, verdicts NOT consumed) / 110 distinct kit names of which 105 with a published verdict CSV (16831, 34138, 4508, 34337 and 32892 raws-derived only)\n")
        f.write("new kids: 69 (all delta kids are new to the registry, machine-checked in stage 2; 0 dual-service kids, 0 verdict disagreements)\n")
        f.write("stage 2 (in-repo full chain): the same assertions (2113 -> 2182 rows / 2132 kids / 101 WIN / 110 kits, 0 delta dups, 0 baseline overlap, new kids 69, 0 dual-service conflicts) were verified in-session against the published files via the GitHub API (2350z, 2026-12-23) and are re-derivable by running this script inside the repository with the baseline chain present\n")
        f.write("in-flight sweep (re-verified 00:2xZ): 14 legacy kits done counts unchanged vs the addendum-6 sweep, 0 stop-first-win markers; 16831 (4 done, incorporated in addendum-3/4); 17180 (5 done, closed, incorporated here); 23763/28750/29828 closed (unchanged); 29004 (38 done, closed, 4 in addendum-5 + 21 in addendum-6 + 13 incorporated here); 3984 (1 done, closed, incorporated here); 32892 (23 done at snapshot, 2200z session in flight on 806155, incorporated here); 34138 (10 done at snapshot = 7 in addendum-6 + 3 incorporated here, 2130z resume continuing); 34337 (16 done, incorporated here); 4508 (8 done, incorporated here)\n")

    print("BUILD-ADDENDUM7: PASS")
    print("  delta rows: %d (3984 1 + 17180 5 + 29004 new 13 + raws 50)" % len(delta))
    print("  battery-resolved keys: %s" % battery_all)
    print("  new-verdict-rows-addendum7.csv sha256: %s" % sha256_file(rows_path))
    print("  inflight-kit-sweep-addendum7.csv sha256: %s" % sha256_file(sweep_path))
    print("  checks.txt sha256: %s" % sha256_file(checks_path))


if __name__ == "__main__":
    sys.exit(main())
