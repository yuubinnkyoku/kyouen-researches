#!/usr/bin/env python3
"""one-hundred-fifteenth host: logs-only ladder replay through r544-end
(recovery + cross-host completion of the 529-544 class-12643 segment).

The 529..544 gate battery (4 passes per row; row 530 escalated to a
decisive 30M battery pp5..pp8) and the third-node pairs were executed by
the dead 113th-host session (97th-host continuation lane). This host
recovered the complete byte set from that session's workspace backup,
completed the missing third B passes for rows 540/542/544 and the r543
30M escalation pair (cross-host node-identical on re-run after a
sandbox reset destroyed the first completions), and re-measured row 529
fresh (gate 4/4 + third pair node-exact against the pre-registered
checkpoint). This script verifies in one pass, from published bytes only:

  1. the base ladder k20 head -> k314-end -> r434-end -> r438-end
     (state pins re-verified),
  2. the 91st/94th/95th kit rows and the 94th-host log rows with all
     published pins byte-exact,
  3. the 97th-host r492..r519 rows with pins r492-end..r519-end byte-exact,
  4. the 97th-host r520..r528 rows (published r528-end kit): gate 4/4
     node-exactness per row from the published kit raws, key absence
     before insert, pins r520-end..r528-end byte-exact,
  5. the recovered r529..r544 rows: gate 4/4 node-exactness per row
     (row 530: pp1..pp4 all INDET 0 @15M, decisive battery pp5..pp8
     4/4 node-exact WIN(1) @30M), key absence before insert, and the
     pins r529-end..r544-end byte-exact,
  6. the third-node pairs: per-row pair node-identical (legal, verdict,
     nodes, ttHits), row 543 15M pair runlimit:cap INDET -> 30M pair
     clean WIN, third verdicts agree with gate verdicts,
  7. the 112th-host pre-registrations re-scored from the raws: per-row
     gate within fit(third) x (1 +/- 0.0191), exchangeability total
     sum fit(third) inside [76.9M, 127.9M], decisive-subset total inside
     +/- 2 x 0.0191 x sum third, cap-count inside [0, 5],
  8. the r544end facts CSV: in-chain flags, verdicts, node counts,
     frontier (row 545, class 13758) and per-class census
     (12643: 0 remaining in the 492-703 worklist).

The 11x11 empty board remains UNKNOWN; no verdict in this segment is
consumed (all rows adoption-pending; WIN-row adjudication belongs to the
chain owner).

Usage: python3 replay-r544-end-onehundredfifteenth.py <repo_root> <this-kit-dir>
"""
import hashlib
import json
import math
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
R528_END_PIN = "cc44c7c6f45e6ee1e0832c291e68d403003211910bc9af3c54c501167327479e"

LOG94_2 = "research/log/2026-12-03-n11-class5687-453-458-six-loss-rows-ninety-fourth-host-second-log.md"
LOG94_3 = "research/log/2026-12-03-n11-class5687-459-464-six-loss-rows-ninety-fourth-host-third-log.md"

R528_KIT = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host"

ROWS_520_528 = [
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

ROWS_529_544 = [
    # (row, lo, hi, legal) from the worklist facts CSV at r528-end
    (529, 1188967893811856384, 4, 88),
    (530, 1197975093066596352, 4, 86),
    (531, 1188967898106822656, 4, 95),
    (532, 1188976689904877568, 4, 95),
    (533, 1206982292321337344, 4, 91),
    (534, 1152939096792891504, 0, 85),
    (535, 1152956688978935920, 0, 80),
    (536, 1152991873351024752, 0, 85),
    (537, 1153062242095202416, 0, 93),
    (538, 1153202979583557744, 0, 86),
    (539, 1152921504606849136, 0, 95),
    (540, 1152921504606863472, 0, 81),
    (541, 1152921504606879856, 0, 87),
    (542, 1152921504606851184, 0, 88),
    (543, 1152921504606855280, 0, 81),
    (544, 1188967893811855360, 6, 88),
]

# 112th-host pre-registration constants (published
# research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/
# output/prereg-12643-completion.txt).
PR_A, PR_B, PR_ENV = 1.1229, -0.01657, 0.0191
PR_R529_THIRD = 10897398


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


def gate_fields(kit_dir, row, passes=("pp1", "pp2", "pp3", "pp4")):
    """Read the gate passes for a row; return (legal, is_or, budget, result, nodes)."""
    fields = set()
    for p in passes:
        path = os.path.join(kit_dir, "output", "r%d.%s.out" % (row, p))
        txt = open(path).read()
        assert "# replay_done" in txt, "r%d %s: no replay_done" % (row, p)
        m = re.search(r"^replay,(\d+),5,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),", txt, re.M)
        assert m, "r%d %s: no replay row" % (row, p)
        # (legal, is_or, budget, result, nodes)
        fields.add((int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6))))
    assert len(fields) == 1, "r%d: gate battery NOT node-exact: %s" % (row, fields)
    return fields.pop()


def third_pairs(kit_dir):
    """Parse third-raws; return {row: [(legal, legal2, result, nodes, ttHits, reason)]}."""
    path = os.path.join(kit_dir, "output", "third-raws-529-544.txt")
    per = {}
    for line in open(path).read().strip().split("\n"):
        f = line.split(",")
        assert f[0] == "third", line
        assert f[12] == "quads=95670" and f[14] == "memoPower=22", line
        row = int(f[1])
        rec = (int(f[3]), int(f[4]), int(f[5]), int(f[6]), int(f[7]), f[11])
        per.setdefault(row, []).append(rec)
    return per


def fit(t):
    return (PR_A + PR_B * math.log(t)) * t


def main():
    root = sys.argv[1]
    kit_dir = sys.argv[2]
    r528 = os.path.join(root, R528_KIT)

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

    # Rows 520..528 from the published r528-end kit.
    pins528 = json.load(open(os.path.join(r528, "scen", "extension-pins.json")))
    ext528 = json.load(open(os.path.join(r528, "scen", "chain-r528-end-extension-rows.json")))
    assert len(ext528) == 9, "expected 9 rows, got %d" % len(ext528)
    for (row, lo, hi, legal) in ROWS_520_528:
        glegal, is_or, budget, result, nodes = gate_fields(r528, row)
        assert glegal == legal, "r%d legal mismatch: gate %s vs facts %s" % (row, glegal, legal)
        label = "r%d" % row
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
        h = sha(serialize(header, rows))
        expect = pins528[label + "-end"][0][0]
        assert h == expect, "%s-end pin mismatch: %s vs %s" % (label, h, expect)
        rec = [label, [lo, hi, result, nodes]]
        assert rec in ext528, "row %s missing from r528 kit rows json" % label
    h = sha(serialize(header, rows))
    assert h == R528_END_PIN, "r528-end mismatch: %s" % h
    print("r528-end reproduced: rows=%d sha=%s" % (len(rows), h[:16]))

    # Extend with the recovered gate-confirmed rows 529..544.
    pins = json.load(open(os.path.join(kit_dir, "scen", "extension-pins.json")))
    assert pins["r528-end(base)"][0][0] == R528_END_PIN, "base pin mismatch in scen pins json"
    ext_rows = json.load(open(os.path.join(kit_dir, "scen", "chain-r544-end-extension-rows.json")))
    assert len(ext_rows) == 16, "expected 16 rows, got %d" % len(ext_rows)
    gate_nodes = {}
    for (row, lo, hi, legal) in ROWS_529_544:
        label = "r%d" % row
        if row == 530:
            # 15M battery must be 4/4 INDET (result 0, budget exhausted)
            f15 = gate_fields(kit_dir, row, passes=("pp1", "pp2", "pp3", "pp4"))
            assert f15 == (legal, 0, 15000000, 0, 15000000), "r530 15M battery: %s" % (f15,)
            glegal, is_or, budget, result, nodes = gate_fields(kit_dir, row, passes=("pp5", "pp6", "pp7", "pp8"))
            assert budget == 30000000, "r530 decisive budget: %s" % budget
        else:
            glegal, is_or, budget, result, nodes = gate_fields(kit_dir, row)
        assert glegal == legal, "r%d legal mismatch: gate %s vs facts %s" % (row, glegal, legal)
        gate_nodes[row] = (result, nodes)
        rows = insert_and_pin(label, lo, hi, result, nodes, rows, present)
        h = sha(serialize(header, rows))
        expect = pins[label + "-end"][0][0]
        assert h == expect, "%s-end pin mismatch: %s vs %s" % (label, h, expect)
        rec = [label, [lo, hi, result, nodes]]
        assert rec in ext_rows, "row %s missing from scen rows json" % label
        print("%s-end: rows=%d sha=%s verdict=%d nodes=%d MATCH" % (label, len(rows), h[:16], result, nodes))
    print("r544-end: rows=%d sha=%s" % (len(rows), h[:16]))

    # Third-node pairs: node-identical per row; r543 15M cap -> 30M clean WIN.
    third = third_pairs(kit_dir)
    third_nodes = {}
    for (row, lo, hi, legal) in ROWS_529_544:
        recs = third[row]
        expect_n = 4 if row == 543 else 2
        assert len(recs) == expect_n, "r%d: expected %d third lines, got %d" % (row, expect_n, len(recs))
        pairs = [recs[i:i + 2] for i in range(0, len(recs), 2)]
        for a, b in pairs:
            assert a[:5] == b[:5], "r%d third pair NOT node-identical: %s vs %s" % (row, a, b)
        assert recs[0][0] == legal, "r%d third legal mismatch" % row
        if row == 543:
            assert pairs[0][0][2] == 0 and pairs[0][0][3] == 15000001 and pairs[0][0][5] == "runlimit:cap", \
                "r543 15M pair: %s" % (pairs[0][0],)
            assert pairs[1][0][5] == "clean", "r543 30M pair not clean: %s" % (pairs[1][0],)
        else:
            assert recs[0][5] == "clean", "r%d third not clean: %s" % (row, recs[0][5])
        gres, gnodes = gate_nodes[row]
        decisive = pairs[-1][0]
        assert decisive[2] == gres, "r%d third verdict %d != gate verdict %d" % (row, decisive[2], gres)
        third_nodes[row] = decisive[3]
    assert third_nodes[529] == PR_R529_THIRD, "r529 checkpoint: %s" % third_nodes[529]
    print("third pairs: 16/16 node-identical; r529 checkpoint %d exact; r543 15M cap -> 30M clean WIN"
          % PR_R529_THIRD)

    # Pre-registration re-scoring from raws (112th-host kit 3).
    worst, bad = 0.0, []
    for row in sorted(third_nodes):
        g = gate_nodes[row][1]
        t = third_nodes[row]
        pred = fit(t)
        rel = (g - pred) / pred
        worst = max(worst, abs(rel))
        if abs(rel) > PR_ENV:
            bad.append(row)
    assert not bad, "per-row envelope violations: %s" % bad
    tot_fit = sum(fit(t) for t in third_nodes.values())
    tot_t = sum(third_nodes.values())
    tot_g = sum(gate_nodes[r][1] for r in gate_nodes)
    assert 76.9e6 <= tot_fit <= 127.9e6, "exchangeability total OUTSIDE P5-P95: %.2fM" % (tot_fit / 1e6)
    assert 67.5e6 <= tot_fit <= 143.3e6, "exchangeability total FALSIFIED"
    lo_band, hi_band = tot_fit - 2 * PR_ENV * tot_t, tot_fit + 2 * PR_ENV * tot_t
    assert lo_band <= tot_g <= hi_band, "decisive-subset total OUTSIDE: %s not in [%.0f, %.0f]" % (tot_g, lo_band, hi_band)
    capped = [r for r in third if r >= 530 and third[r][0][5] == "runlimit:cap"]
    assert len(capped) <= 5, "cap-count FALSIFIED: %s" % capped
    print("prereg: worst |rel| %.4f <= %.4f; sum fit(third) %.2fM INSIDE [76.9M,127.9M]; "
          "sum gate %d INSIDE [%.2fM, %.2fM]; cap-count %d INSIDE [0,5]"
          % (worst, PR_ENV, tot_fit / 1e6, tot_g, lo_band / 1e6, hi_band / 1e6, len(capped)))

    # facts CSV check against the rebuilt r544-end state.
    import csv as _csv
    facts = os.path.join(kit_dir, "output", "worklist-facts-492-703-r544end.csv")
    n = n_in = 0
    for rec in _csv.DictReader(open(facts)):
        n += 1
        k = row_key("s5verdict,%s,%s,5,2,0" % (rec["lo"], rec["hi"]))
        if k in present:
            n_in += 1
            f_ = present[k].split(",")
            assert rec["in_chain_r544end"] == "1", "row %s in-chain but flag 0" % rec["probe_order"]
            assert rec["in_chain_verdict_r544end"] == f_[4] and rec["in_chain_nodes_r544end"] == f_[5], rec["probe_order"]
        else:
            assert rec["in_chain_r544end"] == "0", "row %s absent but flag set" % rec["probe_order"]
    print("facts CSV (492-703) vs r544-end: %d rows, in-chain %d MATCH" % (n, n_in))

    frontier = None
    census = {}
    for rec in _csv.DictReader(open(facts)):
        if rec["in_chain_r544end"] == "0":
            if frontier is None:
                frontier = rec
            census[rec["serving_class"]] = census.get(rec["serving_class"], 0) + 1
    assert frontier is not None
    assert frontier["probe_order"] == "545", "frontier should be 545"
    assert frontier["serving_class"] == "13758", "frontier class should be 13758"
    assert sorted(census.items()) == [("13758", 53), ("14103", 53), ("16513", 53)], census
    print("frontier: row %s class %s key %s:%s legal %s"
          % (frontier["probe_order"], frontier["serving_class"], frontier["lo"], frontier["hi"], frontier["legal"]))
    print("remaining per class (492-703): %s" % sorted(census.items(), key=lambda kv: int(kv[0])))
    print("ALL PINS MATCH; r544-end reproduced byte-exact from published bytes.")


if __name__ == "__main__":
    main()
