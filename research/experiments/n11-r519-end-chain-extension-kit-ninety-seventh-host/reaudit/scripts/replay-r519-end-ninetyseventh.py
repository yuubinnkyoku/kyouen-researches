#!/usr/bin/env python3
"""ninety-seventh host: logs-only ladder replay extended to r519-end.

Extends the ninety-fifth-host replay (r491-end) with the recovered
95th-host gate segment rows r492..r519 (class 12643, 28 rows) and
verifies in one pass:

  1. the base ladder of the ninetieth-host kit: k20 head ->
     k314-end -> r434-end -> r438-end (state pins re-verified),
  2. the 89th-host facts CSV (worklist rows 441-703) against the
     rebuilt r434-end state,
  3. the 91st-kit rows r441..r445 with pins r441-end..r445-end,
  4. the 94th-kit rows r446..r450, r452 with pins r446-end..r452-end,
  5. the 94th-host second and third log files (rows r453..r464),
  6. the ninety-fifth-host rows r465..r488, r490, r491 with pins
     r465-end..r491-end (95th kit),
  7. THIS kit's rows r492..r519 (recovered 95th-host gate segment,
     class 12643): key absence before insert, insert neighbours,
     and the pins r492-end..r519-end byte-exact. The five rows whose
     third pass hit the 15M cap (r504, r508, r509, r517, r518) are
     inserted at their ladder positions after their 30M third
     re-runs (this kit, pair node-identical, verdicts matching the
     gate) closed the two-implementation agreement,
  8. this kit's facts CSV (worklist facts 492-703 at r519-end):
     every in_chain_r519end flag, verdict and node count, plus the
     frontier (row 520, class 12643) and per-class census.

Serialization rule (published, 55th kit): file = header line + rows
sorted by (len(lo), lo, len(hi), hi), '\n'-joined, trailing newline;
row `s5verdict,{lo},{hi},5,{result},{nodes}`; chain key (lo, hi).

Usage: python3 <this script> [repo_root]
"""
import csv
import hashlib
import json
import os
import re
import sys

HEAD_PIN = "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5"
K314_END_PIN = "81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26"
R434_END_PIN = "1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876"
R438_END_PIN = "ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4"
R445_END_PIN = "ae5ad88e580f0dc554db8bcc3fbce01262b4d8b6bbe0c3fafd5e851a70f6f803"
R452_END_PIN = "fb84de4dbd9f441b84e477e0a35d4c8d3dcbfe3316e24d75f87134d6679b3a96"
R464_END_PIN = "62788b9700985fd7b835e2014d12806f90fc9b149d1ca7702ddc66404118de8d"

LOG94_2 = "research/log/2026-12-03-n11-class5687-453-458-six-loss-rows-ninety-fourth-host-second-log.md"
LOG94_3 = "research/log/2026-12-03-n11-class5687-459-464-six-loss-rows-ninety-fourth-host-third-log.md"

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(os.path.dirname(HERE))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_cache(path):
    lines = open(path, "rb").read().decode().split("\n")
    assert lines[-1] == ""
    return lines[0], lines[:-1][1:]


def row_key(row):
    p = row.split(",")
    return (len(p[1]), p[1], len(p[2]), p[2])


def serialize(header, rows):
    return ("\n".join([header] + sorted(rows, key=row_key)) + "\n").encode()


def insert_and_pin(label, lo, hi, result, nodes, rows, present):
    row = "s5verdict,%d,%d,5,%d,%d" % (lo, hi, result, nodes)
    k = row_key(row)
    assert k not in present, "%s key should be ABSENT before insert" % label
    rows = sorted(rows + [row], key=row_key)
    present[k] = row
    return rows


def parse_94th_log(path):
    rows, pins = [], {}
    txt = open(path).read()
    for m in re.finditer(r"- (\d{3}) = s5 .*?chain row `s5verdict,(\d+),(\d+),5,(\d),(\d+)`", txt, re.S):
        rows.append((m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))))
    for m in re.finditer(r"- (r\d{3}-end) `([0-9a-f]{64})`", txt):
        pins[m.group(1)] = m.group(2)
    return rows, pins


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    head = os.path.join(root, "research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache")
    inc55 = os.path.join(root, "research/experiments/n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end-increment-rows.json")
    inc90 = os.path.join(root, "research/experiments/n11-r438-end-chain-increment-kit-ninetieth-host/scen/chain-r438-end-increment-rows.json")
    facts89 = os.path.join(root, "research/experiments/n11-k314-worklist-firstprinciples-20261203/output/worklist-facts-441-703.csv")
    rows91 = os.path.join(root, "research/experiments/n11-r445-end-chain-extension-kit-ninety-first-host/scen/chain-r445-end-extension-rows.json")
    rows94 = os.path.join(root, "research/experiments/n11-r452-end-chain-extension-kit-ninety-fourth-host/scen/chain-r452-end-extension-rows.json")
    rows95 = os.path.join(root, "research/experiments/n11-r491-end-chain-extension-kit-ninety-fifth-host/scen/chain-r491-end-extension-rows.json")
    pins95 = os.path.join(root, "research/experiments/n11-r491-end-chain-extension-kit-ninety-fifth-host/scen/extension-pins.json")
    facts95 = os.path.join(root, "research/experiments/n11-r491-end-chain-extension-kit-ninety-fifth-host/output/worklist-facts-492-703-r491end.csv")
    rows97 = os.path.join(KIT, "scen/chain-r519-end-extension-rows.json")
    pins97 = os.path.join(KIT, "scen/extension-pins.json")
    facts97 = os.path.join(KIT, "output/worklist-facts-492-703-r519end.csv")

    header, rows = load_cache(head)
    h = sha(serialize(header, rows))
    assert h == HEAD_PIN, "head pin mismatch: %s" % h
    print("k20 head: rows=%d sha=%s" % (len(rows), h[:16]))

    present = {row_key(r): r for r in rows}
    for item in json.load(open(inc55)):
        row = "s5verdict,%d,%d,5,%d,%d" % tuple(item[1])
        k = row_key(row)
        assert k not in present
        present[k] = row
        rows.append(row)
    h = sha(serialize(header, rows))
    assert h == K314_END_PIN, "k314-end pin mismatch: %s" % h
    print("k314-end: rows=%d sha=%s" % (len(rows), h[:16]))

    for item in json.load(open(inc90)):
        label, (lo, hi, result, nodes) = item[0], item[1]
        row = "s5verdict,%d,%d,5,%d,%d" % (lo, hi, result, nodes)
        k = row_key(row)
        if k in present:
            assert present[k] == row, "CONFLICT at %s" % label
            continue
        present[k] = row
        rows.append(row)
        if label == "r434":
            h = sha(serialize(header, rows))
            assert h == R434_END_PIN, "r434-end pin mismatch: %s" % h
            print("r434-end: rows=%d sha=%s MATCH" % (len(rows), h[:16]))
    h = sha(serialize(header, rows))
    assert h == R438_END_PIN, "r438-end pin mismatch: %s" % h
    print("r438-end: rows=%d sha=%s MATCH (90th-kit ladder)" % (len(rows), h[:16]))

    idx = {k: v for k, v in present.items()}
    n = n_in = 0
    for rec in csv.DictReader(open(facts89)):
        n += 1
        k = row_key("s5verdict,%s,%s,5,2,0" % (rec["lo"], rec["hi"]))
        if k in idx:
            n_in += 1
            f = idx[k].split(",")
            assert rec["in_chain_r434end"] == "1"
            assert rec["in_chain_verdict"] == f[4] and rec["in_chain_nodes"] == f[5]
        else:
            assert rec["in_chain_r434end"] == "0"
    print("89th facts CSV (441-703) vs r434-end: %d rows, in-chain %d MATCH" % (n, n_in))

    for label, (lo, hi, result, nodes) in json.load(open(rows91)):
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
    h = sha(serialize(header, rows))
    assert h == R445_END_PIN, "r445-end pin mismatch: %s" % h
    print("r445-end: rows=%d sha=%s" % (len(rows), h[:16]))

    for label, (lo, hi, result, nodes) in json.load(open(rows94)):
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
    h = sha(serialize(header, rows))
    assert h == R452_END_PIN, "r452-end pin mismatch: %s" % h
    print("r452-end: rows=%d sha=%s (94th kit)" % (len(rows), h[:16]))

    logrows, logpins = [], {}
    for path in (LOG94_2, LOG94_3):
        r, p = parse_94th_log(os.path.join(root, path))
        logrows += r
        logpins.update(p)
    assert len(logrows) == 12, "expected 12 chain rows in the 94th logs, got %d" % len(logrows)
    assert len(logpins) == 12, "expected 12 pins in the 94th logs, got %d" % len(logpins)
    for label, lo, hi, result, nodes in logrows:
        rows = insert_and_pin("r" + label, lo, hi, result, nodes, rows, present)
        h = sha(serialize(header, rows))
        expect = logpins["r%s-end" % label]
        assert h == expect, "r%s-end pin mismatch: %s vs %s" % (label, h, expect)
    h = sha(serialize(header, rows))
    assert h == R464_END_PIN, "r464-end pin mismatch: %s" % h
    print("r453..r464 (94th logs): 12 inserts, 12 pins MATCH; r464-end rows=%d sha=%s" % (len(rows), h[:16]))

    pins = json.load(open(pins95))
    kitrows = json.load(open(rows95))
    for label, (lo, hi, result, nodes) in kitrows:
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
        h = sha(serialize(header, rows))
        expect = pins[label + "-end"][0][0]
        assert h == expect, "%s-end pin mismatch: %s vs %s" % (label, h, expect)
    h = sha(serialize(header, rows))
    expect = pins["r491-end"][0][0]
    assert h == expect, "r491-end pin mismatch: %s vs %s" % (h, expect)
    print("r465..r491 (95th kit): %d inserts, pins MATCH; r491-end rows=%d sha=%s" % (len(kitrows), len(rows), h))

    n = n_in = 0
    for rec in csv.DictReader(open(facts95)):
        n += 1
        k = row_key("s5verdict,%s,%s,5,2,0" % (rec["lo"], rec["hi"]))
        if k in present:
            n_in += 1
            f = present[k].split(",")
            assert rec["in_chain_r491end"] == "1", "row %s in-chain but flag 0" % rec["probe_order"]
            assert rec["in_chain_verdict_r491end"] == f[4] and rec["in_chain_nodes_r491end"] == f[5]
        else:
            assert rec["in_chain_r491end"] == "0", "row %s absent but flag set" % rec["probe_order"]
    print("95th facts CSV (492-703) vs r491-end: %d rows, in-chain %d MATCH" % (n, n_in))

    # THIS kit: rows r492..r519 (recovered 95th-host gate segment) + pins.
    pins97d = json.load(open(pins97))
    kitrows97 = json.load(open(rows97))
    assert len(kitrows97) == 28, "expected 28 rows, got %d" % len(kitrows97)
    for label, (lo, hi, result, nodes) in kitrows97:
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
        h = sha(serialize(header, rows))
        expect = pins97d[label + "-end"][0][0]
        assert h == expect, "%s-end pin mismatch: %s vs %s" % (label, h, expect)
    print("r492..r519 (97th kit, recovered 95th gate segment): 28 inserts, 28 pins MATCH; r519-end rows=%d sha=%s" % (len(rows), h))

    # THIS kit's facts CSV vs the rebuilt r519-end state.
    n = n_in = 0
    for rec in csv.DictReader(open(facts97)):
        n += 1
        k = row_key("s5verdict,%s,%s,5,2,0" % (rec["lo"], rec["hi"]))
        if k in present:
            n_in += 1
            f = present[k].split(",")
            assert rec["in_chain_r519end"] == "1", "row %s in-chain but flag 0" % rec["probe_order"]
            assert rec["in_chain_verdict_r519end"] == f[4] and rec["in_chain_nodes_r519end"] == f[5]
        else:
            assert rec["in_chain_r519end"] == "0", "row %s absent but flag set" % rec["probe_order"]
    print("kit facts CSV (492-703) vs r519-end: %d rows, in-chain %d MATCH" % (n, n_in))

    frontier = None
    census = {}
    for rec in csv.DictReader(open(facts97)):
        if rec["in_chain_r519end"] == "0":
            if frontier is None:
                frontier = rec
            census[rec["serving_class"]] = census.get(rec["serving_class"], 0) + 1
    assert frontier is not None
    print("frontier: row %s class %s key %s:%s legal %s"
          % (frontier["probe_order"], frontier["serving_class"], frontier["lo"], frontier["hi"], frontier["legal"]))
    assert frontier["probe_order"] == "520", "frontier should be 520"
    assert sorted(census.items()) == [("12643", 25), ("13758", 53), ("14103", 53), ("16513", 53)], census
    print("remaining per class (492-703): %s" % sorted(census.items(), key=lambda kv: int(kv[0])))
    print("ALL PINS MATCH; r519-end reproduced byte-exact from published bytes.")


if __name__ == "__main__":
    main()
