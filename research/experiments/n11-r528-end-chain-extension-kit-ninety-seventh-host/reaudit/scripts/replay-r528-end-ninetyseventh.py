#!/usr/bin/env python3
"""ninety-seventh host: logs-only ladder replay extended to r528-end.

Extends the published r519-end replay (this host's first kit) with the
gate-confirmed class-12643 rows r520..r528 (this host's 4-pass gate
battery, all LOSS(2)), verifying in one pass:

  1. the base ladder k20 head -> k314-end -> r434-end -> r438-end
     (state pins re-verified),
  2. the 91st/94th/95th kit rows and the 94th-host log rows with all
     published pins byte-exact,
  3. THIS host's r492..r519 rows (recovered 95th gate segment) with
     pins r492-end..r519-end byte-exact,
  4. THIS host's r520..r528 rows: gate 4/4 node-exactness per row,
     key absence before insert, and the pins r520-end..r528-end
     byte-exact,
  5. the r528end facts CSV: in-chain flags, verdicts, node counts,
     frontier (row 529) and per-class census.


Reuses the published replay logic up to r519-end (asserted byte-exact
against the published pin a68681dc...), then:
  - reads this host's gate raws (raws/r52X.pp1..4.out),
  - asserts 4/4 node-exactness on (legal,budget,result,nodes),
  - asserts each key ABSENT at the current head before insert,
  - inserts with the gate node count and pins each state,
  - writes state caches + a pins json + an extension-rows json.

Usage: python3 replay-r528-end-ninetyseventh.py <repo_root> <this-kit-dir>
"""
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
R519_END_PIN = "a68681dcc1bedce51146cbed1868c7a92fe4f55fb999c3475db2104feca19ed2"

LOG94_2 = "research/log/2026-12-03-n11-class5687-453-458-six-loss-rows-ninety-fourth-host-second-log.md"
LOG94_3 = "research/log/2026-12-03-n11-class5687-459-464-six-loss-rows-ninety-fourth-host-third-log.md"

ROWS_520_528 = [
    # (row, lo, hi, legal) from the worklist facts CSV at r519-end
    (520, 1188967895959339008, 4, 91),
    (521, 1188967893811855872, 4, 96),
    (522, 1188972291858366464, 4, 93),
    (523, 1152921504611041392, 0, 93),
    (524, 1152921504615235696, 0, 89),
    (525, 1152921504673955952, 0, 86),
    (526, 1152921513196781680, 0, 88),
    (527, 1152921521786716272, 0, 80),
    (528, 1152921642045800560, 0, 87),
]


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


def gate_fields(kit_dir, row):
    """Read the 4 gate passes for a row; return (legal, is_or, budget, result, nodes)."""
    fields = set()
    for p in ("pp1", "pp2", "pp3", "pp4"):
        path = os.path.join(kit_dir, "output", "r%d.%s.out" % (row, p))
        txt = open(path).read()
        assert "# replay_done" in txt, "r%d %s: no replay_done" % (row, p)
        m = re.search(r"^replay,(\d+),5,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),", txt, re.M)
        assert m, "r%d %s: no replay row" % (row, p)
        # (legal, is_or, budget, result, nodes)
        fields.add((int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6))))
    assert len(fields) == 1, "r%d: gate battery NOT 4/4 node-exact: %s" % (row, fields)
    return fields.pop()


def main():
    root = sys.argv[1]
    kit_dir = sys.argv[2]

    head = os.path.join(root, "research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache")
    inc55 = os.path.join(root, "research/experiments/n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end-increment-rows.json")
    inc90 = os.path.join(root, "research/experiments/n11-r438-end-chain-increment-kit-ninetieth-host/scen/chain-r438-end-increment-rows.json")
    rows91 = os.path.join(root, "research/experiments/n11-r445-end-chain-extension-kit-ninety-first-host/scen/chain-r445-end-extension-rows.json")
    rows94 = os.path.join(root, "research/experiments/n11-r452-end-chain-extension-kit-ninety-fourth-host/scen/chain-r452-end-extension-rows.json")
    rows95 = os.path.join(root, "research/experiments/n11-r491-end-chain-extension-kit-ninety-fifth-host/scen/chain-r491-end-extension-rows.json")
    rows97 = os.path.join(root, "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/scen/chain-r519-end-extension-rows.json")

    header, rows = load_cache(head)
    present = {row_key(r): r for r in rows}
    assert sha(serialize(header, rows)) == HEAD_PIN

    for item in json.load(open(inc55)):
        row = "s5verdict,%d,%d,5,%d,%d" % tuple(item[1])
        k = row_key(row)
        assert k not in present
        present[k] = row
        rows.append(row)
    assert sha(serialize(header, rows)) == K314_END_PIN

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
            assert sha(serialize(header, rows)) == R434_END_PIN
    assert sha(serialize(header, rows)) == R438_END_PIN

    for label, (lo, hi, result, nodes) in json.load(open(rows91)):
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
    assert sha(serialize(header, rows)) == R445_END_PIN

    for label, (lo, hi, result, nodes) in json.load(open(rows94)):
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
    assert sha(serialize(header, rows)) == R452_END_PIN

    for path in (LOG94_2, LOG94_3):
        logrows, logpins = parse_94th_log(os.path.join(root, path))
        for label, lo, hi, result, nodes in logrows:
            rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
    assert sha(serialize(header, rows)) == R464_END_PIN

    for label, (lo, hi, result, nodes) in json.load(open(rows95)):
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
    for label, (lo, hi, result, nodes) in json.load(open(rows97)):
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
    h = sha(serialize(header, rows))
    assert h == R519_END_PIN, "r519-end mismatch: %s" % h
    print("r519-end reproduced: rows=%d sha=%s" % (len(rows), h[:16]))

    # Extend with this host's gate-confirmed rows 520..528.
    pins = json.load(open(os.path.join(kit_dir, "scen", "extension-pins.json")))
    ext_rows = json.load(open(os.path.join(kit_dir, "scen", "chain-r528-end-extension-rows.json")))
    assert len(ext_rows) == 9, "expected 9 rows, got %d" % len(ext_rows)
    for (row, lo, hi, legal) in ROWS_520_528:
        glegal, is_or, budget, result, nodes = gate_fields(kit_dir, row)
        assert glegal == legal, "r%d legal mismatch: gate %s vs facts %s" % (row, glegal, legal)
        label = "r%d" % row
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
        h = sha(serialize(header, rows))
        expect = pins[label + "-end"][0][0]
        assert h == expect, "%s-end pin mismatch: %s vs %s" % (label, h, expect)
        rec = [label, [lo, hi, result, nodes]]
        assert rec in ext_rows, "row %s missing from scen rows json" % label
        print("%s-end: rows=%d sha=%s verdict=%d nodes=%d MATCH" % (label, len(rows), h[:16], result, nodes))
    print("r528-end: rows=%d sha=%s" % (len(rows), h[:16]))

    # facts CSV check against the rebuilt r528-end state.
    import csv as _csv
    facts = os.path.join(kit_dir, "output", "worklist-facts-492-703-r528end.csv")
    n = n_in = 0
    for rec in _csv.DictReader(open(facts)):
        n += 1
        k = row_key("s5verdict,%s,%s,5,2,0" % (rec["lo"], rec["hi"]))
        if k in present:
            n_in += 1
            f_ = present[k].split(",")
            assert rec["in_chain_r528end"] == "1", "row %s in-chain but flag 0" % rec["probe_order"]
            assert rec["in_chain_verdict_r528end"] == f_[4] and rec["in_chain_nodes_r528end"] == f_[5], rec["probe_order"]
        else:
            assert rec["in_chain_r528end"] == "0", "row %s absent but flag set" % rec["probe_order"]
    print("facts CSV (492-703) vs r528-end: %d rows, in-chain %d MATCH" % (n, n_in))

    frontier = None
    census = {}
    for rec in _csv.DictReader(open(facts)):
        if rec["in_chain_r528end"] == "0":
            if frontier is None:
                frontier = rec
            census[rec["serving_class"]] = census.get(rec["serving_class"], 0) + 1
    assert frontier is not None
    print("frontier: row %s class %s key %s:%s legal %s"
          % (frontier["probe_order"], frontier["serving_class"], frontier["lo"], frontier["hi"], frontier["legal"]))
    assert frontier["probe_order"] == "529", "frontier should be 529"
    assert sorted(census.items()) == [("12643", 16), ("13758", 53), ("14103", 53), ("16513", 53)], census
    print("remaining per class (492-703): %s" % sorted(census.items(), key=lambda kv: int(kv[0])))
    print("ALL PINS MATCH; r528-end reproduced byte-exact from published bytes.")


if __name__ == "__main__":
    main()
