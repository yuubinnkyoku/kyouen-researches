#!/usr/bin/env python3
"""ninety-fourth host: logs-only ladder replay extended to r452-end.

Rebuilds the r452-end chain cache (7,669 rows) from published bytes
only, and verifies in one pass:

  1. the base ladder of the ninetieth-host kit: k20 head ->
     k314-end -> r434-end -> r438-end (per-label checkpoint pins
     verified by that kit's own replay script; this script
     re-verifies the three state pins),
  2. the 89th-host facts CSV (worklist rows 441-703): every
     in_chain_r434end flag, verdict and node count against the
     rebuilt r434-end state,
  3. the five class-5687 rows r441..r445 (91st-kit scen bytes):
     key absence before insert, insert neighbours, and the pins
     r441-end..r445-end byte-exact,
  4. the ninety-fourth-host rows r446..r450 and r452 (this kit):
     key absence before insert, insert neighbours, and the pins
     r446-end..r452-end byte-exact,
  5. the 88th/94th-host skip/absent claims (439/440 in-chain LOSS at
     r438-end; 451 in-chain WIN at r445-end; 446/447/448/449/450/452
     absent at r445-end),
  6. this kit's own output CSV (worklist facts 453-703 at
     r452-end): every in_chain_r452end flag, verdict and node count.

Serialization rule (published, 55th kit): file = header line + rows
sorted by (len(lo), lo, len(hi), hi), '\\n'-joined, trailing newline;
row `s5verdict,{lo},{hi},5,{result},{nodes}`; chain key (lo, hi).

Usage: python3 <this script> [repo_root]
"""
import csv
import hashlib
import json
import os
import sys

HEAD_PIN = "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5"
K314_END_PIN = "81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26"
R434_END_PIN = "1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876"
R438_END_PIN = "ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4"
R445_END_PIN = "ae5ad88e580f0dc554db8bcc3fbce01262b4d8b6bbe0c3fafd5e851a70f6f803"
R452_END_PIN = "fb84de4dbd9f441b84e477e0a35d4c8d3dcbfe3316e24d75f87134d6679b3a96"

# Insert neighbours published in the 88th-host second log, section 2
# (rows r441..r445).
NEIGHBOURS_91 = {
    "r441": ("3747557839925673984,128", "4035225266258182144,4"),
    "r442": ("1189231776736739360,0", "1189513251580280832,536870912"),
    "r443": ("4035225266123964449,0", "4035225266258182144,4"),
    "r444": ("1189231776736739360,0", "1189513251579233280,128"),
    "r445": ("4035225266123966496,0", "4035225266258182144,4"),
}
# Insert neighbours published in the ninety-fourth-host log, section 2
# (rows r446..r450, r452).
NEIGHBOURS_93 = {
    "r446": ("1189231776736739360,0", "1189513251579232768,128"),
    "r447": ("4035225266291736576,0", "4035225274848116736,0"),
    "r448": ("1189231776736739360,0", "1189513251579232512,128"),
    "r449": ("4035225541136089088,0", "4035242858444226560,0"),
    "r450": ("3747557839925673984,128", "4035225266123964449,0"),
    "r452": ("4035225266123964449,0", "4035225266123966496,0"),
}
# Skip/absent claims.
CLAIM_IN_438 = {
    (4035225266258182176, 0): ("s5verdict,4035225266258182176,0,5,2,1633710", "439"),
    (10412885288434008064, 128): ("s5verdict,10412885288434008064,128,5,2,4387291", "440"),
}
CLAIM_IN_445 = {(4035788216077385760, 0): ("s5verdict,4035788216077385760,0,5,1,6047572", "451")}
CLAIM_ABSENT_445 = ["1189513251579232512:128", "4035225274713899040:0",
                    "1189513251579232384:128", "4035242858310008864:0",
                    "4035225266123964448:4", "4035225266123964450:0"]
# Legal values published in the ninety-fourth-host log, section 1
# (gate-derived, cross-checked against the 89th-host facts CSV).
LEGAL_93 = {"446": "94", "447": "94", "448": "96", "449": "95",
            "450": "96", "452": "87"}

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


def facts_check(reader, idx, flag_col, verdict_col, nodes_col, state_name):
    n = n_in = 0
    for rec in reader:
        n += 1
        k = row_key("s5verdict,%s,%s,5,2,0" % (rec["lo"], rec["hi"]))
        if k in idx:
            n_in += 1
            f = idx[k].split(",")
            assert rec[flag_col] == "1", "%s: row %s in-chain but flag %s" % (state_name, rec["probe_order"], rec[flag_col])
            assert rec[verdict_col] == f[4] and rec[nodes_col] == f[5], \
                "%s: row %s verdict/nodes %s/%s vs chain %s/%s" % (state_name, rec["probe_order"], rec[verdict_col], rec[nodes_col], f[4], f[5])
        else:
            assert rec[flag_col] == "0", "%s: row %s absent but flag set" % (state_name, rec["probe_order"])
            assert rec[verdict_col] == "" and rec[nodes_col] == "", \
                "%s: row %s absent but verdict populated" % (state_name, rec["probe_order"])
    return n, n_in


def insert_and_pin(label, lo, hi, result, nodes, rows, present, pins, neighbours):
    row = "s5verdict,%d,%d,5,%d,%d" % (lo, hi, result, nodes)
    k = row_key(row)
    assert k not in present, "%s key should be ABSENT before insert" % label
    srt = sorted(rows + [row], key=row_key)
    pos = srt.index(row)
    pv, nx = srt[pos - 1], srt[pos + 1]
    prev = pv.split(",")[1] + "," + pv.split(",")[2]
    nxt = nx.split(",")[1] + "," + nx.split(",")[2]
    assert (prev, nxt) == neighbours[label], \
        "%s neighbours (%s, %s) != published (%s, %s)" % (label, prev, nxt, neighbours[label][0], neighbours[label][1])
    rows = srt
    present[k] = row
    return rows, label


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    head = os.path.join(root, "research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache")
    inc55 = os.path.join(root, "research/experiments/n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end-increment-rows.json")
    inc90 = os.path.join(root, "research/experiments/n11-r438-end-chain-increment-kit-ninetieth-host/scen/chain-r438-end-increment-rows.json")
    facts89 = os.path.join(root, "research/experiments/n11-k314-worklist-firstprinciples-20261203/output/worklist-facts-441-703.csv")
    rows91 = os.path.join(root, "research/experiments/n11-r445-end-chain-extension-kit-ninety-first-host/scen/chain-r445-end-extension-rows.json")
    pins91 = os.path.join(root, "research/experiments/n11-r445-end-chain-extension-kit-ninety-first-host/scen/extension-pins.json")
    rows93 = os.path.join(KIT, "scen/chain-r452-end-extension-rows.json")
    pins93 = os.path.join(KIT, "scen/extension-pins.json")
    facts93 = os.path.join(KIT, "output/worklist-facts-453-703-r452end.csv")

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

    r434_idx = None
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
            r434_idx = dict(present)
            print("r434-end: rows=%d sha=%s MATCH" % (len(rows), h[:16]))
    h = sha(serialize(header, rows))
    assert h == R438_END_PIN, "r438-end pin mismatch: %s" % h
    print("r438-end: rows=%d sha=%s MATCH (90th-kit ladder)" % (len(rows), h[:16]))

    # 89th-host facts CSV vs rebuilt r434-end state.
    n, n_in = facts_check(csv.DictReader(open(facts89)), r434_idx,
                          "in_chain_r434end", "in_chain_verdict", "in_chain_nodes", "r434-end")
    print("89th facts CSV (441-703) vs r434-end: %d rows, in-chain %d, all flags/verdicts/nodes MATCH" % (n, n_in))

    # Skip claims 439/440 at r438-end.
    for key, (expect, wl) in CLAIM_IN_438.items():
        k = row_key("s5verdict,%d,%d,5,2,0" % key)
        assert k in present and present[k] == expect, "worklist %s skip claim failed" % wl
    print("skip claims 439/440 in-chain LOSS (1,633,710 / 4,387,291): confirmed")

    # Legal cross-check for the 94th rows vs the 89th facts CSV.
    for rec in csv.DictReader(open(facts89)):
        if rec["probe_order"] in LEGAL_93:
            assert rec["legal"] == LEGAL_93[rec["probe_order"]], \
                "legal mismatch row %s: %s vs %s" % (rec["probe_order"], rec["legal"], LEGAL_93[rec["probe_order"]])
    print("legal values 446..452 (94th log) vs 89th facts CSV: all match")

    # Extension r441..r445 (91st-kit bytes).
    pins = json.load(open(pins91))
    for label, (lo, hi, result, nodes) in json.load(open(rows91)):
        rows, label = insert_and_pin(label, lo, hi, result, nodes, rows, present, pins, NEIGHBOURS_91)
        h = sha(serialize(header, rows))
        expect = pins[label + "-end"][0][0]
        assert h == expect, "%s-end pin mismatch: %s vs %s" % (label, h, expect)
        print("%s-end: rows=%d sha=%s... MATCH" % (label, len(rows), h[:16]))
    h = sha(serialize(header, rows))
    assert h == R445_END_PIN, "r445-end pin mismatch: %s" % h
    print("r445-end: rows=%d sha=%s" % (len(rows), h))

    # Skip/absent claims at r445-end.
    for key, (expect, wl) in CLAIM_IN_445.items():
        k = row_key("s5verdict,%d,%d,5,2,0" % key)
        assert k in present and present[k] == expect, "worklist %s skip claim failed" % wl
    print("skip claim 451 in-chain WIN 6,047,572: confirmed")
    for keystr in CLAIM_ABSENT_445:
        lo, hi = keystr.split(":")
        k = row_key("s5verdict,%s,%s,5,2,0" % (lo, hi))
        assert k not in present, "worklist key %s should be ABSENT at r445-end" % keystr
    print("absent claims 446/447/448/449/450/452 at r445-end: confirmed")

    # Extension r446..r450, r452 (this kit).
    pins = json.load(open(pins93))
    for label, (lo, hi, result, nodes) in json.load(open(rows93)):
        rows, label = insert_and_pin(label, lo, hi, result, nodes, rows, present, pins, NEIGHBOURS_93)
        h = sha(serialize(header, rows))
        expect = pins[label + "-end"][0][0]
        assert h == expect, "%s-end pin mismatch: %s vs %s" % (label, h, expect)
        print("%s-end: rows=%d sha=%s... MATCH" % (label, len(rows), h[:16]))
    h = sha(serialize(header, rows))
    assert h == R452_END_PIN, "r452-end pin mismatch: %s" % h
    print("r452-end: rows=%d sha=%s" % (len(rows), h))

    # This kit's output CSV vs the rebuilt r452-end state.
    n, n_in = facts_check(csv.DictReader(open(facts93)), present,
                          "in_chain_r452end", "in_chain_verdict_r452end", "in_chain_nodes_r452end", "r452-end")
    print("kit facts CSV (453-703) vs r452-end: %d rows, in-chain %d, all flags/verdicts/nodes MATCH" % (n, n_in))

    # Frontier + class census at r452-end.
    frontier = None
    census = {}
    for rec in csv.DictReader(open(facts93)):
        if rec["in_chain_r452end"] == "0":
            if frontier is None:
                frontier = rec
            census[rec["serving_class"]] = census.get(rec["serving_class"], 0) + 1
    assert frontier is not None
    print("frontier: row %s class %s key %s:%s legal %s"
          % (frontier["probe_order"], frontier["serving_class"], frontier["lo"], frontier["hi"], frontier["legal"]))
    assert frontier["probe_order"] == "453", "frontier should be 453"
    print("remaining per class (453-703): %s" % sorted(census.items(), key=lambda kv: int(kv[0])))
    assert census.get("5687") == 38, "class 5687 remaining should be 38"
    print("ALL PINS MATCH; r452-end reproduced byte-exact from published bytes.")


if __name__ == "__main__":
    main()
