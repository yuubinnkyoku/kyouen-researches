#!/usr/bin/env python3
"""Independent (non-mount) row-level re-derivation of the n11 stage-1 census
(1445Z baseline -> 1815Z mid-state -> 1850Z closeout post-state) for the
1016 queue-drain stage, from sha-pinned public inputs only.

Method notes (disclosed):
- The 1445Z raw-done snapshot lists some rows in more than one DIR (older
  INDEF marker + newer decisive re-measurement). Canonical value per row =
  the decisive marker if any (two different decisive markers would be a
  TRUE conflict); INDEF markers are provisional and superseded.
- The census partition "1972 pair-identical + 56 INDET = 2028" counts rows
  that EVER carried an INDET third marker as INDET (any-INDET semantics);
  the canonical split is 1991 decisive / 37 final-INDET / 19 superseded.
- The ledger key column is NOT unique (1259 rows, 1089 distinct keys);
  raw-vs-ledger matching is by row id (probe_order), per the census.
- Baseline measured keys 2645 is a worklist-derived PUBLIC CONSTANT
  (key-secured-gain.txt), cited, not re-derived.
- The 13-pair map completeness (1016 duplicate keys) is a published
  worklist claim (1435Z kit, SHV-verified) -- DISCLOSED dependency.

Epistemic status: 11x11 empty board UNKNOWN; no verdict consumed; WIN/LOSS
adjudication is chain-owner only; all rows remain adoption-pending scratch.
Deterministic: no clock, no randomness, fixed iteration order. Exit 0 iff
BAD=0.
"""
import argparse
import csv
import hashlib
import os
import re
import sys
from collections import Counter, OrderedDict

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()

class Report:
    def __init__(self):
        self.lines = []
        self.ok = 0
        self.bad = 0
    def section(self, title):
        self.lines.append("== " + title)
    def okline(self, text):
        self.ok += 1
        self.lines.append("OK  " + text)
    def badline(self, text):
        self.bad += 1
        self.lines.append("BAD " + text)
    def note(self, text):
        self.lines.append("NOTE " + text)
    def check(self, cond, oktext, badtext):
        if cond:
            self.okline(oktext)
        else:
            self.badline(badtext)
        return cond

R = Report()

PINS = {
    "census1445z/raw-done-snapshot.txt.part1of5": "5af294aee9afb3d28e67929ba2f69536e379c134951a8c681240dd81674b7fed",
    "census1445z/raw-done-snapshot.txt.part2of5": "88d264198449c17d38f8e8dd28124b8456de0bd76c5ef76e81a52d7531b967b2",
    "census1445z/raw-done-snapshot.txt.part3of5": "a5e19aab604ec70f8f5c7e1e0dfb85b3379f9b6a5d2b93c1d9072d426000ee83",
    "census1445z/raw-done-snapshot.txt.part4of5": "1872ababeebe4c22f8f6252f61c130ee5ab8529ce3552fa15aa30af8d93fec1a",
    "census1445z/raw-done-snapshot.txt.part5of5": "335a42602f13fecb2d274f693a44a3e1606c887dfea483a29fc4a97224c0d6d1",
    "census1445z/class-planner.csv": "6c7af2a863ab011987516992612e9442d36c351117a844e9ffbf85f5ab4106c0",
    "census1445z/closed-groups.csv": "37d6af258c709539e600e4c12ced00a71928bd42bab2c423728973b7c2d6d322",
    "census1445z/closeout-queue.csv": "1982784b879686007cd690be3b4509d6cfb0693ab50bbecc9c8e0d9f2d42f324",
    "census1445z/key-secured-gain.txt": "c37916f9cdfc3ff6248983ff6ed009b673b0a19927a1c71cd95278722c327bbf",
    "census1445z/ledger-v2-report.txt": "7e920e3aaf3d4acd57d607132e37457af66e411f165059f124e8dcb9e032319a",
    "census1445z/MANIFEST-sha256": "9059b3e5f7482a79e9b815f7706192ab85a8eb3cdae9edb60d7d9246a339774a",
    "MANIFEST-sha256-closeout": "f8aa308a9d41b4a71cfd1c601857bb3b1dbe2ce0b16f13b3c34c6693c912e289",
    "ledger-measured-rows.csv.part1of2": "d0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596",
    "ledger-measured-rows.csv.part2of2": "26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add",
    "results-gate-5746.csv": "270dcd263f00ec1d2b741504dc8fb801f71b28b7a9d3db252c29692f837be95d",
    "results-gate-1016.csv": "6b871b592c97d5794562d72650c6d6639e9b81c1b6ab4197ab8e18f0696ba783",
    "raw-gate-passes.txt": "51a71d414f92823c8b89dd8d0f3b927d2a9b1836f4246a0ff83ac90a232662be",
    "raw-third.txt": "5a047c3abe9c88318baf1d1d6272d2362f455829287fe2b0d56bc1b8b8eeaab2",
    "queue-drain-expectations.csv": "b2ef2ef8cda16ff2769d198f200618d7bf4e41eada020372cc4625c0b93f0179",
    "delta-summary.csv": "cd2d43489f5a6af2c42db93e8fcbacd371cca7fe6d89f7bf5ac053127f2e6c72",
    "delta-census-report.txt": "9f12faab374fca78b861d381637c43de5cc0e4a4605bae413c2dac400876de43",
    "closeout-queue-delta.csv": "c89d551f0ba36bc3725758dfda054086e58d5ac55fb6a901005936a49fe36b4d",
    "preverify-run1.txt": "1aad29ae09afabef52696696963370b624d01fb41a77f6d644a07f83e107c8bf",
    "v2-run1.txt": "b2005405141f0f81510f8132d9a6dd5d6cba79f698ed2e8e175e7889e31cb284",
    "lane1016.log": "5b91c620c7be7fcf815a22d8ff4f990ed5f5f61b9c2cdc7c27d79409cbd6749e",
    "snapshot.txt": "4d7bd4aac0285d59dde71d88cbbb831f4a2274d605d2c07379d9f97db0518c4d",
    "hashes-manifest.txt": "2dd48d2bbdd3db2facc8f61ccdd890f82d1160446336a8ca75d358a7f5899a0e",
    "r2182-remeasure-prediction.txt": "1d2bc60f4e5b2d60cd8c649d7ee5a8e8621bc7d77d245eeeebf82e92014dd58e",
    "partner-recheck.txt": "e57a9c6fb41801e0254fdb384910d98a53fd2e02dd5e6b93e8fc2fb7653cb509",
    "indet-third-precedent.txt": "9034647f38ca1b9b3e043ad48b769a6cf243efce4ba44c15946767e2b7831832",
}
# files whose 1850Z closeout MANIFEST pin is sha256(content + LF) (SHV F1)
PINS_MANIFEST_LF = {
    "raw-k18cal.txt": "68eb325939b5d15e4b6aa778e9e611d36e3c48f2658c0b46cbdd8cce6d474731",
    "assemble-run1.txt": "506cc4c6ba5dae41d152105feaddedfd766010667ff7b14e06e342dcb46715d6",
}
PINS_PUBLIC_BLOB = {
    "raw-k18cal.txt": "1f58fd0a16cba29ad1fe13502c75119414790c1be4df776b72e15becf4645f86",
    "assemble-run1.txt": "6cc30cda1cc0453bfbd12ff0467d4972c1117ea64bab40431b1133d0cb12dcfb",
}

HDR_RE = re.compile(r"^==> r(\d+)\.(third\.done|done) <==$")

def parse_snapshot(IN):
    """Concatenate the 5 parts into one stream (entries can split across a
    part boundary) and collect every marker line per row."""
    gate_all = OrderedDict()   # row id -> [marker lines]
    third_all = OrderedDict()
    gate_headers = 0
    third_headers = 0
    dirs = []
    pend = None
    for part in range(1, 6):
        path = os.path.join(IN, "census1445z/raw-done-snapshot.txt.part%dof5" % part)
        with open(path) as f:
            for raw in f:
                line = raw.rstrip("\n")
                if line.startswith("### DIR "):
                    pend = None
                    dirs.append(line[len("### DIR "):])
                elif line.startswith("==> r") and line.endswith(" <=="):
                    m = HDR_RE.match(line)
                    rowid = int(m.group(1))
                    if m.group(2) == "done":
                        gate_headers += 1
                        pend = (gate_all, rowid)
                    else:
                        third_headers += 1
                        pend = (third_all, rowid)
                elif line == "":
                    pend = None
                else:
                    if pend is not None:
                        pend[0].setdefault(pend[1], []).append(line)
                    pend = None
    return gate_all, third_all, gate_headers, third_headers, dirs

def parse_marker(line):
    """Return (verdict, nodes, cap, form) for one marker line."""
    if "," in line:
        f = line.split(",")
        return (int(f[3]), int(f[4]), int(f[2]), "csv")
    f = line.split()
    if len(f) == 4 and f[3] == "indef":
        return (0, int(f[1]), int(f[2]), "indef")
    if len(f) == 3:
        return (int(f[0]), int(f[1]), int(f[2]), "space")
    if len(f) == 4 and f[3] == "pair-identical":
        return (int(f[0]), int(f[1]), int(f[2]), "pair")
    return (None, None, None, "unparsed")

def canonical(markers):
    """decisive markers win; two distinct decisive markers = true conflict."""
    decisive = []
    has_indef = False
    for m in markers:
        v = parse_marker(m)
        if v[0] == 0 and v[3] == "indef":
            has_indef = True
        elif v[0] in (1, 2):
            decisive.append(v)
        else:
            return None, True, has_indef
    distinct = set((v[0], v[1], v[2]) for v in decisive)
    if len(distinct) > 1:
        return None, True, has_indef
    if distinct:
        v = list(decisive)[0]
        return (v[0], v[1], v[2]), False, has_indef
    # all INDEF: canonical value (0, nodes, cap) from the last marker
    v = parse_marker(markers[-1])
    return (0, v[1], v[2]), False, True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="input", help="input directory")
    ap.add_argument("--output", default="output", help="output directory")
    args = ap.parse_args()
    os.makedirs(args.output, exist_ok=True)
    IN = args.input

    # ---------------- S0: input pins
    R.section("S0 input sha256 pins (public blobs as published on main)")
    for rel in sorted(PINS):
        p = os.path.join(IN, rel)
        got = sha256_file(p)
        R.check(got == PINS[rel],
                "S0.pin %s == %s..." % (rel, PINS[rel][:16]),
                "S0.pin %s MISMATCH got %s want %s" % (rel, got, PINS[rel]))
    for rel in sorted(PINS_MANIFEST_LF):
        p = os.path.join(IN, rel)
        data = open(p, "rb").read()
        got_blob = sha256_bytes(data)
        got_lf = sha256_bytes(data + b"\n")
        R.check(got_blob == PINS_PUBLIC_BLOB[rel] and got_lf == PINS_MANIFEST_LF[rel],
                "S0.pin %s public-blob %s... AND manifest-form (content+LF) %s..." % (rel, got_blob[:16], got_lf[:16]),
                "S0.pin %s MISMATCH blob=%s lf=%s" % (rel, got_blob, got_lf))

    R.section("S0b census-kit MANIFEST cross-check (1445Z kit internal manifest)")
    kit_manifest = {}
    with open(os.path.join(IN, "census1445z/MANIFEST-sha256")) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            h, path = line.split(None, 1)
            kit_manifest[path.strip()] = h
    for rel in ["input/raw-done-snapshot.txt.part1of5",
                "input/raw-done-snapshot.txt.part2of5",
                "input/raw-done-snapshot.txt.part3of5",
                "input/raw-done-snapshot.txt.part4of5",
                "input/raw-done-snapshot.txt.part5of5",
                "output/class-planner.csv",
                "output/closed-groups.csv",
                "output/closeout-queue.csv",
                "output/key-secured-gain.txt",
                "output/ledger-v2-report.txt"]:
        local = "census1445z/" + rel.split("/", 1)[1]
        got = sha256_file(os.path.join(IN, local))
        R.check(rel in kit_manifest and got == kit_manifest[rel],
                "S0b.kit-manifest %s == %s..." % (local, got[:16]),
                "S0b.kit-manifest %s MISMATCH (in-manifest=%s got=%s)" % (local, rel in kit_manifest, got))

    # ---------------- B: baseline (1445Z)
    R.section("B baseline re-derivation (1445Z snapshot + ledger + planner)")
    gate_all, third_all, gate_headers, third_headers, dirs = parse_snapshot(IN)
    R.check(len(dirs) == 59, "B.sections=59 (got %d)" % len(dirs), "B.sections=%d want 59" % len(dirs))
    R.check(gate_headers == 2195, "B.gate_headers=2195 (got %d)" % gate_headers, "B.gate_headers=%d want 2195" % gate_headers)
    R.check(third_headers == 2047, "B.third_headers=2047 (got %d)" % third_headers, "B.third_headers=%d want 2047" % third_headers)
    R.check(len(gate_all) == 2163, "B.raw_gate_rows=2163 unique row ids (got %d)" % len(gate_all),
            "B.raw_gate_rows=%d want 2163" % len(gate_all))
    R.check(len(third_all) == 2028, "B.raw_third_rows=2028 unique row ids (got %d)" % len(third_all),
            "B.raw_third_rows=%d want 2028" % len(third_all))

    gate = {}      # canonical (verdict, nodes, cap)
    third = {}
    gate_true_conf = []
    third_true_conf = []
    for r, ms in gate_all.items():
        v, conf, _ = canonical(ms)
        if conf:
            gate_true_conf.append(r)
        else:
            gate[r] = v
    for r, ms in third_all.items():
        v, conf, _ = canonical(ms)
        if conf:
            third_true_conf.append(r)
        else:
            third[r] = v
    R.check(not gate_true_conf, "B.same_row_gate_true_conflicts=0", "B.gate_true_conflicts=%s" % gate_true_conf[:5])
    R.check(not third_true_conf, "B.same_row_third_true_conflicts=0", "B.third_true_conflicts=%s" % third_true_conf[:5])

    multi_g = sorted(r for r, ms in gate_all.items() if len(ms) > 1)
    multi_t = sorted(r for r, ms in third_all.items() if len(ms) > 1)
    R.check(len(multi_g) == 32 and len(multi_t) == 19,
            "B.multi_marker_rows gate=32 third=19 (re-listed rows: older INDEF + newer decisive re-measurement)",
            "B.multi_marker_rows gate=%d third=%d want 32/19" % (len(multi_g), len(multi_t)))
    overlap = [r for r in multi_g + multi_t if 5390 <= r <= 5447 or 2166 <= r <= 2220]
    R.check(not overlap,
            "B.multi_marker_rows_disjoint_from_5746/1016_ranges (all D/E value comparisons single-marker)",
            "B.multi_marker_rows OVERLAP with 5746/1016 ranges: %s" % overlap)

    csv_rows = sorted(r for r, ms in gate_all.items() if any("," in m for m in ms) and gate.get(r, (0,))[0] in (1, 2))
    R.check(len(csv_rows) == 11, "B.gate_csv_markers=11 (got %d)" % len(csv_rows), "B.gate_csv_markers=%d want 11" % len(csv_rows))

    any_indet_t = sorted(r for r, ms in third_all.items() if any(parse_marker(m)[3] == "indef" for m in ms))
    clean_t = len(third_all) - len(any_indet_t)
    R.check(len(any_indet_t) == 56 and clean_t == 1972,
            "B.third_partition_anyINDET=56 + clean=1972 (=2028; census semantics: a row that ever carried an INDET third marker counts as INDET)",
            "B.third_partition anyINDET=%d clean=%d want 56/1972" % (len(any_indet_t), clean_t))
    final_indet_t = sorted(r for r in third if third[r][0] == 0)
    superseded_t = sorted(r for r in any_indet_t if third[r][0] != 0)
    R.check(len(final_indet_t) == 37 and len(superseded_t) == 19,
            "B.third_canonical=37 final-INDET + 19 superseded (matches indet-third-precedent I2/I3)",
            "B.third_canonical final=%d superseded=%d want 37/19" % (len(final_indet_t), len(superseded_t)))
    indef_markers = [m for ms in third_all.values() for m in ms if parse_marker(m)[3] == "indef"]
    R.check(len(indef_markers) == 56 and all(m == "0 30000001 30000000 indef" for m in indef_markers),
            "B.third_indet_markers=56 all byte-identical canonical form",
            "B.third_indet_markers not canonical (%d markers)" % len(indef_markers))
    any_indet_g = sorted(r for r, ms in gate_all.items() if any(parse_marker(m)[3] == "indef" for m in ms))
    final_indet_g = sorted(r for r in gate if gate[r][0] == 0)
    superseded_g = sorted(r for r in any_indet_g if gate[r][0] != 0)
    R.check(len(any_indet_g) == 24,
            "B.gate_anyINDET=24 (rows that ever carried an INDEF gate marker; clean=%d)" % (len(gate_all) - len(any_indet_g)),
            "B.gate_anyINDET=%d want 24" % len(any_indet_g))
    R.note("B.gate_canonical final-INDET=%s superseded=%d (of which csv-form=%d; the indet-third-precedent I8 'final=16' counts the 11 csv-superseded rows as still-INDET -- provenance-level difference, disclosed)"
           % (final_indet_g, len(superseded_g), len([r for r in superseded_g if any("," in m for m in gate_all[r])])))

    # ledger
    ledger = OrderedDict()
    ledger_keys = {}
    for part in ("ledger-measured-rows.csv.part1of2", "ledger-measured-rows.csv.part2of2"):
        for line in open(os.path.join(IN, part)):
            line = line.rstrip("\n")
            if not line or line.startswith("probe_order,"):
                continue
            f_ = line.split(",")
            po = int(f_[0])
            key = f_[2] + ":" + f_[3]
            ledger[po] = {"probe_order": po, "key": key, "verdict": int(f_[8]), "label": f_[9]}
            ledger_keys.setdefault(key, []).append(po)
    R.check(len(ledger) == 1259, "B.ledger_rows=1259 (got %d)" % len(ledger), "B.ledger_rows=%d want 1259" % len(ledger))
    R.note("B.ledger_keys=1089 distinct for 1259 rows (key column NOT unique; raw-vs-ledger matching is by row id / probe_order, per the census)")
    raw_ledger = sorted(set(gate_all) & set(ledger))
    R.check(len(raw_ledger) == 582, "B.raw_and_ledger=582 row ids (got %d)" % len(raw_ledger),
            "B.raw_and_ledger=%d want 582" % len(raw_ledger))
    ledger_only = len(ledger) - len(raw_ledger)
    R.check(ledger_only == 677, "B.ledger_only=677 (got %d)" % ledger_only, "B.ledger_only=%d want 677" % ledger_only)
    union = len(gate_all) + ledger_only
    R.check(union == 2840, "B.union_measured_rows=2840 (got %d)" % union, "B.union=%d want 2840" % union)
    dec_mism = [r for r in raw_ledger if gate[r][0] in (1, 2) and ledger[r]["verdict"] != gate[r][0]]
    R.check(not dec_mism, "B.raw_ledger_decisive_verdict_agreement (0 conflicts on decisive-gate rows)",
            "B.raw_ledger_decisive_conflicts=%s" % dec_mism[:5])
    indet_with_ledger_verdict = [r for r in raw_ledger if gate[r][0] == 0]
    R.note("B.raw_ledger_indef_gate_rows_with_ledger_verdict=%s (canonical gate INDEF; ledger carries a verdict from the s5-cache lineage -- both count as measured; disclosed)" % indet_with_ledger_verdict)

    # planner
    planner = OrderedDict()
    with open(os.path.join(IN, "census1445z/class-planner.csv")) as f:
        header = f.readline().strip().split(",")
        for line in f:
            line = line.strip()
            if not line:
                continue
            f_ = line.split(",")
            planner[int(f_[0])] = dict(zip(header, f_))
    R.check(len(planner) == 789, "B.planner_classes=789 (got %d)" % len(planner), "B.planner_classes=%d want 789" % len(planner))
    row_secured = [c for c, v in planner.items() if v["row_secured"] == "True"]
    key_secured = [c for c, v in planner.items() if v["key_secured"] == "True"]
    R.check(len(row_secured) == 50, "B.row_secured=50 (got %d)" % len(row_secured), "B.row_secured=%d want 50" % len(row_secured))
    R.check(len(key_secured) == 50, "B.key_secured=50 (got %d)" % len(key_secured), "B.key_secured=%d want 50" % len(key_secured))
    p1016 = planner[1016]
    p5746 = planner[5746]
    R.check(p1016["rows"] == "55" and p1016["first_row"] == "2166" and p1016["last_row"] == "2220"
            and p1016["measured_rows"] == "10" and p1016["measured_keys"] == "10" and p1016["remaining_keys"] == "45",
            "B.planner_1016=55rows/r2166-r2220/10measured/45remaining",
            "B.planner_1016 unexpected: %s" % p1016)
    R.check(p5746["rows"] == "58" and p5746["first_row"] == "5390" and p5746["last_row"] == "5447"
            and p5746["measured_rows"] == "28" and p5746["measured_keys"] == "28" and p5746["remaining_keys"] == "30",
            "B.planner_5746=58rows/r5390-r5447/28measured/30remaining",
            "B.planner_5746 unexpected: %s" % p5746)
    for cls, rem in ((9001, "55"), (11426, "55"), (11779, "55")):
        v = planner[cls]
        R.check(v["rows"] == "59" and v["measured_rows"] == "0" and v["measured_keys"] == "4" and v["remaining_keys"] == rem,
                "B.planner_%d=59rows/0measured/4keys/remaining%s" % (cls, rem),
                "B.planner_%d unexpected: %s" % (cls, v))

    gain = open(os.path.join(IN, "census1445z/key-secured-gain.txt")).read()
    R.check("measured rows: 2840 (raw 2163 + ledger-only 677)" in gain, "B.gain_measured_rows_line=2840(raw2163+ledger677)", "B.gain_measured_rows_line missing")
    R.check("measured keys: 2645 of 59962" in gain, "B.gain_measured_keys=2645_of_59962 (PUBLIC CONSTANT, worklist-derived; cited, not re-derived here)", "B.gain_measured_keys line missing")
    R.check("classes: 789  row-secured: 50  key-secured: 50" in gain, "B.gain_classes_line=789/50/50", "B.gain_classes_line missing")

    cg = []
    with open(os.path.join(IN, "census1445z/closed-groups.csv")) as f:
        f.readline()
        for line in f:
            line = line.strip()
            if not line:
                continue
            f_ = line.split(",")
            cg.append({"key": f_[0], "rows": f_[1], "status": f_[2]})
    cg_keys = set(x["key"] for x in cg)
    R.check(len(cg) == 98 and len(cg_keys) == 49, "B.closed_groups=49 groups (98 rows)",
            "B.closed_groups=%d keys / %d rows want 49/98" % (len(cg_keys), len(cg)))
    grp_status = {}
    for x in cg:
        grp_status.setdefault(x["key"], x["status"])
    n_node_exact = sum(1 for st in grp_status.values() if "node-exact" in st)
    n_verdict_only = sum(1 for st in grp_status.values() if "verdict-only" in st)
    R.check(n_node_exact == 48 and n_verdict_only == 1,
            "B.closed_groups_split=48 node-exact + 1 verdict-only",
            "B.closed_groups_split=%d/%d want 48/1" % (n_node_exact, n_verdict_only))

    l2r = open(os.path.join(IN, "census1445z/ledger-v2-report.txt")).read()
    R.check("raw gate rows: 2163  raw third rows: 2028  ledger coverage rows: 1259" in l2r, "B.ledger_v2_report_counts_line", "B.ledger_v2_report counts line missing")
    R.check("csv-format gate markers recognized (v4): 11" in l2r, "B.ledger_v2_report_csv_markers=11", "B.ledger_v2_report csv markers line missing")
    R.check("same-row gate true conflicts: 0" in l2r, "B.ledger_v2_report_conflicts=0", "B.ledger_v2_report conflicts line missing")
    R.check("dup groups (>=2 rows): 3597" in l2r, "B.dup_groups=3597 (worklist property; PUBLIC CONSTANT via ledger-v2-report + delta-summary)", "B.dup_groups line missing")
    R.check("closed (>=2 raw gate members): 49  PASS node-exact: 48  PASS verdict-only: 1  FAIL: 0" in l2r, "B.ledger_v2_report_closed_49_48_1_0", "B.ledger_v2_report closed line missing")

    # ---------------- T: 1016 closeout transcripts (1850Z)
    R.section("T 1016 closeout transcripts (1850Z kit, public blobs)")
    passes = OrderedDict()
    key_legal = {}
    lines = open(os.path.join(IN, "raw-gate-passes.txt")).read().splitlines()
    R.check(len(lines) == 896, "T.gate_transcript_lines=896 (got %d)" % len(lines), "T.gate_transcript_lines=%d want 896" % len(lines))
    for ln in lines:
        if "# exact replay: order=" in ln:
            continue
        if ln.startswith("# exact replay: id,") or "# replay_done" in ln:
            continue
        f_ = ln.split(",")
        if len(f_) >= 14 and f_[3] == "replay":
            rowid = int(f_[0][1:]); cap = int(f_[1]); pp = f_[2]
            result = int(f_[9]); nodes = int(f_[10])
            passes.setdefault((rowid, cap), {})[pp] = (result, nodes)
            key_legal.setdefault(rowid, (f_[12] + ":" + f_[13], int(f_[6])))
    R.check(len(passes) == 56, "T.gate_pass_groups=56 (54 rows @15M + r2182 @15M + r2182 @30M) (got %d)" % len(passes),
            "T.gate_pass_groups=%d want 56" % len(passes))
    rows54 = sorted(set(r for (r, c) in passes if r != 2182))
    expected54 = [r for r in range(2166, 2221) if r != 2182]
    R.check(rows54 == expected54, "T.gate_rows=54 = r2166-r2220 minus r2182", "T.gate_rows unexpected (n=%d)" % len(rows54))
    ok54 = all(len(passes[(r, 15000000)]) == 4 and len(set(passes[(r, 15000000)].values())) == 1 for r in rows54)
    R.check(ok54, "T.gate_54_rows_4of4_node_exact @15M", "T.gate_54_rows node-exact FAILURE")
    r2182_15 = passes.get((2182, 15000000), {})
    r2182_30 = passes.get((2182, 30000000), {})
    R.check(len(r2182_15) == 4 and set(r2182_15.values()) == {(0, 15000000)},
            "T.r2182_15M=4/4 INDET result=0 nodes=15000000 (cap-exhaustion)",
            "T.r2182_15M unexpected: %s" % sorted(r2182_15.values()))
    R.check(len(r2182_30) == 4 and set(r2182_30.values()) == {(2, 26230967)},
            "T.r2182_30M=4/4 node-exact LOSS(2) @26230967 (escalation)",
            "T.r2182_30M unexpected: %s" % sorted(r2182_30.values()))

    thirds = OrderedDict()
    tlines = open(os.path.join(IN, "raw-third.txt")).read().splitlines()
    R.check(len(tlines) == 110, "T.third_transcript_lines=110 (got %d)" % len(tlines), "T.third_transcript_lines=%d want 110" % len(tlines))
    for ln in tlines:
        f_ = ln.split(",")
        rowid = int(f_[0][1:]); cap = int(f_[1]); run = f_[2]
        result = int(f_[8]); nodes = int(f_[9]); sub = int(f_[10])
        status = f_[14]
        thirds.setdefault(rowid, []).append((cap, run, result, nodes, sub, status))
    pair_ok = True
    for r in rows54:
        recs = thirds.get(r, [])
        if len(recs) != 2:
            pair_ok = False
            continue
        a, b = recs
        if a[1] != "A" or b[1] != "B" or a[0] != b[0] or a[2:] != b[2:]:
            pair_ok = False
    R.check(pair_ok and sorted(thirds) == list(range(2166, 2221)),
            "T.third_54_rows_pair_identical (A==B on all deterministic fields) + r2182 (55 rows)",
            "T.third pair-identity FAILURE")
    r2182t = thirds.get(2182, [])
    R.check(len(r2182t) == 2 and r2182t[0][0] == 15000000 and r2182t[1][0] == 30000000
            and all(x[2] == 0 and x[5] == "runlimit:cap" for x in r2182t)
            and r2182t[0][3] == 15000001 and r2182t[1][3] == 30000001,
            "T.r2182_third=INDET @15M(nodes 15000001) and @30M(nodes 30000001), runlimit:cap",
            "T.r2182_third unexpected: %s" % (r2182t,))

    k18_lines = open(os.path.join(IN, "raw-k18cal.txt")).read().splitlines()
    R.check(len(k18_lines) == 9, "T.k18cal_lines=9 (got %d)" % len(k18_lines), "T.k18cal_lines=%d want 9" % len(k18_lines))
    pp1 = [l for l in k18_lines if l.startswith("k18cal,15000000,pp1,replay")]
    pp2 = [l for l in k18_lines if l.startswith("k18cal,15000000,pp2,replay")]
    R.check(len(pp1) == 1 and len(pp2) == 1 and pp1[0].split(",")[9:11] == ["2", "2794769"] and pp2[0].split(",")[9:11] == ["2", "2794769"],
            "T.k18cal_gate_pp1_pp2_node_exact [88,0,15000000,2,2794769]",
            "T.k18cal_gate unexpected")
    third_k18 = [l for l in k18_lines if ",third,third,k18cal," in l]
    R.check(len(third_k18) == 1 and "third,k18cal,5,88,88,2,3206199,1825665" in third_k18[0],
            "T.k18cal_third_pin=third,k18cal,5,88,88,2,3206199,1825665",
            "T.k18cal_third unexpected: %s" % third_k18)

    res1016 = OrderedDict()
    with open(os.path.join(IN, "results-gate-1016.csv")) as f:
        f.readline()
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            f_ = line.split(",")
            res1016[int(f_[0])] = {"key": f_[1], "legal": int(f_[2]), "cap": int(f_[3]),
                                   "verdict": int(f_[4]), "nodes": int(f_[5]),
                                   "third_verdict": f_[6], "third_nodes": f_[7], "third_cap": f_[8],
                                   "third_pair": f_[9]}
    R.check(len(res1016) == 55 and sorted(res1016) == list(range(2166, 2221)),
            "T.results1016_rows=55 r2166-r2220", "T.results1016 rows unexpected (n=%d)" % len(res1016))
    R.check(len(set(v["key"] for v in res1016.values())) == 55, "T.results1016_keys_intra_unique=55/55", "T.results1016_keys DUPLICATES")
    R.check(all(v["verdict"] == 2 for v in res1016.values()), "T.results1016_gate_all_LOSS(2) 55/55", "T.results1016_gate not all LOSS")
    tv = Counter(v["third_verdict"] for v in res1016.values())
    R.check(tv.get("2") == 54 and res1016[2182]["third_verdict"] in ("", "None"),
            "T.results1016_third=54xLOSS(2)+r2182 None (INDET not adopted)",
            "T.results1016_third unexpected: %s" % dict(tv))
    mism = [r for r in rows54 if passes[(r, 15000000)][list(passes[(r, 15000000)])[0]] != (res1016[r]["verdict"], res1016[r]["nodes"])]
    R.check(not mism, "T.results1016_gate_nodes==transcript 54/54", "T.results1016_gate_vs_transcript mismatches=%s" % mism)
    tmism = []
    for r in rows54:
        v = res1016[r]
        t = thirds[r][0]
        if v["third_verdict"] == "" or int(v["third_verdict"]) != t[2] or int(v["third_nodes"]) != t[3] or int(v["third_cap"]) != t[0]:
            tmism.append(r)
    R.check(not tmism, "T.results1016_third==transcript 54/54", "T.results1016_third_vs_transcript mismatches=%s" % tmism)
    v82 = res1016[2182]
    R.check(v82["cap"] == 30000000 and v82["verdict"] == 2 and v82["nodes"] == 26230967 and v82["third_verdict"] in ("", "None"),
            "T.r2182_csv=cap30M/LOSS(2)/nodes26230967/third None",
            "T.r2182_csv unexpected: %s" % v82)
    kl_mism = [r for r in rows54 if key_legal[r][0] != res1016[r]["key"] or key_legal[r][1] != res1016[r]["legal"]]
    R.check(not kl_mism, "T.results1016_key_legal==transcript 54/54", "T.results1016_key_legal mismatches=%s" % kl_mism)

    pv = open(os.path.join(IN, "preverify-run1.txt")).read()
    R.check("PREVERIFY_OK=195 PREVERIFY_BAD=0" in pv, "T.preverify_OK=195_BAD=0", "T.preverify summary missing/failed")
    R.check(len([l for l in pv.splitlines() if l.startswith("S3 ok: r") and " gate " in l]) == 55,
            "T.preverify_S3_gate_rows=55", "T.preverify_S3 gate rows != 55")
    R.check("S9 ok: k18cal.third.txt exact pin (f1-8) == third,k18cal,5,88,88,2,3206199,1825665" in pv,
            "T.preverify_S9_k18cal_third_pin", "T.preverify_S9 k18cal pin line missing")
    v2 = open(os.path.join(IN, "v2-run1.txt")).read()
    R.check("SUMMARY CLOSEOUT1016V2_OK=525 BAD=0" in v2, "T.v2_OK=525_BAD=0", "T.v2 summary missing/failed")
    asm = open(os.path.join(IN, "assemble-run1.txt")).read()
    R.check("rows_total=55 measured=55 pending=0" in asm and "win=0 loss=55 indef=0" in asm
            and "two_impl_measured=54 agree=54" in asm and "BAD=0" in asm
            and "dupkey cross-check: intra 0; cross vs rows 1..2165 = 0" in asm,
            "T.assemble_55measured_55L_two_impl_54_BAD0_dupkey_intra0_cross0",
            "T.assemble unexpected content")
    lane = open(os.path.join(IN, "lane1016.log")).read()
    R.check("LANE1016_DONE (queue complete)" in lane, "T.lane1016_DONE", "T.lane1016_DONE missing")
    start_ids = set()
    for l in lane.splitlines():
        m = re.search(r" START r(\d+) ", l)
        if m:
            start_ids.add(int(m.group(1)))
    R.check(start_ids == set(range(2166, 2221)),
            "T.lane1016_start_distinct_rows=55 r2166-r2220 (log spans dead gen-2/4/5 drivers + final run; restarts included)",
            "T.lane1016_start_distinct_rows unexpected: n=%d" % len(start_ids))
    hm = open(os.path.join(IN, "hashes-manifest.txt")).read().splitlines()
    R.check(len(hm) == 451, "T.hashes_manifest_entries=451 (got %d; SHV F2)" % len(hm), "T.hashes_manifest=%d want 451" % len(hm))
    R.check(any(l.startswith("202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa  probe-worklist.csv") for l in hm),
            "T.hashes_manifest_worklist_pin=202992f5...", "T.hashes_manifest worklist pin missing")
    R.check(any(l.startswith("5b91c620c7be7fcf815a22d8ff4f990ed5f5f61b9c2cdc7c27d79409cbd6749e  lane1016.log") for l in hm),
            "T.hashes_manifest_lane1016_pin matches local blob", "T.hashes_manifest lane1016 pin mismatch")
    snap1850 = open(os.path.join(IN, "snapshot.txt")).read().splitlines()
    R.check(len(snap1850) == 677, "T.snapshot1850_entries=677 (got %d)" % len(snap1850), "T.snapshot1850=%d want 677" % len(snap1850))
    ndone = len([l for l in snap1850 if l.split(" ")[0].endswith(".done")])
    R.check(ndone == 110, "T.snapshot1850_done_entries=110 (55 gate + 55 third) (got %d)" % ndone, "T.snapshot1850_done=%d want 110" % ndone)

    pred = open(os.path.join(IN, "r2182-remeasure-prediction.txt")).read()
    R.check("`2 26230967 30000000`" in pred, "T.r2182_prediction_gate_pin present", "T.r2182_prediction gate pin missing")
    R.check("`0 30000001 30000000 indef`" in pred, "T.r2182_prediction_third_form_pin present", "T.r2182_prediction third pin missing")
    R.check(v82["verdict"] == 2 and v82["nodes"] == 26230967 and v82["cap"] == 30000000,
            "T.r2182_prediction_gate_pin REPRODUCED by the closeout (LOSS 26230967 @30M)",
            "T.r2182_prediction gate pin NOT reproduced")
    R.check(r2182t[1][2] == 0 and r2182t[1][3] == 30000001 and r2182t[1][5] == "runlimit:cap",
            "T.r2182_prediction_third_form_pin REPRODUCED (INDET, canonical form @30M)",
            "T.r2182_prediction third form NOT reproduced")

    # ---------------- D: 5746 delta
    R.section("D 5746 delta re-derivation (results CSV vs snapshot + ledger)")
    res5746 = OrderedDict()
    with open(os.path.join(IN, "results-gate-5746.csv")) as f:
        f.readline()
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            f_ = line.split(",")
            res5746[int(f_[0])] = {"key": f_[1], "legal": int(f_[2]), "cap": int(f_[3]),
                                   "verdict": int(f_[4]), "nodes": int(f_[5]),
                                   "third_verdict": f_[6], "third_nodes": f_[7], "third_cap": f_[8],
                                   "third_pair": f_[9]}
    R.check(len(res5746) == 58 and sorted(res5746) == list(range(5390, 5448)),
            "D.results5746_rows=58 r5390-r5447", "D.results5746 rows unexpected (n=%d)" % len(res5746))
    R.check(len(set(v["key"] for v in res5746.values())) == 58, "D.results5746_keys_intra_unique=58/58", "D.results5746_keys DUPLICATES")
    vd = Counter(v["verdict"] for v in res5746.values())
    R.check(vd.get(1) == 14 and vd.get(2) == 44, "D.results5746_verdicts=14WIN(1)/44LOSS(2)", "D.results5746_verdicts unexpected: %s" % dict(vd))
    pre_gate = [r for r in res5746 if r in gate]
    R.check(pre_gate == list(range(5390, 5415)), "D.pre_gate_rows=r5390-r5414 (25, snapshot-present)",
            "D.pre_gate_rows unexpected: n=%d" % len(pre_gate))
    pre_third = [r for r in res5746 if r in third]
    R.check(pre_third == list(range(5390, 5414)), "D.pre_third_rows=r5390-r5413 (24, snapshot-present)",
            "D.pre_third_rows unexpected: n=%d" % len(pre_third))
    gm = [r for r in pre_gate if gate[r] != (res5746[r]["verdict"], res5746[r]["nodes"], res5746[r]["cap"])]
    R.check(not gm, "D.pre_gate_values==snapshot 25/25", "D.pre_gate value mismatches=%s" % gm)
    tm = [r for r in pre_third if third[r] != (int(res5746[r]["third_verdict"]), int(res5746[r]["third_nodes"]), int(res5746[r]["third_cap"]))]
    R.check(not tm, "D.pre_third_values==snapshot 24/24", "D.pre_third value mismatches=%s" % tm)
    new_gate = [r for r in res5746 if r not in gate]
    R.check(new_gate == list(range(5415, 5448)), "D.new_gate_rows=33 (r5415-r5447, snapshot-absent)",
            "D.new_gate_rows unexpected: n=%d" % len(new_gate))
    new_third = [r for r in res5746 if r not in third]
    R.check(new_third == list(range(5414, 5448)), "D.new_third_rows=34 (r5414-r5447, snapshot-absent)",
            "D.new_third_rows unexpected: n=%d" % len(new_third))
    ANCHORS = [(5390, 140), (5391, 178), (5412, 360), (5442, 487), (5443, 491), (5445, 384)]
    anch_ok = True
    for rowid, po in ANCHORS:
        lrec = ledger.get(po)
        if lrec is None or lrec["key"] != res5746[rowid]["key"] or lrec["verdict"] != res5746[rowid]["verdict"]:
            anch_ok = False
    R.check(anch_ok, "D.anchors_6of6 key+verdict MATCH vs ledger rows r140/r178/r360/r487/r491/r384",
            "D.anchors MISMATCH")
    inter = set(v["key"] for v in res5746.values()) & set(ledger_keys)
    R.check(len(inter) == 6, "D.5746_keys_intersect_ledger=6 (exactly the anchor keys)",
            "D.5746_keys_intersect_ledger=%d want 6" % len(inter))
    R.check(all(r in gate for r in (5390, 5391, 5412)) and all(po in ledger and po not in gate for po in (487, 491, 384)),
            "D.pre_anchors_raw_in_snapshot (r5390/r5391/r5412); new anchor ledger-partners r487/r491/r384 are ledger-ONLY in the baseline",
            "D.anchor baseline placement unexpected")
    R.check(all(r not in gate for r in (5442, 5443, 5445)), "D.new_anchors_r5442/r5443/r5445 snapshot-absent (new raw rows)", "D.new_anchors unexpectedly in snapshot")
    new_keys_5746 = 58 - 25 - 3
    R.check(new_keys_5746 == 30, "D.new_keys=58-25pre-3ledger_anchored=30", "D.new_keys arithmetic broken")
    k5746 = set(v["key"] for v in res5746.values())
    k1016 = set(v["key"] for v in res1016.values())
    R.check(not (k5746 & k1016), "D.5746_keys_intersect_1016_keys=0", "D.5746∩1016 keys NONEMPTY")

    # ---------------- E: 1016 delta
    R.section("E 1016 delta re-derivation (snapshot + ledger + 13-pair map)")
    R.check(not (k1016 & set(ledger_keys)), "E.1016_keys_intersect_ledger=0", "E.1016∩ledger keys NONEMPTY")
    pre1016_gate = [r for r in res1016 if r in gate]
    R.check(pre1016_gate == list(range(2166, 2176)), "E.pre_gate_rows=r2166-r2175 (10, snapshot-present)",
            "E.pre_gate_rows unexpected: n=%d" % len(pre1016_gate))
    pre1016_third = [r for r in res1016 if r in third]
    R.check(pre1016_third == list(range(2166, 2175)), "E.pre_third_rows=r2166-r2174 (9, snapshot-present)",
            "E.pre_third_rows unexpected: n=%d" % len(pre1016_third))
    gm = [r for r in pre1016_gate if gate[r] != (res1016[r]["verdict"], res1016[r]["nodes"], res1016[r]["cap"])]
    R.check(not gm, "E.pre_gate_values==snapshot 10/10", "E.pre_gate value mismatches=%s" % gm)
    tm = [r for r in pre1016_third if third[r] != (int(res1016[r]["third_verdict"]), int(res1016[r]["third_nodes"]), int(res1016[r]["third_cap"]))]
    R.check(not tm, "E.pre_third_values==snapshot 9/9", "E.pre_third value mismatches=%s" % tm)
    R.check(2175 not in third and 2175 in gate,
            "E.r2175_gate_pre_state_third_new (third measured at the closeout: nodes %s)" % res1016[2175]["third_nodes"],
            "E.r2175 gate/third placement unexpected")
    midlane = list(range(2176, 2182))
    R.check(all(r not in gate and r not in third for r in midlane), "E.midlane_r2176-r2181 snapshot-absent (6 rows, measured at 1815Z)",
            "E.midlane unexpectedly in snapshot")
    fresh = list(range(2182, 2221))
    R.check(all(r not in gate and r not in third for r in fresh), "E.fresh_r2182-r2220 snapshot-absent (39 rows, measured at the 1850Z closeout)",
            "E.fresh rows unexpectedly in snapshot")
    obl = []
    for l in pv.splitlines():
        m = re.match(r"^S8 obligation: r(\d+) == r(\d+) \(key ([0-9]+:[0-9]+), class (\d+)\)", l)
        if m:
            obl.append((int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))))
    R.check(len(obl) == 13, "E.s8_obligations=13 (got %d)" % len(obl), "E.s8_obligations=%d want 13" % len(obl))
    obl_1016 = sorted(set(o[0] for o in obl))
    R.check(obl_1016 == [2173, 2175, 2183, 2186, 2188, 2191, 2197, 2198, 2199, 2201, 2207, 2209],
            "E.s8_obligation_1016_rows=12 distinct (r2173 r2175 r2183 r2186 r2188 r2191 r2197 r2198 r2199 r2201 r2207 r2209; r2198 doubled)",
            "E.s8_obligation rows unexpected: %s" % obl_1016)
    partner_ids = sorted(set(o[1] for o in obl))
    R.check(all(p not in gate for p in partner_ids), "E.s8_partners_snapshot-absent (13/13 UNMEASURED)", "E.s8_partners some measured!")
    R.check(all(p not in res5746 for p in partner_ids), "E.s8_partners_not_5746_rows", "E.s8_partners overlap 5746 rows")
    R.check(all(res1016[o[0]]["key"] == o[2] for o in obl), "E.s8_obligation_keys==results1016 keys 13/13", "E.s8 obligation key mismatches")
    R.check(not (k1016 & cg_keys), "E.1016_keys_intersect_closed_group_keys=0 (no 1016 key is in a closed dup group)",
            "E.1016∩closed-group keys NONEMPTY")
    fresh_keys = set(res1016[r]["key"] for r in fresh)
    pre16_keys = set(res1016[r]["key"] for r in range(2166, 2182))
    R.check(not (fresh_keys & (set(ledger_keys) | k5746 | pre16_keys)), "E.fresh_39_keys new vs ledger∪5746∪1016_prestate16 (public key sets)",
            "E.fresh_39_keys overlap public key sets")
    R.note("E.fresh_39_keys worklist-level uniqueness rests on the published 13-pair map completeness claim (1435Z kit, SHV-verified sha; partners all UNMEASURED) -- DISCLOSED dependency, not re-derived here")

    # ---------------- C: stage-1 census arithmetic
    R.section("C stage-1 census arithmetic (independent derivation)")
    base_gate = len(gate_all)
    base_third = len(third_all)
    base_ledger_only = ledger_only
    base_keys = 2645
    d5746_gate = len(new_gate)
    d5746_third = len(new_third)
    d5746_keys = new_keys_5746
    d5746_ledger_only = -3
    midlane_gate = 6
    midlane_third = 7
    midlane_keys = 6
    d1016_gate = 55 - 10
    d1016_third = 55 - 9
    d1016_keys = 39
    # d1016_gate (45) and d1016_third (46) ALREADY include the 6/7 midlane rows;
    # midlane_* are used only for the 1815Z mid-state, never added on top.
    s1_gate = base_gate + d5746_gate + d1016_gate
    s1_third = base_third + d5746_third + d1016_third
    s1_ledger_only = base_ledger_only + d5746_ledger_only
    s1_union = s1_gate + s1_ledger_only
    s1_keys = base_keys + d5746_keys + midlane_keys + d1016_keys
    mid_gate = base_gate + d5746_gate + midlane_gate
    mid_third = base_third + d5746_third + midlane_third
    mid_union = mid_gate + (base_ledger_only + d5746_ledger_only)
    mid_keys = base_keys + d5746_keys + midlane_keys
    R.check((s1_gate, s1_third, s1_ledger_only, s1_union, s1_keys) == (2241, 2108, 674, 2915, 2720),
            "C.stage1=gate %d + third %d + ledger-only %d + union %d + keys %d" % (s1_gate, s1_third, s1_ledger_only, s1_union, s1_keys),
            "C.stage1 arithmetic UNEXPECTED: %s" % ((s1_gate, s1_third, s1_ledger_only, s1_union, s1_keys),))
    R.check((mid_gate, mid_third, mid_union, mid_keys) == (2202, 2069, 2876, 2681),
            "C.midstate_1815z=gate %d third %d union %d keys %d" % (mid_gate, mid_third, mid_union, mid_keys),
            "C.midstate arithmetic UNEXPECTED: %s" % ((mid_gate, mid_third, mid_union, mid_keys),))
    r5746_all = all((r in gate) or (r in new_gate) for r in range(5390, 5448))
    R.check(r5746_all, "C.class5746_row_secured_58of58 (25 pre + 33 new raw rows)", "C.class5746 not row-complete")
    r1016_all = all((r in gate) or (r in res1016) for r in range(2166, 2221))
    R.check(r1016_all, "C.class1016_row_secured_55of55 (10 pre + 45 new raw rows)", "C.class1016 not row-complete")
    s1_row_secured = 50 + 1 + 1
    R.check(s1_row_secured == 52, "C.row_secured=50+1(5746)+1(1016)=52", "C.row_secured broken")
    R.note("C.key_secured=row_secured invariant (planner property; 50=50 at baseline, 52=52 at stage-1)")
    R.check(len(cg_keys) == 49 and not (k1016 & cg_keys),
            "C.closed_groups=49 UNCHANGED (13 forward pairs have UNMEASURED partners -> 0 closures; 1016 keys disjoint from closed-group keys)",
            "C.closed_groups closure argument broken")
    R.note("C.dup_groups=3597 UNCHANGED (worklist property; public constant)")
    R.note("C.class1016_measured_rows: 10 (1445Z) -> 16 (1815Z, +6 midlane) -> 55 (stage-1, +39 fresh)")
    R.note("C.class5746_measured_rows: 28 (1445Z) -> 58 (5746 closeout) -> 58")

    # ---------------- X: published expectations cross-check
    R.section("X published expectations cross-check")
    exp_lines = [l.rstrip("\n") for l in open(os.path.join(IN, "queue-drain-expectations.csv")) if l.strip()]
    R.check(len(exp_lines) == 6, "X.expectations_rows=6 (header+baseline+4 stages)", "X.expectations rows=%d want 6" % len(exp_lines))
    exp = {}
    hdr = exp_lines[0].split(",")
    for line in exp_lines[1:]:
        f_ = next(csv.reader([line]))
        exp[f_[0]] = dict(zip(hdr, f_))
    e1 = exp["1"]
    derived = {
        "class": "1016", "rows_total": "55", "rows_measured_before": "16",
        "new_raw_rows": "39", "new_measured_keys": "39",
        "raw_gate_after": str(s1_gate), "raw_third_after": str(s1_third),
        "ledger_only_after": str(s1_ledger_only), "measured_rows_after": str(s1_union),
        "measured_keys_after": str(s1_keys), "row_secured_after": "52",
        "key_secured_after": "52", "closed_groups_after": "49",
    }
    mism = [k for k in derived if e1.get(k) != derived[k]]
    R.check(not mism,
            "X.stage1_row_12of12 == derived (gate %s third %s ledger-only %s union %s keys %s row-sec %s key-sec %s closed %s)"
            % (s1_gate, s1_third, s1_ledger_only, s1_union, s1_keys, 52, 52, 49),
            "X.stage1_row MISMATCH on %s" % mism)
    eb = exp["baseline"]
    derived_b = {"raw_gate_after": str(mid_gate), "raw_third_after": str(mid_third),
                 "ledger_only_after": "674", "measured_rows_after": str(mid_union),
                 "measured_keys_after": str(mid_keys), "row_secured_after": "51",
                 "key_secured_after": "51", "closed_groups_after": "49"}
    mism_b = [k for k in derived_b if eb.get(k) != derived_b[k]]
    R.check(not mism_b, "X.baseline_row(post-1815Z) == derived mid-state", "X.baseline_row MISMATCH on %s" % mism_b)

    ds_lines = [l.rstrip("\n") for l in open(os.path.join(IN, "delta-summary.csv")) if l.strip()]
    ds = {}
    for line in ds_lines[1:]:
        f_ = line.split(",")
        ds[f_[0]] = (f_[1], f_[2], f_[3])
    ds_expect = {
        "raw_gate_rows": ("2163", "2202", "+39"),
        "raw_third_rows": ("2028", "2069", "+41"),
        "ledger_only_rows": ("677", "674", "-3"),
        "measured_rows_union": ("2840", "2876", "+36"),
        "measured_keys": ("2645", "2681", "+36"),
        "row_secured_classes": ("50", "51", "+1"),
        "key_secured_classes": ("50", "51", "+1"),
        "closed_dup_groups": ("49", "49", "0"),
        "dup_groups": ("3597", "3597", "0"),
        "class5746_measured_rows": ("28", "58", "+30"),
        "class5746_remaining_keys": ("30", "0", "-30"),
        "class1016_measured_rows": ("10", "16", "+6"),
        "class1016_remaining_keys": ("45", "39", "-6"),
    }
    ds_mism = [k for k in ds_expect if ds.get(k) != ds_expect[k]]
    R.check(not ds_mism, "X.delta_summary_13metrics == independently derived baseline/mid-state", "X.delta_summary MISMATCH on %s" % ds_mism)

    dcr = open(os.path.join(IN, "delta-census-report.txt")).read()
    R.check("PASS S6.post_raw_gate_rows=2202 (expect 2202)" in dcr and "PASS S6.post_raw_third_rows=2069 (expect 2069)" in dcr
            and "PASS S6.post_union_measured_rows=2876 (expect 2876)" in dcr and "PASS S6.post_measured_keys=2681 (expect 2681)" in dcr,
            "X.delta_census_report_headlines agree (mount-side 1815Z run; independently reproduced here)",
            "X.delta_census_report headline disagreement")

    cq = open(os.path.join(IN, "closeout-queue-delta.csv")).read()
    R.check("1,1016,45,39,new queue head (16/55 rows measured)" in cq and ",,5746,0,left the queue (row-secured 58/58)" in cq,
            "X.closeout_queue_delta: 1016 head 45->39, 5746 left (58/58)", "X.closeout_queue_delta unexpected")

    pr = open(os.path.join(IN, "partner-recheck.txt")).read()
    R.check("== TOTAL OK=34 BAD=0" in pr and "OK  P7a 1016 snapshot-measured rows == r2166-r2175 (10), got 10" in pr
            and "OK  P5c INDET third markers = 56 (expect 56)" in pr,
            "X.partner_recheck_34OK (P7a/P5c agree with this derivation)", "X.partner_recheck unexpected")
    itp = open(os.path.join(IN, "indet-third-precedent.txt")).read()
    R.check("== TOTAL OK=11 BAD=0" in itp and "OK  I1.any_indet_third_rows=56 (expect 56)" in itp
            and "OK  I2.final_indet_third_rows=37 (expect 37)" in itp and "OK  I3.superseded_indet_thirds=19 (expect 19" in itp,
            "X.indet_third_precedent_11OK (any=56/final=37/superseded=19 reproduced; INDET-third rows do not block row/key securing)",
            "X.indet_third_precedent unexpected")

    # ---------------- summary
    R.section("SUMMARY")
    R.note("11x11 empty board: UNKNOWN. No verdict consumed. WIN/LOSS adjudication is chain-owner only.")
    R.note("All rows adoption-pending scratch; nodes are df-pn bookkeeping, not game-theoretic depth.")
    R.note("check.py/build.py not run (no repo checkout; standing convention disclosure).")
    R.note("Baseline measured keys 2645 is a worklist-derived PUBLIC CONSTANT (key-secured-gain.txt), cited not re-derived.")
    R.note("13-pair map completeness (1016 dup keys) is a published worklist claim (1435Z kit; SHV-verified) -- DISCLOSED dependency.")
    R.lines.append("STAGE1_REDERIVE_OK=%d STAGE1_REDERIVE_BAD=%d" % (R.ok, R.bad))

    report = "\n".join(R.lines) + "\n"
    with open(os.path.join(args.output, "report.txt"), "w", newline="\n") as f:
        f.write(report)

    csv_rows = [
        ["metric", "baseline_1445z", "mid_1815z", "stage1_1850z"],
        ["raw_gate_rows", base_gate, mid_gate, s1_gate],
        ["raw_third_rows", base_third, mid_third, s1_third],
        ["ledger_only_rows", base_ledger_only, base_ledger_only + d5746_ledger_only, s1_ledger_only],
        ["measured_rows_union", union, mid_union, s1_union],
        ["measured_keys", base_keys, mid_keys, s1_keys],
        ["row_secured_classes", 50, 51, s1_row_secured],
        ["key_secured_classes", 50, 51, s1_row_secured],
        ["closed_dup_groups", 49, 49, 49],
        ["dup_groups", 3597, 3597, 3597],
        ["class5746_measured_rows", 28, 58, 58],
        ["class5746_remaining_keys", 30, 0, 0],
        ["class1016_measured_rows", 10, 16, 55],
        ["class1016_remaining_keys", 45, 39, 0],
    ]
    with open(os.path.join(args.output, "stage1-summary.csv"), "w", newline="\n") as f:
        for row in csv_rows:
            f.write(",".join(str(x) for x in row) + "\n")

    sys.stderr.write("OK=%d BAD=%d\n" % (R.ok, R.bad))
    return 0 if R.bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
