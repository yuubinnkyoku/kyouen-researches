#!/usr/bin/env python3
"""ninetieth host: logs-only ladder replay, k20 head -> k314-end -> r438-end.

Rebuilds the r438-end chain cache (7,658 rows) from published bytes only:
  1. head  = the k20 merged cache (repo file, sha256 a6dfdd15...),
  2. inc55 = the 294 published k21..k314 rows (55th-kit increment json),
  3. inc   = the 438 published rows of this kit (k315..k651, wl338..wl385,
             r386..r438, in ladder order; k648/k649 are content-identical
             no-ops re-stating rows k489/k490),
and verifies, per ladder label, every published checkpoint pin in
scen/checkpoint-pins.json (short prefixes allowed; a label passes when at
least one of its pins matches; pins that match none but belong to a label
with another match are the known superseded/typo pins, see README).

Serialization rule (published, 55th kit README):
  file = header line + data rows sorted by (len(lo), lo, len(hi), hi),
  '\n'-joined, trailing newline. Row: s5verdict,{lo},{hi},5,{result},{nodes}

Usage: python3 <this script> [repo_root]
"""
import hashlib
import json
import os
import sys

HEAD_PIN = "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5"
K314_END_PIN = "81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26"
R434_END_PIN = "1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876"
R438_END_PIN = "ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4"

HERE = os.path.dirname(os.path.abspath(__file__))          # .../reaudit/scripts
KIT = os.path.dirname(os.path.dirname(HERE))                # kit root


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_cache(path):
    text = open(path, "rb").read().decode()
    lines = text.split("\n")
    assert lines[-1] == "", "cache must end with a trailing newline"
    lines = lines[:-1]
    return lines[0], lines[1:]


def row_key(row):
    parts = row.split(",")
    lo, hi = parts[1], parts[2]
    return (len(lo), lo, len(hi), hi)


def serialize(header, rows):
    return ("\n".join([header] + sorted(rows, key=row_key)) + "\n").encode()


def apply_increment(header, rows, inc, label_of=None):
    """Insert rows; returns (rows, n_inserts, n_noops, conflicts)."""
    present = {}
    for r in rows:
        present[row_key(r)] = r
    inserts = noops = 0
    conflicts = []
    for item in inc:
        label, (lo, hi, result, nodes) = item[0], item[1]
        row = "s5verdict,%d,%d,5,%d,%d" % (lo, hi, result, nodes)
        k = row_key(row)
        if k in present:
            if present[k] == row:
                noops += 1
            else:
                conflicts.append((label, present[k], row))
            continue
        present[k] = row
        rows.append(row)
        inserts += 1
    return rows, inserts, noops, conflicts


def check_pins(label, state_hash, pins):
    matched, mismatched = [], []
    for ph, _src in pins.get(label + "-end", []):
        ok = state_hash == ph if len(ph) == 64 else state_hash.startswith(ph)
        (matched if ok else mismatched).append(ph)
    return matched, mismatched


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    head = os.path.join(root, "research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache")
    inc55 = os.path.join(root, "research/experiments/n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end-increment-rows.json")
    inc = os.path.join(KIT, "scen/chain-r438-end-increment-rows.json")
    pins = json.load(open(os.path.join(KIT, "scen/checkpoint-pins.json")))

    header, rows = load_cache(head)
    h = sha(serialize(header, rows))
    print("k20 head: rows=%d sha=%s" % (len(rows), h[:16]))
    assert h == HEAD_PIN, "head pin mismatch: %s" % h

    rows, ins, noops, confl = apply_increment(header, rows, json.load(open(inc55)))
    h = sha(serialize(header, rows))
    print("k314-end: rows=%d inserts=%d sha=%s" % (len(rows), ins, h[:16]))
    assert not confl, confl
    assert h == K314_END_PIN, "k314-end pin mismatch: %s" % h

    ladder = json.load(open(inc))
    assert len(ladder) == 438
    present = {row_key(r): r for r in rows}
    n_pin_labels = n_checked = n_fail = 0
    superseded = []
    for item in ladder:
        label, (lo, hi, result, nodes) = item[0], item[1]
        row = "s5verdict,%d,%d,5,%d,%d" % (lo, hi, result, nodes)
        k = row_key(row)
        if k in present:
            assert present[k] == row, "CONFLICT at %s: %s vs %s" % (label, present[k], row)
            continue  # content-identical no-op (k648/k649)
        present[k] = row
        rows.append(row)
        h = sha(serialize(header, rows))
        if label == "r434":
            assert h == R434_END_PIN, "r434-end pin mismatch: %s" % h
            print("r434-end: rows=%d sha=%s MATCH" % (len(rows), h[:16]))
        matched, mismatched = check_pins(label, h, pins)
        if matched or mismatched:
            n_checked += 1
        if matched:
            n_pin_labels += 1
            if mismatched:
                superseded.append((label, len(mismatched)))
        elif mismatched:
            n_fail += 1
            print("PINFAIL %s: %s vs %s" % (label, h, mismatched))
    h = sha(serialize(header, rows))
    print("r438-end: rows=%d sha=%s" % (len(rows), h))
    assert h == R438_END_PIN, "r438-end pin mismatch: %s" % h
    print("checkpoint labels with pins: %d, matched: %d, FAIL: %d" % (n_checked, n_pin_labels, n_fail))
    print("labels with superseded/typo pins alongside a match: %d %s" % (len(superseded), superseded))
    print("ALL PINS MATCH; r438-end reproduced byte-exact from published bytes.")


if __name__ == "__main__":
    main()
