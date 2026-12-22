#!/usr/bin/env python3
"""build_addendum5.py - registry addendum-5 builder.

Incorporates into the published-winchild registry:
  1. the 28750 battery closure verdict CSV (5 rows: WIN 873751/873840,
     LOSS 395857/561715/855096; 855096 is a node-exact re-measurement of
     the 28003-battery published row),
  2. the 23763 battery closure verdict CSV (9 rows: WIN 753380,
     LOSS 549345/684015/716705/739699/760060/760112/760113/760114;
     716705/739699 are the pre-measured dual-service keys),
  3. the 29004 battery in-flight raws-derived rows (4 keys:
     562437/840450/858742/870734, all LOSS(2) two-impl; per the 1450z
     raws-read convention, same as the 16831 rows in addendum-3/4).

Baseline chain (addendum-4 post-state, 2,064 pair-unique rows):
  published-verdict-rows.csv (0900z registry, 1,927)
  + new-verdict-rows-addendum-1450z.csv (66)
  + new-verdict-rows-addendum2.csv (57)
  + costchild-verdict-16246.csv closure (4)
  + new-verdict-rows-addendum4.csv (10 = the canonical merge of the dual
    addendum-3 kits)

Stage 1 (self-contained, always runs): parse the kit inputs, derive the
29004 rows from the raws with uniformity/pair-identity assertions,
assert formats and delta-internal uniqueness, write the outputs.

Stage 2 (runs when the sibling addendum-4 kit input dir is present,
i.e. in-repo): sha256-verify the four baseline files against the
addendum-4 MANIFEST pins, re-derive the full chain and assert
2,054 -> 2,064/2,019/94/100/99, 0 delta duplicates vs the baseline,
and the post-state 2,082/2,032/97/103/101. The same numbers were
verified in-session (1720z, 2026-12-22) against the published files
via the GitHub API before this kit was published.

Post-state targets: 2,082 pair-unique rows / 2,032 unique kids /
97 WIN rows / 103 distinct kit names of which 101 with a published
verdict CSV (16831 and 29004 are raws-derived only).

All rows are adoption-pending scratch. Verdicts are NOT consumed.
11x11 empty board remains UNKNOWN.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
INPUT = os.path.join(KIT, "input")
OUTPUT = os.path.join(KIT, "output")
ADD4_INPUT = os.path.join(os.path.dirname(KIT),
                          "n11-published-winchild-registry-addendum4-1750z-b-20261222",
                          "input")

KIT_28750 = "n11-28750-battery-1720z-20261222"
KIT_23763 = "n11-23763-battery-1750z-20261222"
KIT_29004 = "n11-29004-battery-1750z-b-20261222"

# sha256 pins from the published addendum-4 kit MANIFEST-sha256
# (research/experiments/n11-published-winchild-registry-addendum4-1750z-b-20261222)
BASELINE_PINS = {
    "published-verdict-rows.csv":
        "dc0be814c45a833543f236cc0f73aad06fe2a7a065a5dbdddb6256613be0d48b",
    "new-verdict-rows-addendum-1450z.csv":
        "03988159c11ce5cbb4494637112b9022b88f095a451721604b81049ba32f9ee0",
    "new-verdict-rows-addendum2.csv":
        "f70db79bf00bf8d994f10e7b4b77a130af06bfa3d03a41f44006572699193f8a",
    "costchild-verdict-16246.csv":
        "d58dfa4c7d1f8d4a241f47da2ddf67d9bff9a7dab3b1191ca31d774f75627fd4",
}

# In-flight sweep re-verified this session (1720z, 18:30-18:41Z) via
# GitHub directory listings of each kit's output/raw.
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
    ("n11-29004-battery-1750z-b-20261222", 4, 0),
    ("n11-23763-battery-1750z-20261222", 9, 1),
    ("n11-28750-battery-1720z-20261222", 5, 1),
]


def read_text(path):
    with open(path, "r", newline="") as f:
        return f.read()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def parse_registry_rows(text):
    """Parse kid,kit_class,kit,verdict,"row_raw" rows (CRLF or LF)."""
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("kid,"):
            continue
        first_quote = line.index('"')
        head = line[:first_quote].rstrip(",")
        raw = line[first_quote + 1:line.rindex('"')]
        parts = head.split(",")
        if len(parts) != 4:
            raise ValueError("bad row head: %r" % line[:80])
        rows.append((parts[0], parts[1], parts[2], parts[3], raw))
    return rows


def parse_closure_rows(text, kit_class, kit):
    """Parse closure CSV (row,key,legal,cap,verdict,...) into registry rows."""
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("row,"):
            continue
        f = line.split(",")
        if len(f) != 10:
            raise ValueError("bad closure row: %r" % line[:80])
        if f[9] != "identical":
            raise ValueError("third_pair not identical: %r" % line[:80])
        if f[4] != f[6]:
            raise ValueError("gate/third verdict disagree: %r" % line[:80])
        if f[4] not in ("1", "2"):
            raise ValueError("verdict not 1/2: %r" % line[:80])
        rows.append((f[0], kit_class, kit, f[4], line))
    return rows


def derive_29004_rows():
    """Derive the 4 in-flight raws rows from the kit raws (16831 convention)."""
    rows = []
    for kid in ["562437", "840450", "858742", "870734"]:
        gate = {}
        for line in read_text(os.path.join(INPUT, "gate-" + kid + ".txt")).splitlines():
            f = line.split(",")
            if len(f) >= 4 and f[3] == "replay":
                gate[(f[1], f[2])] = (f[9], f[10], f[6], f[12], f[13])
        third = {}
        for line in read_text(os.path.join(INPUT, "third-" + kid + ".txt")).splitlines():
            f = line.split(",")
            if len(f) > 4 and f[3] == "third":
                third[(f[1], f[2])] = f[3:]
        legal_line = read_text(os.path.join(INPUT, "legal-" + kid + ".txt")).splitlines()[0]
        legal_file = legal_line.split(",")[4]

        cap = "15000000"
        pp = sorted(k for k in gate if k[1].startswith("pp"))
        assert len(pp) == 4, (kid, "pp rows", len(pp))
        results = {gate[k][0] for k in pp}
        nodes = {gate[k][1] for k in pp}
        legals = {gate[k][2] for k in pp}
        keys = {gate[k][3] + ":" + gate[k][4] for k in pp}
        assert len(results) == 1 and len(nodes) == 1 and len(legals) == 1 and len(keys) == 1, \
            (kid, "gate not uniform")
        res = next(iter(results)); gnodes = next(iter(nodes))
        legal = next(iter(legals)); key = next(iter(keys))
        assert legal == legal_file, (kid, "legal vs legal-file", legal, legal_file)
        assert res in ("1", "2"), (kid, "res", res)

        tA = third.get((cap, "A")); tB = third.get((cap, "B"))
        assert tA is not None and tB is not None, (kid, "third rows missing")
        # third fields after prefix: [third, kid, stones, legalExp, legal, result, nodes, ...]
        assert tA[4] == tB[4] and tA[5] == tB[5] and tA[6] == tB[6], (kid, "third A/B not pair-identical")
        assert tA[4] == legal, (kid, "third legal mismatch")
        tres = tA[5]; tnodes = tA[6]
        assert tres == res, (kid, "third result vs gate", tres, res)
        raw = "%s,%s,%s,%s,%s,%s,%s,%s,%s,identical" % (kid, key, legal, cap, res, gnodes, tres, tnodes, cap)
        rows.append((kid, "29004", KIT_29004, res, raw))
    return rows


def main():
    # ---------------- Stage 1: self-contained ----------------
    d28750 = parse_closure_rows(read_text(os.path.join(INPUT, "costchild-verdict-28750.csv")), "28750", KIT_28750)
    d23763 = parse_closure_rows(read_text(os.path.join(INPUT, "costchild-verdict-23763.csv")), "23763", KIT_23763)
    d29004 = derive_29004_rows()
    assert len(d28750) == 5, len(d28750)
    assert len(d23763) == 9, len(d23763)
    assert len(d29004) == 4, len(d29004)

    delta = d28750 + d23763 + d29004
    delta_pairs = [(r[0], r[1]) for r in delta]
    assert len(set(delta_pairs)) == 18, delta_pairs
    wins = sorted(r[0] for r in delta if r[3] == "1")
    assert wins == ["753380", "873751", "873840"], wins
    assert {r[0] for r in d29004} == {"562437", "840450", "858742", "870734"}

    # ---------------- Stage 2: full-chain (in-repo) ----------------
    stage2 = os.path.isdir(ADD4_INPUT)
    stage2_lines = []
    if stage2:
        for name, pin in BASELINE_PINS.items():
            got = sha256_file(os.path.join(ADD4_INPUT, name))
            assert got == pin, ("baseline sha256 mismatch", name, got)
        pub = parse_registry_rows(read_text(os.path.join(ADD4_INPUT, "published-verdict-rows.csv")))
        add1450 = parse_registry_rows(read_text(os.path.join(ADD4_INPUT, "new-verdict-rows-addendum-1450z.csv")))
        add2 = parse_registry_rows(read_text(os.path.join(ADD4_INPUT, "new-verdict-rows-addendum2.csv")))
        c16246 = parse_closure_rows(read_text(os.path.join(ADD4_INPUT, "costchild-verdict-16246.csv")), "16246", "n11-16246-battery-1550z-20261222")
        assert (len(pub), len(add1450), len(add2), len(c16246)) == (1927, 66, 57, 4)
        base_pairs = set((r[0], r[1]) for r in pub + add1450 + add2 + c16246)
        assert len(base_pairs) == 2054, len(base_pairs)
        d4 = parse_registry_rows(read_text(os.path.join(INPUT, "new-verdict-rows-addendum4.csv")))
        assert len(d4) == 10, len(d4)
        union4 = pub + add1450 + add2 + c16246 + d4
        u4p = set((r[0], r[1]) for r in union4)
        u4k = set(r[0] for r in union4)
        u4t = set(r[2] for r in union4)
        u4w = [r for r in union4 if r[3] == "1"]
        assert len(u4p) == 2064 and len(u4k) == 2019 and len(u4w) == 94 and len(u4t) == 100, \
            (len(u4p), len(u4k), len(u4w), len(u4t))
        assert len([k for k in u4t if not k.startswith("n11-16831-")]) == 99
        overlap = [p for p in delta_pairs if p in u4p]
        assert not overlap, overlap
        union5 = union4 + delta
        u5p = set((r[0], r[1]) for r in union5)
        u5k = set(r[0] for r in union5)
        u5t = set(r[2] for r in union5)
        u5w = [r for r in union5 if r[3] == "1"]
        assert len(u5p) == 2082, len(u5p)
        assert len(u5k) == 2032, len(u5k)
        assert len(u5w) == 97, len(u5w)
        assert len(u5t) == 103, len(u5t)
        assert len([k for k in u5t if not k.startswith("n11-16831-") and not k.startswith("n11-29004-")]) == 101
        new_kids = sorted(u5k - u4k)
        assert new_kids == ["395857", "549345", "561715", "562437", "684015",
                            "753380", "760060", "760112", "760113", "760114",
                            "870734", "873751", "873840"], new_kids
        stage2_lines.append("stage 2 (in-repo full chain): baseline sha256 pins 4/4 PASS; "
                            "2054 -> 2064/2019/94/100/99 PASS; 0 delta dups vs baseline PASS; "
                            "post-state 2082/2032/97/103/101 PASS; new kids 13 PASS")
    else:
        stage2_lines.append("stage 2 (in-repo full chain): baseline sibling kit not present at build time; "
                            "the same assertions (2054 -> 2064/2019/94/100/99, 0 delta dups, "
                            "post-state 2082/2032/97/103/101, new kids 13) were verified in-session "
                            "against the published files via the GitHub API (1720z, 2026-12-22) "
                            "and are re-derivable by running this script inside the repository")

    # ---------------- outputs ----------------
    os.makedirs(OUTPUT, exist_ok=True)

    delta_sorted = sorted(delta, key=lambda r: int(r[0]))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(["kid", "kit_class", "kit", "verdict", "row_raw"])
    for r in delta_sorted:
        w.writerow(r)
    with open(os.path.join(OUTPUT, "new-verdict-rows-addendum5.csv"), "wb") as f:
        f.write(buf.getvalue().encode("utf-8"))

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(["kit", "done_markers", "stop_first_win"])
    for kit, done, sfw in SWEEP:
        w.writerow([kit, done, sfw])
    with open(os.path.join(OUTPUT, "inflight-kit-sweep-addendum5.csv"), "wb") as f:
        f.write(buf.getvalue().encode("utf-8"))

    checks = []
    checks.append("baseline (addendum-4 post-state): 2064 pair-unique rows / 2019 unique kids / 94 WIN rows / 100 kit names / 99 verdict-CSV kits")
    checks.append("delta: 18 rows = 28750 closure 5 (WIN 873751 gate 12109804 third 14368816; WIN 873840 gate 5852387 third 6727698; LOSS 395857/561715/855096) + 23763 closure 9 (WIN 753380 gate 11628652 third 13713509; LOSS 549345/684015/716705/739699/760060/760112/760113/760114) + 29004 in-flight raws-derived 4 (562437/840450/858742/870734, all LOSS(2) two-impl)")
    checks.append("  0 overlapping (kid,kit_class) pairs within the delta, machine-checked")
    checks.append("  29004 raws-derived per the 1450z raws-read convention (16831 precedent): gate pp1-pp4 uniform 4/4, third A/B pair-identical, third==gate verdict, legal cross-checked vs legal-<kid>.txt")
    checks.append("  23763 closure rows independently xchecked 9/9 against the published raws this session (gate 4/4 uniform node-exact, third A/B pair-identical)")
    checks.append("  855096 (28750) is a node-exact re-measurement of the 28003-battery published row (gate 2526106 / third 2881227, two independent implementations)")
    checks.append("  716705/739699 (23763) are the pre-measured dual-service keys, consistent with the 22150/22886 kit published rows (1750z closure audit + 1720z stake xcheck 6fc40edb29)")
    checks.append("  840450/858742 (29004) are pre-measured dual-service keys (1750z-b ck1 99e9ee7e26)")
    checks.append("new WIN rows: 3 (873751, 873840 - 28750 closure; 753380 - 23763 closure; all verdict-CSV-backed; adoption-pending scratch, verdicts NOT consumed)")
    checks.append("post-state: 2082 pair-unique rows / 2032 unique kids / 97 WIN rows (all adoption-pending, verdicts NOT consumed) / 103 distinct kit names of which 101 with a published verdict CSV (16831 and 29004 raws-derived only)")
    checks.append("new kids: 13 (395857, 549345, 561715, 562437, 684015, 753380, 760060, 760112, 760113, 760114, 870734, 873751, 873840)")
    checks.extend(stage2_lines)
    checks.append("in-flight sweep (re-verified 18:30-18:41Z): 14 legacy kits done counts unchanged vs the addendum-4 sweep, 0 stop-first-win markers; 16831 (4 done, incorporated in addendum-3/4); 17180 (0 done); 29004 (4 done, incorporated here); 23763 closed 9 done + stop-first-win (closure published 93592a6815/126362aeef); 28750 closed 5 done + stop-first-win (closure published b39b0b5171/71d8257646); 29828 staked 18:35:29Z by the 1830z session (not yet in raws-derived accounting)")
    with open(os.path.join(OUTPUT, "checks.txt"), "wb") as f:
        f.write(("\n".join(checks) + "\n").encode("utf-8"))

    print("BUILD-ADDENDUM5: PASS")
    print("delta 18 rows; post-state 2082 pairs / 2032 kids / 97 WIN / 103 kits / 101 CSV kits")
    print("stage2:", "PASS" if stage2 else "SKIPPED (sibling baseline absent)")


if __name__ == "__main__":
    sys.exit(main())
