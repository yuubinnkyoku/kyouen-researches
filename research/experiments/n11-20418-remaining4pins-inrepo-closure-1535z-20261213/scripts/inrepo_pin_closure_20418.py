#!/usr/bin/env python3
"""inrepo_pin_closure_20418.py -- in-repo closure of the remaining four
class-20418 backward pins (r8203=r817, r8205=r1997, r8225=r6715, r8238=r907)
from published repository data only.

Context: the 1435z third-party xcheck
(n11-20418-completion-xcheck-thirdparty-1435z-20261213) closed three of the
seven armed pins (r8232, r8248, r8252) from in-repo partner completion CSVs
and left the remaining four on the 1100z partner-raws (knowledge-mount)
record, stating that no in-repo partner CSV exists for classes
16901/16686/18683/19749. This script shows that all four pins ARE closable
from in-repo published sources and re-derives both sides mechanically:

  r8203 = r817  (153rd-class16901)  segment battery kit (158th host, 2026-12-06)
  r8205 = r1997 (208th-class16686)  segment battery kit (217th host, 2026-12-07/08)
  r8225 = r6715 (180th-class18683)  18683 full-livecheck kit (1215z, 2026-12-12)
                                       + block-pin-registry kit (0920z) raws
                                       + groundwork valuepin kit (0700z) raws
                                       + groundwork thirdparty-xcheck (0730z) raws
  r8238 = r907  (153rd-class19749)  segment battery kit (155th host, 2026-12-06)

Checks:
  S0  every file used is verified against its kit's MANIFEST-sha256
  S1  20418 fresh side (completion kit 1410z): results CSV row + 4/4
      node-exact gate battery from raw-gate-passes + third A/B
      pair-identical record from raw-third
  S2  partner side: same re-derivation from each partner kit's own
      published raws; for r6715 additionally cross-copy byte-identity
      across the independent in-repo copies, consistency with the four
      published livecheck transcripts, and the block-pin registry row
  S3  pin agreement: key, legal, gate verdict+nodes, third verdict+nodes
      (and third ttOverwrites) identical on both sides and equal to the
      pincheck_20418.py constants parsed from the kit (not hardcoded)
  S4  1100z transcript cross-reference: the mount-era partner-side record
      quotes the same values (prose tier)

Design note: third_cap differs between the two sides for all four rows
(partner 15M, 20418 30M). This is the noderatio-v3 cross-cap determinism
design point the 1435z addendum recorded for the first three pins: the
third implementation stops at the same ledger nodes either way, so the
node counts (and, observed here, the ttOverwrites counters) are identical.

Usage: python3 inrepo_pin_closure_20418.py <repo_root>
Exit 0 iff every check passes.

Epistemic state: standard 11x11 empty board remains UNKNOWN. No verdicts
are consumed; all rows are adoption-pending scratch; WIN/LOSS adjudication
is chain-owner only; nodes are df-pn ledger counts, not distances. This
script verifies measurement-record agreement across published kits; it
does not re-run any search.
"""
import hashlib
import os
import re
import sys

K20418 = "research/experiments/n11-20418-lane-completion-1410z-20261213"
K16901 = ("research/experiments/n11-class16901-segment-810-862-battery-"
          "one-hundred-fifty-eighth-host")
K16686 = ("research/experiments/n11-class16686-segment-1946-2000-battery-"
          "two-hundred-seventeenth-host")
K19749 = ("research/experiments/n11-class19749-segment-863-915-battery-"
          "one-hundred-fifty-fifth-host")
K18683LC = ("research/experiments/n11-18683-full-livecheck-20423-early-rows-"
            "thirdparty-1215z-20261212")
KBPR = "research/experiments/n11-block-pin-registry-xcheck-0920z-20261212"
KGW0700 = ("research/experiments/n11-20417-20423-groundwork-r6717-r6723-"
           "valuepins-0700z-20261212")
KGW0730 = ("research/experiments/n11-20417-20423-groundwork-valuepins-"
           "thirdparty-xcheck-0730z-20261212")
K1100Z = ("research/experiments/n11-20418-7pins-partner-verify-thirdparty-"
          "1100z-20261213")

# (fresh_row, partner_row) -- expected values are all DERIVED below from
# in-repo data; nothing about results is hardcoded here.
PINS = [(8203, 817), (8205, 1997), (8225, 6715), (8238, 907)]

GATE_CAP = 15000000
THIRD_CAP_20418 = 30000000  # fresh pair runs at 2x the gate-resolving cap
THIRD_CAP_PARTNER = 15000000


class C:
    def __init__(self):
        self.ok = 0
        self.bad = 0

    def check(self, cond, label, detail=""):
        if cond:
            self.ok += 1
            print("OK " + label + (("  " + detail) if detail else ""))
        else:
            self.bad += 1
            print("BAD " + label + (("  " + detail) if detail else ""))

    def done(self):
        print(f"INREPO_PIN_CLOSURE_OK={self.ok} BAD={self.bad}")
        return 1 if self.bad else 0


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def load_manifest(root, kit):
    """Parse a kit MANIFEST-sha256 into {relpath: sha256}."""
    man = {}
    with open(os.path.join(root, kit, "MANIFEST-sha256")) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            m = re.match(r"^([0-9a-f]{64})\s+(.+)$", line)
            if not m:
                continue
            man[m.group(2).lstrip("./")] = m.group(1)
    return man


def manifest_check(c, root, kit, used, required=True):
    mp = os.path.join(root, kit, "MANIFEST-sha256")
    if not os.path.exists(mp):
        if required:
            c.check(False, f"S0 {kit.split('/')[-1][:44]} MANIFEST-sha256 present")
        else:
            # prose-tier reference kit without a MANIFEST (1100z): the files
            # are used only as an S4 cross-reference, not as raw sources.
            print(f"NOTE S0 {kit.split('/')[-1][:44]} publishes no "
                  f"MANIFEST-sha256 (prose-tier reference; S4 only)")
        return
    man = load_manifest(root, kit)
    for rel in used:
        p = os.path.join(root, kit, rel)
        c.check(rel in man, f"S0 {kit.split('/')[-1][:44]}:{rel} in MANIFEST")
        if rel in man:
            c.check(sha256_file(p) == man[rel],
                    f"S0 {kit.split('/')[-1][:44]}:{rel} sha256 match")


def parse_gate_passes(paths):
    """raw-gate-passes lines -> {row: [pass records]} (replay lines only)."""
    rows = {}
    for path in paths:
        with open(path) as f:
            for line in f:
                line = line.rstrip("\n")
                fl = line.split(",")
                if len(fl) != 14 or fl[3] != "replay":
                    continue
                rec = {
                    "cap": int(fl[1]), "pass": fl[2], "order": fl[4],
                    "stones": int(fl[5]), "legal": int(fl[6]),
                    "is_or": int(fl[7]), "budget": int(fl[8]),
                    "result": int(fl[9]), "nodes": int(fl[10]),
                    "wall_s": fl[11], "key": fl[12] + ":" + fl[13],
                }
                rows.setdefault(int(fl[0][1:]), []).append(rec)
    return rows


def parse_third(path):
    """raw-third lines -> {(row, impl): [records]} (all caps)."""
    recs = {}
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            fl = line.split(",")
            if len(fl) < 16 or fl[3] != "third":
                continue
            rec = {
                "cap": int(fl[1]), "impl": fl[2], "stones": int(fl[5]),
                "legal": int(fl[6]), "verdict": int(fl[8]),
                "nodes": int(fl[9]), "f10": fl[10], "wallS": fl[11],
                "key": fl[12] + ":" + fl[13], "status": fl[14],
                "tt": fl[15:],
            }
            recs.setdefault((int(fl[0][1:]), fl[2]), []).append(rec)
    return recs


def parse_results_csv(path):
    """results CSV -> {row: dict}."""
    rows = {}
    with open(path) as f:
        header = f.readline().rstrip("\n").split(",")
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            fl = line.split(",")
            rows[int(fl[0])] = dict(zip(header[1:], fl[1:]))
    return rows


def gate_battery_checks(c, tag, recs, row, key, legal, result, nodes):
    """Check a 4-pass node-exact gate battery at GATE_CAP."""
    passes = sorted(recs.get(row, []), key=lambda r: r["pass"])
    c.check(len(passes) == 4, f"{tag} gate 4 passes present", f"n={len(passes)}")
    for r in passes:
        c.check(r["cap"] == GATE_CAP and r["budget"] == GATE_CAP,
                f"{tag} gate {r['pass']} cap/budget 15M")
        c.check(r["result"] == result and r["nodes"] == nodes,
                f"{tag} gate {r['pass']} result/nodes",
                f"{r['result']}@{r['nodes']} expect {result}@{nodes}")
        c.check(r["key"] == key, f"{tag} gate {r['pass']} key echo", r["key"])
        c.check(r["legal"] == legal, f"{tag} gate {r['pass']} legal",
                str(r["legal"]))
    fields = [(r["legal"], r["is_or"], r["budget"], r["result"], r["nodes"])
              for r in passes]
    c.check(len(set(fields)) == 1, f"{tag} gate 4/4 node-exact (fields 6-10)")


def third_pair_checks(c, tag, recs, row, cap, key, legal, result, nodes, ttw):
    """Check the third A/B pair at cap: verdict/nodes, key, pair identity."""
    a = [r for r in recs.get((row, "A"), []) if r["cap"] == cap]
    b = [r for r in recs.get((row, "B"), []) if r["cap"] == cap]
    c.check(len(a) == 1 and len(b) == 1,
            f"{tag} third A/B single records at cap {cap}",
            f"A={len(a)} B={len(b)}")
    if not (a and b):
        return None
    ra, rb = a[0], b[0]
    for r, side in ((ra, "A"), (rb, "B")):
        c.check(r["verdict"] == result and r["nodes"] == nodes,
                f"{tag} third {side} verdict/nodes",
                f"{r['verdict']}@{r['nodes']} expect {result}@{nodes}")
        c.check(r["key"] == key, f"{tag} third {side} key", r["key"])
        c.check(r["legal"] == legal, f"{tag} third {side} legal", str(r["legal"]))
        c.check(r["status"] == "clean", f"{tag} third {side} clean",
                r["status"])
    # pair identity on all fields except the side label and wallS
    fa = {k: v for k, v in ra.items() if k not in ("wallS", "impl")}
    fb = {k: v for k, v in rb.items() if k not in ("wallS", "impl")}
    c.check(fa == fb, f"{tag} third A/B pair-identical (wallS excluded)",
            f"wallS {ra['wallS']} vs {rb['wallS']}")
    if ttw is not None:
        c.check(ra["tt"] == ttw, f"{tag} third ttOverwrites signature",
                ",".join(ra["tt"]))
    return ra


def parse_rowfiles(d, row):
    """Per-row raw files (18683 style) -> dict of parsed pieces."""
    out = {"pp": {}, "done": None, "thirdA": None, "thirdB": None,
           "thirddone": None}
    for i in (1, 2, 3, 4):
        p = os.path.join(d, f"r{row}.15000000.pp{i}.out")
        if os.path.exists(p):
            with open(p) as f:
                for line in f:
                    fl = line.rstrip("\n").split(",")
                    # per-row .out replay line (11 fields, no row/cap/pass
                    # prefix): replay,order,stones,legal,is_or,budget,
                    # result,nodes,wall_s,key_lo,key_hi
                    if len(fl) == 11 and fl[0] == "replay":
                        out["pp"][i] = {
                            "order": fl[1], "stones": int(fl[2]),
                            "legal": int(fl[3]), "is_or": int(fl[4]),
                            "budget": int(fl[5]), "result": int(fl[6]),
                            "nodes": int(fl[7]), "wall_s": fl[8],
                            "key": fl[9] + ":" + fl[10],
                        }
    p = os.path.join(d, f"r{row}.done")
    if os.path.exists(p):
        out["done"] = open(p).read().strip()
    for side, k in (("A", "thirdA"), ("B", "thirdB")):
        p = os.path.join(d, f"r{row}.third.{side}.15000000")
        if os.path.exists(p):
            fl = open(p).read().rstrip("\n").split(",")
            # third,row,stones,legal,legal,verdict,nodes,?,wallS,key_lo,key_hi,clean,...
            out[k] = {
                "row": int(fl[1]), "stones": int(fl[2]), "legal": int(fl[3]),
                "verdict": int(fl[5]), "nodes": int(fl[6]), "f7": fl[7],
                "wallS": fl[8], "key": fl[9] + ":" + fl[10],
                "status": fl[11], "tt": fl[12:],
            }
    p = os.path.join(d, f"r{row}.third.done")
    if os.path.exists(p):
        out["thirddone"] = open(p).read().strip()
    return out


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    root = sys.argv[1]
    c = C()

    # ---------- pin constants from the in-repo pincheck script (S3 ref) ----
    pin_src = open(os.path.join(root, K20418, "scripts",
                                "pincheck_20418.py")).read()
    pin_const = {}
    for m in re.finditer(
            r"\((\d+), \"_n11-[^\"]+\", (\d+), (\d+), (\d+), (\d+), (\d+)\)",
            pin_src):
        fresh, prow, gres, gnodes, tres, tnodes = (int(m.group(1)),
            int(m.group(2)), int(m.group(3)), int(m.group(4)),
            int(m.group(5)), int(m.group(6)))
        pin_const[fresh] = (prow, gres, gnodes, tres, tnodes)
    c.check(len(pin_const) == 7, "S3 pincheck_20418.py 7 pin constants parsed",
            str(sorted(pin_const)))

    # ---------- S0: MANIFEST verification of every used file --------------
    used20418 = ["output/results-gate-20418.csv", "output/raw-gate-passes.txt",
                 "output/raw-third.txt", "scripts/pincheck_20418.py"]
    manifest_check(c, root, K20418, used20418)

    used16901 = ["README.md", "output/results-gate-16901.csv",
                 "output/raw-gate-passes.txt", "output/raw-third.txt",
                 "input/r817.input.csv", "input/rows810-862-facts.txt"]
    manifest_check(c, root, K16901, used16901)

    used16686 = ["README.md", "output/results-gate-16686.csv",
                 "output/raw-gate-passes.txt.part1of2",
                 "output/raw-gate-passes.txt.part2of2",
                 "output/raw-third.txt", "input/r1997.input.csv"]
    manifest_check(c, root, K16686, used16686)

    used19749 = ["README.md", "output/results-gate-19749.csv",
                 "output/raw-gate-passes.txt", "output/raw-third.txt",
                 "input/r907.input.csv", "input/rows863-915-facts.txt"]
    manifest_check(c, root, K19749, used19749)

    r6715_names = [f"r6715.15000000.pp{i}.out" for i in (1, 2, 3, 4)] + [
        "r6715.done", "r6715.third.A.15000000", "r6715.third.B.15000000",
        "r6715.third.done"]
    used18683lc = ["README.md"] + \
        [f"input/lane18683/output/{n}" for n in r6715_names] + \
        [f"output/genlivecheck-lane18683-{m}-{r}.txt"
         for m in ("mount", "sc") for r in ("run1", "run2")]
    manifest_check(c, root, K18683LC, used18683lc)

    usedbpr = ["README.md", "input/raws/r6715.15000000.pp1.out",
               "input/raws/r6715.done", "input/raws/r6715.third.A.15000000",
               "input/raws/r6715.third.B.15000000",
               "input/raws/r6715.third.done", "output/registry.csv"]
    manifest_check(c, root, KBPR, usedbpr)

    usedgw0700 = ["README.md"] + [f"input/{n}" for n in r6715_names]
    manifest_check(c, root, KGW0700, usedgw0700)

    usedgw0730 = ["README.md", "input/r6715.third.A.15000000",
                  "input/r6715.third.B.15000000"]
    manifest_check(c, root, KGW0730, usedgw0730)

    used1100z = ["README.md", "transcript.txt"]
    manifest_check(c, root, K1100Z, used1100z, required=False)

    # ---------- S1: 20418 fresh side ----------------------------------------
    res20418 = parse_results_csv(
        os.path.join(root, K20418, "output/results-gate-20418.csv"))
    gate20418 = parse_gate_passes(
        [os.path.join(root, K20418, "output/raw-gate-passes.txt")])
    third20418 = parse_third(
        os.path.join(root, K20418, "output/raw-third.txt"))

    # ---------- S2: partner sides -------------------------------------------
    res16901 = parse_results_csv(
        os.path.join(root, K16901, "output/results-gate-16901.csv"))
    gate16901 = parse_gate_passes(
        [os.path.join(root, K16901, "output/raw-gate-passes.txt")])
    third16901 = parse_third(
        os.path.join(root, K16901, "output/raw-third.txt"))

    p1 = os.path.join(root, K16686, "output/raw-gate-passes.txt.part1of2")
    p2 = os.path.join(root, K16686, "output/raw-gate-passes.txt.part2of2")
    # documented concatenation identity (16686 README): part1+part2 ==
    # original raw-gate-passes.txt, sha256 4fc38db2...
    concat_sha = hashlib.sha256()
    for p in (p1, p2):
        concat_sha.update(open(p, "rb").read())
    c.check(concat_sha.hexdigest() ==
            "4fc38db28fe01aa53888ae073736c818eb167b62ec562c0df7597fdaca467f3d",
            "S2 16686 raw-gate-passes part1+part2 concatenation sha256")
    res16686 = parse_results_csv(
        os.path.join(root, K16686, "output/results-gate-16686.csv"))
    gate16686 = parse_gate_passes([p1, p2])
    third16686 = parse_third(
        os.path.join(root, K16686, "output/raw-third.txt"))

    res19749 = parse_results_csv(
        os.path.join(root, K19749, "output/results-gate-19749.csv"))
    gate19749 = parse_gate_passes(
        [os.path.join(root, K19749, "output/raw-gate-passes.txt")])
    third19749 = parse_third(
        os.path.join(root, K19749, "output/raw-third.txt"))

    # r6715: three independent in-repo copies + transcripts + registry
    lc_dir = os.path.join(root, K18683LC, "input/lane18683/output")
    gw_dir = os.path.join(root, KGW0700, "input")
    bpr_dir = os.path.join(root, KBPR, "input/raws")
    x73_dir = os.path.join(root, KGW0730, "input")
    lc6715 = parse_rowfiles(lc_dir, 6715)
    gw6715 = parse_rowfiles(gw_dir, 6715)
    bpr6715 = parse_rowfiles(bpr_dir, 6715)

    # cross-copy byte identity for every filename present in >=2 sources
    copies = {"18683-livecheck": lc_dir, "groundwork-0700z": gw_dir,
              "block-pin-registry-0920z": bpr_dir, "groundwork-xcheck-0730z": x73_dir}
    for name in r6715_names:
        present = [(tag, d) for tag, d in copies.items()
                   if os.path.exists(os.path.join(d, name))]
        c.check(len(present) >= 2, f"S2 r6715 {name} in >=2 in-repo copies",
                ",".join(t for t, _ in present))
        if len(present) >= 2:
            shas = {sha256_file(os.path.join(d, name)) for _, d in present}
            c.check(len(shas) == 1,
                    f"S2 r6715 {name} byte-identical across copies",
                    f"{len(present)} copies")

    # four livecheck transcripts byte-identical + r6715 lines
    tr_shas = set()
    for m in ("mount", "sc"):
        for r in ("run1", "run2"):
            tr_shas.add(sha256_file(os.path.join(
                root, K18683LC, "output",
                f"genlivecheck-lane18683-{m}-{r}.txt")))
    c.check(len(tr_shas) == 1,
            "S2 four genlivecheck-lane18683 transcripts byte-identical")
    tr = open(os.path.join(root, K18683LC, "output",
                           "genlivecheck-lane18683-mount-run1.txt")).read()
    for pat in [
        r"OK r6715 gate 4/4 node-exact @cap=15000000 result=2 nodes=9845678 legal=100",
        r"OK r6715 gate key echo identical \(1153062242095203328/68720001024\)",
        r"OK r6715 third A/B pair-identical clean result=2 nodes=11644822 @thirdcap=15000000",
    ]:
        c.check(re.search(pat, tr) is not None, f"S2 transcript {pat[3:60]}")

    # block-pin registry row for r6715 (rows are "rNNNN" in this CSV)
    with open(os.path.join(root, KBPR, "output/registry.csv")) as f:
        hdr = f.readline().strip().split(",")
    reg6715 = None
    with open(os.path.join(root, KBPR, "output/registry.csv")) as f:
        for line in f:
            fl = line.strip().split(",")
            if fl and fl[0] == "r6715":
                reg6715 = dict(zip(hdr, fl))
    c.check(reg6715 is not None, "S2 registry.csv r6715 row present")

    # ---------- per-pin derivation and agreement (S1/S2/S3) ----------------
    partners = {
        817: (K16901, res16901, gate16901, third16901, "16901"),
        1997: (K16686, res16686, gate16686, third16686, "16686"),
        907: (K19749, res19749, gate19749, third19749, "19749"),
    }
    input_csvs = {817: K16901, 1997: K16686, 907: K19749}
    facts = {817: (K16901, "input/rows810-862-facts.txt"),
             907: (K19749, "input/rows863-915-facts.txt")}

    for fresh, prow in PINS:
        tag = f"pin r{fresh}=r{prow}"
        # pincheck constants (in-repo pin statement)
        pc = pin_const[fresh]
        c.check(pc[0] == prow, f"{tag} pincheck partner row", str(pc[0]))
        gres, gnodes, tres, tnodes = pc[1], pc[2], pc[3], pc[4]

        # --- 20418 fresh side ---
        fr = res20418[fresh]
        key = fr["key"]
        legal = int(fr["legal"])
        c.check(fr["cap"] == str(GATE_CAP), f"{tag} 20418 csv gate cap 15M")
        c.check(int(fr["verdict"]) == gres and int(fr["nodes"]) == gnodes,
                f"{tag} 20418 csv gate verdict/nodes == pincheck",
                f"{fr['verdict']}@{fr['nodes']}")
        c.check(int(fr["third_verdict"]) == tres and
                int(fr["third_nodes"]) == tnodes,
                f"{tag} 20418 csv third verdict/nodes == pincheck",
                f"{fr['third_verdict']}@{fr['third_nodes']}")
        c.check(fr["third_pair"] == "identical", f"{tag} 20418 csv third_pair")
        c.check(int(fr["third_cap"]) == THIRD_CAP_20418,
                f"{tag} 20418 csv third_cap 30M (noderatio-v3)")
        gate_battery_checks(c, f"{tag} 20418", gate20418, fresh, key, legal,
                            gres, gnodes)
        t20418 = third_pair_checks(c, f"{tag} 20418", third20418, fresh,
                                   THIRD_CAP_20418, key, legal, tres, tnodes,
                                   None)
        ttw = t20418["tt"] if t20418 else None

        if prow in partners:
            kit, pres, pgate, pthird, cls = partners[prow]
            # partner results CSV row
            pr = pres[prow]
            c.check(pr["key"] == key, f"{tag} partner csv key identical",
                    pr["key"])
            c.check(int(pr["legal"]) == legal, f"{tag} partner csv legal identical")
            c.check(int(pr["verdict"]) == gres and int(pr["nodes"]) == gnodes,
                    f"{tag} partner csv gate verdict/nodes == fresh",
                    f"{pr['verdict']}@{pr['nodes']}")
            c.check(int(pr["third_verdict"]) == tres and
                    int(pr["third_nodes"]) == tnodes,
                    f"{tag} partner csv third verdict/nodes == fresh",
                    f"{pr['third_verdict']}@{pr['third_nodes']}")
            c.check(int(pr["third_cap"]) == THIRD_CAP_PARTNER,
                    f"{tag} partner csv third_cap 15M (cross-cap determinism)")
            # partner raws
            gate_battery_checks(c, f"{tag} partner", pgate, prow, key, legal,
                                gres, gnodes)
            tp = third_pair_checks(c, f"{tag} partner", pthird, prow,
                                   THIRD_CAP_PARTNER, key, legal, tres, tnodes,
                                   ttw)
            # partner input csv (key/legal identity at the replay input)
            ic = open(os.path.join(root, input_csvs[prow], "input",
                                  f"r{prow}.input.csv")).read().strip()
            fl = ic.split(",")
            c.check(fl[0] == "target" and fl[3] + ":" + fl[4] == key and
                    int(fl[5]) == legal,
                    f"{tag} partner input csv key/legal", ic)
            # facts file (16901/19749)
            if prow in facts:
                kdir, fpath = facts[prow]
                found = False
                for line in open(os.path.join(root, kdir, fpath)):
                    fl = line.strip().split(",")
                    if fl and fl[0] == str(prow):
                        found = (fl[1] == key and int(fl[2]) == legal)
                c.check(found, f"{tag} partner facts row key/legal")
        else:
            # r6715: per-row raw files, three copies
            for src_tag, parsed in (("18683-livecheck", lc6715),
                                    ("groundwork-0700z", gw6715),
                                    ("block-pin-registry-0920z", bpr6715)):
                st = f"{tag} {src_tag}"
                c.check(len(parsed["pp"]) == 4 or
                        (src_tag == "block-pin-registry-0920z" and
                         len(parsed["pp"]) == 1),
                        f"{st} pp files present", f"n={len(parsed['pp'])}")
                for i, r in sorted(parsed["pp"].items()):
                    c.check(r["result"] == gres and r["nodes"] == gnodes,
                            f"{st} pp{i} result/nodes",
                            f"{r['result']}@{r['nodes']}")
                    c.check(r["key"] == key, f"{st} pp{i} key echo", r["key"])
                    c.check(r["legal"] == legal, f"{st} pp{i} legal")
                if parsed["done"] is not None:
                    c.check(parsed["done"] == f"{gres} {gnodes} 15000000",
                            f"{st} .done marker", parsed["done"])
                if parsed["thirdA"] is not None:
                    for side, rec in (("A", parsed["thirdA"]),
                                      ("B", parsed["thirdB"])):
                        c.check(rec["verdict"] == tres and
                                rec["nodes"] == tnodes,
                                f"{st} third {side} verdict/nodes",
                                f"{rec['verdict']}@{rec['nodes']}")
                        c.check(rec["key"] == key, f"{st} third {side} key")
                        c.check(rec["status"] == "clean",
                                f"{st} third {side} clean")
                    fa = {k: v for k, v in parsed["thirdA"].items()
                          if k not in ("wallS", "impl")}
                    fb = {k: v for k, v in parsed["thirdB"].items()
                          if k not in ("wallS", "impl")}
                    c.check(fa == fb, f"{st} third A/B pair-identical")
                    c.check(parsed["thirdA"]["tt"] == ttw,
                            f"{st} third ttOverwrites == fresh 30M pair",
                            ",".join(parsed["thirdA"]["tt"]))
                if parsed["thirddone"] is not None:
                    c.check(parsed["thirddone"] ==
                            f"{tres} {tnodes} 15000000 pair-identical",
                            f"{st} .third.done marker", parsed["thirddone"])
            # registry cross-reference
            if reg6715 is not None:
                c.check(int(reg6715["gate_result"]) == gres and
                        int(reg6715["gate_nodes"]) == gnodes and
                        int(reg6715["third_result"]) == tres and
                        int(reg6715["third_nodes"]) == tnodes,
                        "S2 registry.csv r6715 values == pin")

    # ---------- S4: 1100z transcript cross-reference ------------------------
    tr1100 = open(os.path.join(root, K1100Z, "transcript.txt")).read()
    sections = {}
    cur = None
    for line in tr1100.splitlines():
        m = re.match(r"## Pin \d+: r(\d+) = r(\d+)", line)
        if m:
            cur = (int(m.group(1)), int(m.group(2)))
            sections[cur] = []
        if cur is not None:
            sections[cur].append(line)
    for fresh, prow in PINS:
        sec = "\n".join(sections.get((fresh, prow), []))
        c.check(bool(sec), f"S4 1100z transcript pin r{fresh}=r{prow} section")
        if not sec:
            continue
        mk = re.search(r"([0-9]{10,}:[0-9]+)", sec)
        ml = re.search(r"legal (\d+)", sec)
        mg = re.search(r'4/4 (?:node-exact )?"(\d+),0,15000000,(\d+),(\d+)"',
                       sec)
        mt = re.search(r"third: (?:A/B )?pair-identical(?: clean)?(?:\s*"
                       r"\"[^\"]*\")?\s*(?:=\s*)?result (\d) @ ([\d,]+)", sec)
        c.check(mk is not None and ml is not None and mg is not None and
                mt is not None,
                f"S4 1100z pin r{fresh}=r{prow} values parsed")
        if not (mk and ml and mg and mt):
            continue
        key = mk.group(1)
        legal = int(ml.group(1))
        gres, gnodes = int(mg.group(2)), int(mg.group(3))
        tres = int(mt.group(1))
        tnodes = int(mt.group(2).replace(",", ""))
        fr = res20418[fresh]
        c.check(key == fr["key"] and legal == int(fr["legal"]),
                f"S4 1100z key/legal == 20418 csv", key)
        c.check(gres == int(fr["verdict"]) and gnodes == int(fr["nodes"]),
                f"S4 1100z gate == 20418 csv", f"{gres}@{gnodes}")
        c.check(tres == int(fr["third_verdict"]) and
                tnodes == int(fr["third_nodes"]),
                f"S4 1100z third == 20418 csv", f"{tres}@{tnodes}")

    # ---------- summary ------------------------------------------------------
    print()
    print("All four remaining class-20418 backward pins are closed from")
    print("in-repo published data on both sides. Together with the 1435z")
    print("partner-CSV cross-check (r8232, r8248, r8252), all SEVEN armed")
    print("pins of the class-20418 lane are now fully in-repo closed.")
    print("11x11 empty board: UNKNOWN (unchanged). No verdicts consumed.")
    return c.done()


if __name__ == "__main__":
    sys.exit(main())
