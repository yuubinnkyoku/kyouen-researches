#!/usr/bin/env python3
"""build_addendum8.py -- n11 published-winchild registry addendum-8 builder
(1050z session, 2026-12-23).

Stage 1 (self-contained): derive the addendum-8 delta rows from the
byte-exact input copies in ../input and write the two output files.
All assertions are hard gates (any violation aborts with nonzero exit).

Delta source (closure-scoped, disclosed):
  - costchild-verdict-6653.csv : 6653 battery closure (0310z stake,
    0620z r3 + sibling + 1050z r5, CLOSED 62/62 at 11:25:53Z), all 62
    keys LOSS(2), no WIN child -> 62 registry rows. 61 keys resolved
    @15M first cold-start; 230029 is the 30M battery type (verdict
    from the 30M block per the 2200z ck2 precedent, carried in the
    closure CSV with cap=30000000).

NOT in this delta (disclosed non-completeness): in-flight rows of the
other active batteries published after the addendum-7 sweep (4933,
6126, 6536, 6538, 7626, 7118, 7710 and post-addendum-7 progress of
4508/34337/32892/34138) are deferred to addendum-9. The addendum-9
builder reconstructs the union from all published chain files, so no
row can be lost or double-counted.

Baseline: addendum-7 post-state = 2,182 pair-unique rows / 2,132
unique kids / 101 WIN / 110 distinct kit names (chain: 0900z baseline
1,927 + addendum-1450z 66 + addendum2 57 + addendum3-1650z 8 +
addendum3-1720z 2 + addendum4 10 (= the two addendum3 files, 0 new
pairs) + addendum5 18 + addendum6 31 + addendum7 69 + 16246 costchild
4; 10 in-chain dups, 0 conflicts).

Post-state assertions (2,244 pairs / 2,194 kids / 101 WIN / 111 kits)
are stage-2 (in-repo); the in-session verification against the
published files is recorded in checks.txt.

Determinism: two consecutive runs produce byte-identical outputs.
"""
import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
INPUT = os.path.join(KIT, "input")
OUTPUT = os.path.join(KIT, "output")

# git blob sha1 hard gates for the byte-exact input copies
# (lf = stored LF, crlf = stored CRLF; all restored byte-exact).
BLOB_SHA1 = {
    "published-verdict-rows.csv": "cecdbfa35b7e30ea72140b68c42fe7f9896c89f0",
    "new-verdict-rows-addendum.csv": "98041f4370b5838080f6cb0ffe42d81d31f17ef8",
    "new-verdict-rows-addendum2.csv": "a5709f965c4ed95a98bca05952b4689617272689",
    "new-verdict-rows-addendum3-1650z.csv": "04781d96ad3f42ff645820a92b73b65bbc9b16fd",
    "new-verdict-rows-addendum3-1720z.csv": "6f2d3806574821781876f3952ef544d44589cb39",
    "new-verdict-rows-addendum4.csv": "f19112a817408d52de327c9aa1ec2ddef96d82d9",
    "new-verdict-rows-addendum5.csv": "02f8109c5d4be70738e82cc50ea67e6e707b3396",
    "new-verdict-rows-addendum6.csv": "f8b4d9a3b7d0bb112e497e72ebf221e6902dd0dc",
    "new-verdict-rows-addendum7.csv": "c1aa3d31dbe242d4a3911b6d5a2512777e93eaa9",
    "costchild-verdict-16246.csv": "5bf1d179b95f667d4fd814710e63ad462cf16357",
    "costchild-verdict-6653.csv": "c0591dd092418bbc6b31ee5e6b8faab5d7c468b5",
}

CHAIN_REG = [
    "published-verdict-rows.csv",
    "new-verdict-rows-addendum.csv",
    "new-verdict-rows-addendum2.csv",
    "new-verdict-rows-addendum3-1650z.csv",
    "new-verdict-rows-addendum3-1720z.csv",
    "new-verdict-rows-addendum4.csv",
    "new-verdict-rows-addendum5.csv",
    "new-verdict-rows-addendum6.csv",
    "new-verdict-rows-addendum7.csv",
]

KIT_CLASS = "6653"
KIT_NAME = "n11-6653-battery-0310z-20261223"


def sha1_blob(path):
    with open(path, "rb") as f:
        data = f.read()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest(), data


def main():
    lines = []

    def log(s):
        lines.append(s)
        print(s)

    # 1. byte-exact input gates
    for name, expect in sorted(BLOB_SHA1.items()):
        got, _ = sha1_blob(os.path.join(INPUT, name))
        assert got == expect, ("input blob sha1 mismatch", name, got, expect)
    log("INPUT: 11/11 git blob sha1 verified byte-exact")

    # 2. baseline union (addendum-7 post-state)
    union = {}
    kids = set()
    kits = set()
    dups = 0
    conflicts = []
    for f in CHAIN_REG:
        with open(os.path.join(INPUT, f), newline="") as fh:
            for r in csv.DictReader(fh):
                kid, kc, kit, v = r["kid"], r["kit_class"], r["kit"], int(r["verdict"])
                key = (kid, kc)
                if key in union:
                    dups += 1
                    if union[key] != v:
                        conflicts.append((f, key))
                else:
                    union[key] = v
                kids.add(kid)
                kits.add(kit)
    with open(os.path.join(INPUT, "costchild-verdict-16246.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            kid, kc, kit, v = r["row"], "16246", "n11-16246-battery-1550z-20261222", int(r["verdict"])
            key = (kid, kc)
            if key in union:
                dups += 1
                if union[key] != v:
                    conflicts.append(("16246", key))
            else:
                union[key] = v
            kids.add(kid)
            kits.add(kit)
    assert len(union) == 2182, ("baseline pairs", len(union))
    assert len(kids) == 2132, ("baseline kids", len(kids))
    assert sum(1 for v in union.values() if v == 1) == 101, "baseline WIN"
    assert len(kits) == 110, ("baseline kits", len(kits))
    assert dups == 10, ("chain dups", dups)
    assert not conflicts, ("chain conflicts", conflicts)
    log("BASELINE (addendum-7 post-state): 2182 pairs / 2132 kids / 101 WIN / 110 kits (10 dups, 0 conflicts)")

    # 3. delta: 6653 closure CSV
    delta = []
    with open(os.path.join(INPUT, "costchild-verdict-6653.csv"), newline="") as fh:
        reader = csv.reader(fh)
        hdr = next(reader)
        assert hdr == ["row", "key", "legal", "cap", "verdict", "nodes",
                       "third_verdict", "third_nodes", "third_cap", "third_pair"], hdr
        for r in reader:
            assert len(r) == 10, r
            delta.append(r)
    assert len(delta) == 62, ("delta rows", len(delta))
    for r in delta:
        assert r[4] == "2", ("non-LOSS verdict in 6653 closure", r)
        assert r[6] == r[4], ("gate/third verdict mismatch", r)
        assert r[9] == "identical", ("third pair mismatch", r)
    dkids = [r[0] for r in delta]
    assert len(set(dkids)) == 62, "duplicate kids in delta"
    log("DELTA SOURCE: costchild-verdict-6653.csv 62 rows, all verdict=2, third==gate, pairs identical")

    # 4. delta gates vs baseline
    pairs = [(r[0], KIT_CLASS) for r in delta]
    assert len(set(pairs)) == 62, "delta duplicate pairs"
    overlap = [p for p in pairs if p in union]
    assert not overlap, ("delta overlaps baseline union", overlap)
    new_kids = [k for k in dkids if k not in kids]
    assert len(new_kids) == 62, ("new kids", len(new_kids))
    dual = []
    for kid in dkids:
        for (bkid, bkc), bv in union.items():
            if bkid == kid:
                dual.append((kid, bkc, bv))
    assert not dual, ("dual-service kids (expected 0)", dual)
    log("DELTA GATES: 62 rows, 0 dup pairs, 0 baseline overlap, 62 new kids, 0 dual-service conflicts")

    # 5. write output CSV (LF, addendum-6/7 output convention)
    os.makedirs(OUTPUT, exist_ok=True)
    out_path = os.path.join(OUTPUT, "new-verdict-rows-addendum8.csv")
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["kid", "kit_class", "kit", "verdict", "row_raw"])
        for r in delta:
            w.writerow([r[0], KIT_CLASS, KIT_NAME, r[4],
                        ",".join(r)])
    with open(out_path, "rb") as f:
        out_sha256 = hashlib.sha256(f.read()).hexdigest()
    log("OUTPUT: new-verdict-rows-addendum8.csv 62 rows, sha256 " + out_sha256)

    # 6. post-state
    for kid in dkids:
        union[(kid, KIT_CLASS)] = 2
        kids.add(kid)
    kits.add(KIT_NAME)
    assert len(union) == 2244, ("post pairs", len(union))
    assert len(kids) == 2194, ("post kids", len(kids))
    assert sum(1 for v in union.values() if v == 1) == 101, "post WIN"
    assert len(kits) == 111, ("post kits", len(kits))
    log("POST-STATE: 2244 pairs / 2194 kids / 101 WIN / 111 kits")

    with open(os.path.join(OUTPUT, "checks.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("BUILD-ADDENDUM8: PASS")


if __name__ == "__main__":
    sys.exit(main())
