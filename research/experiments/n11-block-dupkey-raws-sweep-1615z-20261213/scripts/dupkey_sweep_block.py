#!/usr/bin/env python3
"""dupkey_sweep_block.py -- fleet-wide duplicate-key agreement sweep for the
18683/19299/20417/20423/20418/16686/16901/19749 block, re-deriving BOTH sides
of all 22 registered C5 pairs from published in-repo raws only.

The block-pin-registry xcheck (0920z, 2026-12-12) verified its 22 C5 pairs
against a mix of raw and prose-tier values. Since then, every row involved
has become raw-grounded in the repo:

  18683-side rows 6675/6677/6706/6715   18683 full-livecheck kit (1215z)
                                          input/lane18683/output per-row raws
  6701                                 19299 groundwork r6701 valuepin (0630z)
  6717/6723                            0800z newrows kit input/partners
                                          (+ GW0700 kit + block-pin-registry
                                          kit as independent copies)
  19299 rows (6791..6838)              19299 lane completion kit (0758z)
                                          consolidated raws
  20417 rows (6849..6896)              20417 lane completion kit (0815z)
                                          consolidated raws
  20423 rows 6907/6909                 18683 full-livecheck kit (1215z)
                                          input/lane20423/output per-row raws
  6927                                 0800z newrows kit input/lane20423
  6936/6942/6951/6952                 20423 completion xcheck kit (0800z)
                                          input/lane20423-new per-row raws
  16686/16901/19749 segment rows      segment battery kits (2026-12-06..08)
                                          consolidated raws
  20418 rows (8225..8252)              20418 lane completion kit (1410z)

This script re-derives, for every one of the 22 pairs, on BOTH sides:
  - the position key (key_lo:key_hi) and legal-move count from raw replay
    lines / third records
  - the 4-pass node-exact gate battery at cap 15M (pp1..pp4 or consolidated
    replay records)
  - the third A/B pair at the kit-recorded cap: verdict, nodes, clean status,
    pair identity, and the ttOverwrites signature
and then checks cross-side agreement, cross-references the block-pin
registry (0920z), each kit's results CSV, and the pincheck_20423 /
pincheck_20418 constants, and verifies byte-identity of the per-row raws
that exist in multiple independent in-repo copies.

Repo-side findings recorded by this sweep (verified against the GitHub
tree listing of main df9f3698 on 2026-12-13, re-checkable on any clone):
  FINDING-1  the 20423 lane completion kit (1000z) MANIFEST-sha256 lists
             output/raw-gate-passes.txt and input/lane-output-gather-20423.txt,
             but neither file exists in the repository (publication gap).
             This sweep does not use them: 20423-side gate batteries are
             re-derived from the per-row raws named above, and the kit's own
             results CSV + raw-third are used only as cross-references.
  FINDING-2  the 20423 completion xcheck kit (0800z) MANIFEST-sha256 entry
             for README.md (aae38db4...) does not match the published file
             (2851bcf8..., 5345 bytes = the size in the repo tree listing).
             Stale manifest entry; cosmetic; README not used as evidence.

Checks:
  S0  every used file verified against its kit MANIFEST-sha256
  S1  per-row derivation from primary raws (gate battery 4/4 node-exact,
      third A/B pair-identical clean)
  S2  pair agreement: key, legal, gate result+nodes, third verdict+nodes,
      tt signature; third caps recorded (cross-cap pairs NOTEd under the
      noderatio-v3 cross-cap determinism observation)
  S3  block-pin-registry (0920z) registry.csv cross-reference
  S4  kit results-CSV cross-reference (all 8 kits)
  S5  pincheck_20423.py / pincheck_20418.py constants cross-reference
  S6  cross-copy byte-identity for per-row raws published in >=2 kits
      (6715: 3 copies, 6717/6723: 3 copies, 6701: 2 copies) and
      value-agreement of the 0800z partners copies of 1994/1995/835/842/
      912/914 with their segment-kit consolidated derivations

Usage: python3 dupkey_sweep_block.py <mirror_root>
Exit 0 iff every OK/BAD check passes (NOTEs do not fail).

Epistemic state: standard 11x11 empty board remains UNKNOWN. No verdicts
are consumed; all rows are adoption-pending scratch battery values; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. This script verifies measurement-record agreement across
published kits; it does not re-run any search.
"""
import hashlib
import os
import re
import sys

K19299 = "research/experiments/n11-19299-lane-completion-0758z-20261213"
K20417 = "research/experiments/n11-20417-lane-completion-0815z-20261213"
K20423 = "research/experiments/n11-20423-lane-completion-1000z-20261213"
K20418 = "research/experiments/n11-20418-lane-completion-1410z-20261213"
K16686 = ("research/experiments/n11-class16686-segment-1946-2000-battery-"
          "two-hundred-seventeenth-host")
K16901 = ("research/experiments/n11-class16901-segment-810-862-battery-"
          "one-hundred-fifty-eighth-host")
K19749 = ("research/experiments/n11-class19749-segment-863-915-battery-"
          "one-hundred-fifty-fifth-host")
KLC = ("research/experiments/n11-18683-full-livecheck-20423-early-rows-"
       "thirdparty-1215z-20261212")
KGW0700 = ("research/experiments/n11-20417-20423-groundwork-r6717-r6723-"
           "valuepins-0700z-20261212")
K0630Z = "research/experiments/n11-19299-groundwork-r6701-valuepin-0630z-20261212"
KBPR = "research/experiments/n11-block-pin-registry-xcheck-0920z-20261212"
K0800NEW = ("research/experiments/n11-20417-completion-xcheck-20423-newrows-"
            "thirdparty-0800z-20261213")
K0800XC = ("research/experiments/n11-20423-completion-xcheck-thirdparty-"
           "0800z-20261213")

GATE_CAP = 15000000

# The 22 registered C5 pairs (block-pin-registry 0920z run1.txt).
PAIRS = [
    (1964, 6675), (1973, 6791), (1994, 6909), (1995, 6851),
    (6677, 860), (6701, 6810), (6706, 888), (6715, 8225),
    (6717, 6927), (6723, 6869), (6793, 862), (6822, 894),
    (6832, 8232), (6837, 6936), (6838, 6876), (6849, 842),
    (6884, 912), (6894, 8248), (6896, 6951), (6907, 835),
    (6942, 914), (6952, 8252),
]

# row -> (kind, kit, subdir, csv_name); kind: "perrow" or "cons"
PRIMARY = {
    6675: ("perrow", KLC, "input/lane18683/output", None),
    6677: ("perrow", KLC, "input/lane18683/output", None),
    6706: ("perrow", KLC, "input/lane18683/output", None),
    6715: ("perrow", KLC, "input/lane18683/output", None),
    6701: ("perrow", K0630Z, "input", None),
    6717: ("perrow", K0800NEW, "input/partners", None),
    6723: ("perrow", K0800NEW, "input/partners", None),
    6907: ("perrow", KLC, "input/lane20423/output", None),
    6909: ("perrow", KLC, "input/lane20423/output", None),
    6927: ("perrow", K0800NEW, "input/lane20423", None),
    6936: ("perrow", K0800XC, "input/lane20423-new", None),
    6942: ("perrow", K0800XC, "input/lane20423-new", None),
    6951: ("perrow", K0800XC, "input/lane20423-new", None),
    6952: ("perrow", K0800XC, "input/lane20423-new", None),
    6791: ("cons", K19299, "output", "results-gate-19299.csv"),
    6793: ("cons", K19299, "output", "results-gate-19299.csv"),
    6810: ("cons", K19299, "output", "results-gate-19299.csv"),
    6822: ("cons", K19299, "output", "results-gate-19299.csv"),
    6832: ("cons", K19299, "output", "results-gate-19299.csv"),
    6837: ("cons", K19299, "output", "results-gate-19299.csv"),
    6838: ("cons", K19299, "output", "results-gate-19299.csv"),
    6849: ("cons", K20417, "output", "results-gate-20417.csv"),
    6851: ("cons", K20417, "output", "results-gate-20417.csv"),
    6869: ("cons", K20417, "output", "results-gate-20417.csv"),
    6876: ("cons", K20417, "output", "results-gate-20417.csv"),
    6884: ("cons", K20417, "output", "results-gate-20417.csv"),
    6894: ("cons", K20417, "output", "results-gate-20417.csv"),
    6896: ("cons", K20417, "output", "results-gate-20417.csv"),
    1964: ("cons", K16686, "output", "results-gate-16686.csv"),
    1973: ("cons", K16686, "output", "results-gate-16686.csv"),
    1994: ("cons", K16686, "output", "results-gate-16686.csv"),
    1995: ("cons", K16686, "output", "results-gate-16686.csv"),
    835: ("cons", K16901, "output", "results-gate-16901.csv"),
    842: ("cons", K16901, "output", "results-gate-16901.csv"),
    860: ("cons", K16901, "output", "results-gate-16901.csv"),
    862: ("cons", K16901, "output", "results-gate-16901.csv"),
    888: ("cons", K19749, "output", "results-gate-19749.csv"),
    894: ("cons", K19749, "output", "results-gate-19749.csv"),
    912: ("cons", K19749, "output", "results-gate-19749.csv"),
    914: ("cons", K19749, "output", "results-gate-19749.csv"),
    8225: ("cons", K20418, "output", "results-gate-20418.csv"),
    8232: ("cons", K20418, "output", "results-gate-20418.csv"),
    8248: ("cons", K20418, "output", "results-gate-20418.csv"),
    8252: ("cons", K20418, "output", "results-gate-20418.csv"),
}

# cross-copy per-row sets: row -> [(kit, subdir), ...] (primary included)
CROSS_COPIES = {
    6715: [(KLC, "input/lane18683/output"), (KGW0700, "input"),
           (KBPR, "input/raws")],
    6717: [(K0800NEW, "input/partners"), (KGW0700, "input"),
           (KBPR, "input/raws")],
    6723: [(K0800NEW, "input/partners"), (KGW0700, "input"),
           (KBPR, "input/raws")],
    6701: [(K0630Z, "input"), (KBPR, "input/raws")],
}

# 0800z partners copies checked at value level against consolidated primary
PARTNER_VALUE_ROWS = [1994, 1995, 835, 842, 912, 914]

ROWFILES = lambda row: (
    [f"r{row}.15000000.pp{i}.out" for i in (1, 2, 3, 4)] +
    [f"r{row}.done", f"r{row}.third.A.15000000", f"r{row}.third.B.15000000",
     f"r{row}.third.done"])


class C:
    def __init__(self):
        self.ok = 0
        self.bad = 0

    def check(self, cond, label, detail=""):
        if cond:
            self.ok += 1
            print("OK   " + label + (("  " + detail) if detail else ""))
        else:
            self.bad += 1
            print("BAD  " + label + (("  " + detail) if detail else ""))

    def note(self, label, detail=""):
        print("NOTE " + label + (("  " + detail) if detail else ""))

    def done(self):
        print(f"DUPKEY_SWEEP_OK={self.ok} BAD={self.bad}")
        return 1 if self.bad else 0


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def load_manifest(root, kit):
    man = {}
    with open(os.path.join(root, kit, "MANIFEST-sha256")) as f:
        for line in f:
            m = re.match(r"^([0-9a-f]{64})\s+(.+)$", line.rstrip("\n"))
            if m:
                man[m.group(2).lstrip("./")] = m.group(1)
    return man


def manifest_check(c, root, kit, used):
    man = load_manifest(root, kit)
    tag = kit.split("/")[-1][:44]
    for rel in used:
        p = os.path.join(root, kit, rel)
        c.check(rel in man, f"S0 {tag}:{rel} in MANIFEST")
        if rel in man and os.path.exists(p):
            c.check(sha256_file(p) == man[rel],
                    f"S0 {tag}:{rel} sha256 match")


def parse_gate_passes(paths):
    rows = {}
    for path in paths:
        with open(path) as f:
            for line in f:
                fl = line.rstrip("\n").split(",")
                if len(fl) != 14 or fl[3] != "replay":
                    continue
                rec = {"cap": int(fl[1]), "pass": fl[2], "order": fl[4],
                       "stones": int(fl[5]), "legal": int(fl[6]),
                       "is_or": int(fl[7]), "budget": int(fl[8]),
                       "result": int(fl[9]), "nodes": int(fl[10]),
                       "wall_s": fl[11], "key": fl[12] + ":" + fl[13]}
                rows.setdefault(int(fl[0][1:]), []).append(rec)
    return rows


def parse_third(path):
    recs = {}
    with open(path) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) < 16 or fl[3] != "third":
                continue
            rec = {"cap": int(fl[1]), "impl": fl[2], "stones": int(fl[5]),
                   "legal": int(fl[6]), "verdict": int(fl[8]),
                   "nodes": int(fl[9]), "f10": fl[10], "wallS": fl[11],
                   "key": fl[12] + ":" + fl[13], "status": fl[14],
                   "tt": fl[15:]}
            recs.setdefault((int(fl[0][1:]), fl[2]), []).append(rec)
    return recs


def parse_results_csv(path):
    rows = {}
    with open(path) as f:
        header = f.readline().rstrip("\n").split(",")
        for line in f:
            if not line.strip():
                continue
            fl = line.rstrip("\n").split(",")
            rows[int(fl[0])] = dict(zip(header[1:], fl[1:]))
    return rows


def parse_rowfiles(d, row):
    out = {"pp": {}, "done": None, "thirdA": None, "thirdB": None,
           "thirddone": None}
    for i in (1, 2, 3, 4):
        p = os.path.join(d, f"r{row}.15000000.pp{i}.out")
        if os.path.exists(p):
            with open(p) as f:
                for line in f:
                    fl = line.rstrip("\n").split(",")
                    if len(fl) == 11 and fl[0] == "replay":
                        out["pp"][i] = {
                            "order": fl[1], "stones": int(fl[2]),
                            "legal": int(fl[3]), "is_or": int(fl[4]),
                            "budget": int(fl[5]), "result": int(fl[6]),
                            "nodes": int(fl[7]), "wall_s": fl[8],
                            "key": fl[9] + ":" + fl[10]}
    p = os.path.join(d, f"r{row}.done")
    if os.path.exists(p):
        out["done"] = open(p).read().split()
    for side, k in (("A", "thirdA"), ("B", "thirdB")):
        p = os.path.join(d, f"r{row}.third.{side}.15000000")
        if os.path.exists(p):
            fl = open(p).read().rstrip("\n").split(",")
            out[k] = {"row": int(fl[1]), "stones": int(fl[2]),
                      "legal": int(fl[3]), "verdict": int(fl[5]),
                      "nodes": int(fl[6]), "f7": fl[7], "wallS": fl[8],
                      "key": fl[9] + ":" + fl[10], "status": fl[11],
                      "tt": fl[12:]}
    p = os.path.join(d, f"r{row}.third.done")
    if os.path.exists(p):
        out["thirddone"] = open(p).read().split()
    return out


def derive_perrow(c, tag, d, row):
    """Derive the standard record from per-row files."""
    rf = parse_rowfiles(d, row)
    rec = {}
    c.check(len(rf["pp"]) == 4, f"{tag} gate pp1-4 present",
            f"n={len(rf['pp'])}")
    if len(rf["pp"]) == 4:
        fields = [(r["legal"], r["is_or"], r["budget"], r["result"],
                   r["nodes"]) for r in rf["pp"].values()]
        keys = {r["key"] for r in rf["pp"].values()}
        c.check(len(set(fields)) == 1, f"{tag} gate 4/4 node-exact")
        c.check(len(keys) == 1, f"{tag} gate key echo uniform")
        r0 = rf["pp"][1]
        c.check(r0["budget"] == GATE_CAP, f"{tag} gate budget 15M")
        rec["key"] = r0["key"]
        rec["legal"] = r0["legal"]
        rec["gate"] = (r0["result"], r0["nodes"])
        if rf["done"]:
            c.check([str(r0["result"]), str(r0["nodes"]),
                     str(r0["budget"])] == rf["done"],
                    f"{tag} gate .done == pp replay",
                    " ".join(rf["done"]))
    a, b = rf["thirdA"], rf["thirdB"]
    c.check(a is not None and b is not None, f"{tag} third A/B present")
    if a and b:
        fa = {k: v for k, v in a.items() if k not in ("wallS",)}
        fb = {k: v for k, v in b.items() if k not in ("wallS",)}
        c.check(fa == fb, f"{tag} third A/B pair-identical",
                f"wallS {a['wallS']} vs {b['wallS']}")
        c.check(a["status"] == "clean", f"{tag} third clean", a["status"])
        c.check(a["key"] == rec.get("key"), f"{tag} third key echo")
        c.check(a["legal"] == rec.get("legal"), f"{tag} third legal echo")
        rec["third"] = (a["verdict"], a["nodes"])
        rec["third_cap"] = GATE_CAP  # per-row third files are 15M
        rec["tt"] = ",".join(a["tt"])
        if rf["thirddone"]:
            c.check([str(a["verdict"]), str(a["nodes"])] ==
                    rf["thirddone"][:2], f"{tag} third.done == third.A",
                    " ".join(rf["thirddone"]))
    return rec


def derive_cons(c, tag, gate_rows, third_recs, csv_rows, row):
    """Derive the standard record from consolidated kit files."""
    rec = {}
    passes = sorted(gate_rows.get(row, []), key=lambda r: r["pass"])
    c.check(len(passes) == 4, f"{tag} gate 4 passes present",
            f"n={len(passes)}")
    if passes:
        fields = [(r["legal"], r["is_or"], r["budget"], r["result"],
                   r["nodes"]) for r in passes]
        keys = {r["key"] for r in passes}
        c.check(len(set(fields)) == 1, f"{tag} gate 4/4 node-exact")
        c.check(len(keys) == 1, f"{tag} gate key echo uniform")
        r0 = passes[0]
        c.check(r0["cap"] == GATE_CAP and r0["budget"] == GATE_CAP,
                f"{tag} gate cap/budget 15M")
        rec["key"] = r0["key"]
        rec["legal"] = r0["legal"]
        rec["gate"] = (r0["result"], r0["nodes"])
    # third: use the kit CSV's recorded cap as the target cap
    cap = int(csv_rows[row]["third_cap"]) if row in csv_rows else None
    a = [r for r in third_recs.get((row, "A"), []) if r["cap"] == cap]
    b = [r for r in third_recs.get((row, "B"), []) if r["cap"] == cap]
    c.check(len(a) == 1 and len(b) == 1,
            f"{tag} third A/B single records at cap {cap}",
            f"A={len(a)} B={len(b)}")
    if a and b:
        ra, rb = a[0], b[0]
        fa = {k: v for k, v in ra.items() if k not in ("wallS", "impl")}
        fb = {k: v for k, v in rb.items() if k not in ("wallS", "impl")}
        c.check(fa == fb, f"{tag} third A/B pair-identical",
                f"wallS {ra['wallS']} vs {rb['wallS']}")
        c.check(ra["status"] == "clean", f"{tag} third clean", ra["status"])
        c.check(ra["key"] == rec.get("key"), f"{tag} third key echo")
        c.check(ra["legal"] == rec.get("legal"), f"{tag} third legal echo")
        rec["third"] = (ra["verdict"], ra["nodes"])
        rec["third_cap"] = cap
        rec["tt"] = ",".join(ra["tt"])
    return rec


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    root = sys.argv[1]
    c = C()

    # ---------------- S0: manifest verification of used files -------------
    used = {}
    for row, (kind, kit, sub, csvn) in PRIMARY.items():
        u = used.setdefault(kit, [])
        if kind == "perrow":
            u += [f"{sub}/{n}" for n in ROWFILES(row)]
        else:
            # the 16686 kit publishes its gate passes in two parts whose
            # concatenation is the original file (sha-pinned below)
            if kit == K16686:
                u += ["output/raw-gate-passes.txt.part1of2",
                      "output/raw-gate-passes.txt.part2of2"]
            else:
                u += ["output/raw-gate-passes.txt"]
            u += ["output/raw-third.txt", f"output/{csvn}"]
    for kit, files in used.items():
        if kit == K20418:
            files.append("scripts/pincheck_20418.py")
        manifest_check(c, root, kit, sorted(set(files)))
    # 20423 kit: CSV + raw-third + pincheck are used as cross-references
    manifest_check(c, root, K20423, ["output/results-gate-20423.csv",
                                    "output/raw-third.txt",
                                    "scripts/pincheck_20423.py"])
    # FINDING-1: 20423 kit manifest lists files absent from the repo.
    man20423 = load_manifest(root, K20423)
    for rel in ("output/raw-gate-passes.txt",
                "input/lane-output-gather-20423.txt"):
        c.check(rel in man20423,
                f"FINDING-1 {rel} listed in 20423 kit MANIFEST")
        c.check(not os.path.exists(os.path.join(root, K20423, rel)),
                f"FINDING-1 {rel} absent from repo (per tree listing)",
                "sweep does not use it")
    # FINDING-2: 0800z xcheck README stale manifest entry
    man0800xc = load_manifest(root, K0800XC)
    rp = os.path.join(root, K0800XC, "README.md")
    c.check("README.md" in man0800xc and
            sha256_file(rp) != man0800xc["README.md"],
            "FINDING-2 0800z-xcheck README.md stale MANIFEST entry",
            f"file {sha256_file(rp)[:12]}... vs manifest "
            f"{man0800xc['README.md'][:12]}...")
    c.note("FINDING-2", "README not used as evidence; cosmetic stale entry")
    # registry + partners kit manifests
    manifest_check(c, root, KBPR, ["output/registry.csv"])
    pfiles = []
    for row in PARTNER_VALUE_ROWS:
        pfiles += [f"input/partners/{n}" for n in ROWFILES(row)]
    manifest_check(c, root, K0800NEW, sorted(set(
        pfiles + ["input/lane20423/" + n for n in ROWFILES(6927)])))

    # ---------------- load consolidated kits -------------------------------
    def load_cons(kit, csvn, gate_paths):
        return (parse_gate_passes(gate_paths),
                parse_third(os.path.join(root, kit, "output",
                                        "raw-third.txt")),
                parse_results_csv(os.path.join(root, kit, "output", csvn)))

    g19299, t19299, c19299 = load_cons(
        K19299, "results-gate-19299.csv",
        [os.path.join(root, K19299, "output", "raw-gate-passes.txt")])
    g20417, t20417, c20417 = load_cons(
        K20417, "results-gate-20417.csv",
        [os.path.join(root, K20417, "output", "raw-gate-passes.txt")])
    g20418, t20418, c20418 = load_cons(
        K20418, "results-gate-20418.csv",
        [os.path.join(root, K20418, "output", "raw-gate-passes.txt")])
    p1 = os.path.join(root, K16686, "output", "raw-gate-passes.txt.part1of2")
    p2 = os.path.join(root, K16686, "output", "raw-gate-passes.txt.part2of2")
    concat = hashlib.sha256()
    for p in (p1, p2):
        concat.update(open(p, "rb").read())
    c.check(concat.hexdigest() ==
            "4fc38db28fe01aa53888ae073736c818eb167b62ec562c0df7597fdaca467f3d",
            "S0 16686 raw-gate-passes part1+part2 concatenation sha256")
    g16686, t16686, c16686 = load_cons(K16686, "results-gate-16686.csv",
                                       [p1, p2])
    g16901, t16901, c16901 = load_cons(
        K16901, "results-gate-16901.csv",
        [os.path.join(root, K16901, "output", "raw-gate-passes.txt")])
    g19749, t19749, c19749 = load_cons(
        K19749, "results-gate-19749.csv",
        [os.path.join(root, K19749, "output", "raw-gate-passes.txt")])
    t20423 = parse_third(os.path.join(root, K20423, "output",
                                     "raw-third.txt"))
    c20423 = parse_results_csv(os.path.join(root, K20423, "output",
                                            "results-gate-20423.csv"))
    CONS = {K19299: (g19299, t19299, c19299), K20417: (g20417, t20417,
                                                        c20417),
            K20418: (g20418, t20418, c20418), K16686: (g16686, t16686,
                                                        c16686),
            K16901: (g16901, t16901, c16901), K19749: (g19749, t19749,
                                                        c19749)}

    # ---------------- S1: derive every row from primary raws ---------------
    recs = {}
    for row, (kind, kit, sub, csvn) in sorted(PRIMARY.items()):
        tag = f"S1 r{row}"
        if kind == "perrow":
            rec = derive_perrow(c, tag, os.path.join(root, kit, sub), row)
        else:
            g, t, cc = CONS[kit]
            rec = derive_cons(c, tag, g, t, cc, row)
        recs[row] = rec

    # ---------------- S2: pair agreement -----------------------------------
    print("-- pair agreement (22 C5 pairs)")
    for a, b in PAIRS:
        ra, rb = recs[a], recs[b]
        tag = f"S2 r{a}==r{b}"
        c.check(ra.get("key") == rb.get("key"), f"{tag} key",
                f"{ra.get('key')} vs {rb.get('key')}")
        c.check(ra.get("legal") == rb.get("legal"), f"{tag} legal",
                f"{ra.get('legal')} vs {rb.get('legal')}")
        c.check(ra.get("gate") == rb.get("gate"), f"{tag} gate result/nodes",
                f"{ra.get('gate')} vs {rb.get('gate')}")
        c.check(ra.get("third") == rb.get("third"),
                f"{tag} third verdict/nodes",
                f"{ra.get('third')} vs {rb.get('third')}")
        capa, capb = ra.get("third_cap"), rb.get("third_cap")
        if capa != capb:
            c.note(f"{tag} third caps differ (cross-cap pair)",
                   f"{capa} vs {capb}; nodes identical "
                   f"(noderatio-v3 cross-cap determinism)")
        if ra.get("tt") == rb.get("tt"):
            c.check(True, f"{tag} ttOverwrites signature equal",
                    f"{'cross-cap' if capa != capb else 'same-cap'} "
                    f"{ra.get('tt')}")
        elif capa == capb:
            c.check(False, f"{tag} ttOverwrites signature equal",
                    f"{ra.get('tt')} vs {rb.get('tt')}")
        else:
            c.note(f"{tag} ttOverwrites differ across caps",
                   f"{ra.get('tt')} vs {rb.get('tt')}")

    # ---------------- S3: registry cross-reference --------------------------
    print("-- S3 block-pin-registry cross-reference")
    reg = {}
    with open(os.path.join(root, KBPR, "output", "registry.csv")) as f:
        header = f.readline().rstrip("\n").split(",")
        for line in f:
            if not line.strip():
                continue
            fl = line.rstrip("\n").split(",")
            d = dict(zip(header, fl))
            reg[int(d["row"][1:])] = d
    for row, d in sorted(reg.items()):
        if row not in recs:
            c.note(f"S3 r{row} not in sweep row set")
            continue
        r = recs[row]
        c.check(int(d["gate_result"]) == r["gate"][0] and
                int(d["gate_nodes"]) == r["gate"][1],
                f"S3 r{row} registry gate == derived",
                f"{d['gate_result']}@{d['gate_nodes']}")
        c.check(int(d["third_result"]) == r["third"][0] and
                int(d["third_nodes"]) == r["third"][1],
                f"S3 r{row} registry third == derived",
                f"{d['third_result']}@{d['third_nodes']}")

    # ---------------- S4: kit results-CSV cross-reference ------------------
    print("-- S4 kit results-CSV cross-reference")
    for row, (kind, kit, sub, csvn) in sorted(PRIMARY.items()):
        if kind != "cons":
            continue
        csv_rows = CONS[kit][2][row]
        r = recs[row]
        tag = f"S4 r{row}"
        c.check(csv_rows["key"] == r["key"], f"{tag} CSV key")
        c.check(int(csv_rows["legal"]) == r["legal"], f"{tag} CSV legal")
        c.check(int(csv_rows["verdict"]) == r["gate"][0] and
                int(csv_rows["nodes"]) == r["gate"][1], f"{tag} CSV gate")
        c.check(int(csv_rows["third_verdict"]) == r["third"][0] and
                int(csv_rows["third_nodes"]) == r["third"][1],
                f"{tag} CSV third")
        c.check(int(csv_rows["third_cap"]) == r["third_cap"],
                f"{tag} CSV third_cap")
        c.check(csv_rows["third_pair"] == "identical", f"{tag} CSV pair")
    # 20423 kit CSV (cross-reference; primaries are per-row raws)
    for row in (6907, 6909, 6927, 6936, 6942, 6951, 6952):
        csv_rows = c20423[row]
        r = recs[row]
        tag = f"S4 r{row} (20423 kit CSV)"
        c.check(csv_rows["key"] == r["key"], f"{tag} key")
        c.check(int(csv_rows["legal"]) == r["legal"], f"{tag} legal")
        c.check(int(csv_rows["verdict"]) == r["gate"][0] and
                int(csv_rows["nodes"]) == r["gate"][1], f"{tag} gate")
        c.check(int(csv_rows["third_verdict"]) == r["third"][0] and
                int(csv_rows["third_nodes"]) == r["third"][1], f"{tag} third")
        # 20423 kit raw-third at the CSV cap must also match the per-row
        # derivation (independent consolidated copy)
        cap = int(csv_rows["third_cap"])
        a = [x for x in t20423.get((row, "A"), []) if x["cap"] == cap]
        bb = [x for x in t20423.get((row, "B"), []) if x["cap"] == cap]
        c.check(len(a) == 1 and len(bb) == 1,
                f"{tag} kit raw-third A/B at cap {cap}")
        if a and bb:
            c.check((a[0]["verdict"], a[0]["nodes"]) == r["third"] and
                    (bb[0]["verdict"], bb[0]["nodes"]) == r["third"],
                    f"{tag} kit raw-third == per-row third")
            c.check(a[0]["key"] == r["key"], f"{tag} kit raw-third key")

    # ---------------- S5: pincheck constants cross-reference ----------------
    print("-- S5 pincheck constants")
    pin23 = open(os.path.join(root, K20423, "scripts",
                              "pincheck_20423.py")).read()
    pins23 = {}
    for m in re.finditer(
            r"(\d+):\s*\((\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\)",
            pin23):
        row = int(m.group(1))
        # PINS row: (partner_row, partner_class, gv, gn, tv, tn)
        pins23[row] = (int(m.group(2)), int(m.group(4)), int(m.group(5)),
                       int(m.group(6)), int(m.group(7)))
    c.check(len(pins23) == 6, "S5 pincheck_20423.py 6 pin constants parsed",
            str(sorted(pins23)))
    for row, (pr, gv, gn, tv, tn) in sorted(pins23.items()):
        r = recs[row]
        c.check(r["gate"] == (gv, gn) and r["third"] == (tv, tn),
                f"S5 r{row} pincheck_20423 constants == derived",
                f"gate {gv}@{gn} third {tv}@{tn}")
        c.check(recs[pr]["gate"] == (gv, gn) and recs[pr]["third"] == (tv, tn),
                f"S5 r{pr} partner values == derived",
                f"pair r{row}==r{pr}")
    pin18 = open(os.path.join(root, K20418, "scripts",
                              "pincheck_20418.py")).read()
    pins18 = {}
    for m in re.finditer(
            r"\((\d+),\s*\"_n11-[^\"]+\",\s*(\d+),\s*(\d+),\s*(\d+),"
            r"\s*(\d+),\s*(\d+)\)", pin18):
        pins18[int(m.group(1))] = tuple(int(m.group(i)) for i in range(2, 7))
    c.check(len(pins18) == 7, "S5 pincheck_20418.py 7 pin constants parsed",
            str(sorted(pins18)))
    for row, (pr, gv, gn, tv, tn) in sorted(pins18.items()):
        if row not in recs:
            continue
        r = recs[row]
        c.check(r["gate"] == (gv, gn) and r["third"] == (tv, tn),
                f"S5 r{row} pincheck_20418 constants == derived")
        if pr in recs:
            c.check(recs[pr]["gate"] == (gv, gn) and
                    recs[pr]["third"] == (tv, tn),
                    f"S5 r{pr} partner values == derived",
                    f"pair r{row}==r{pr}")

    # ---------------- S6: cross-copy byte-identity --------------------------
    print("-- S6 cross-copy byte-identity / value-agreement")
    for row, copies in sorted(CROSS_COPIES.items()):
        for name in ROWFILES(row):
            present = []
            for kit, sub in copies:
                p = os.path.join(root, kit, sub, name)
                if os.path.exists(p):
                    present.append((kit.split("/")[-1][:28], p))
            if len(present) < 2:
                c.note(f"S6 r{row} {name} single copy",
                       ",".join(k for k, _ in present))
                continue
            shas = {sha256_file(p) for _, p in present}
            c.check(len(shas) == 1,
                    f"S6 r{row} {name} byte-identical across "
                    f"{len(present)} copies",
                    " vs ".join(k for k, _ in present))
    for row in PARTNER_VALUE_ROWS:
        d = os.path.join(root, K0800NEW, "input", "partners")
        rf = parse_rowfiles(d, row)
        r = recs[row]
        tag = f"S6 r{row} partners copy"
        c.check(len(rf["pp"]) == 4, f"{tag} pp1-4 present")
        if len(rf["pp"]) == 4:
            fields = [(x["legal"], x["is_or"], x["budget"], x["result"],
                       x["nodes"]) for x in rf["pp"].values()]
            c.check(len(set(fields)) == 1, f"{tag} gate 4/4 node-exact")
            x = rf["pp"][1]
            c.check(x["key"] == r["key"], f"{tag} key == primary")
            c.check((x["result"], x["nodes"]) == r["gate"],
                    f"{tag} gate == primary", str(r["gate"]))
        a, b = rf["thirdA"], rf["thirdB"]
        c.check(a is not None and b is not None, f"{tag} third A/B present")
        if a and b:
            fa = {k: v for k, v in a.items() if k != "wallS"}
            fb = {k: v for k, v in b.items() if k != "wallS"}
            c.check(fa == fb, f"{tag} third A/B pair-identical")
            c.check((a["verdict"], a["nodes"]) == r["third"],
                    f"{tag} third == primary", str(r["third"]))
            c.check(a["key"] == r["key"], f"{tag} third key == primary")

    # ---------------- summary ------------------------------------------------
    print("-- summary")
    closed = sum(1 for a, b in PAIRS
                 if recs[a].get("key") == recs[b].get("key") and
                 recs[a].get("gate") == recs[b].get("gate") and
                 recs[a].get("third") == recs[b].get("third"))
    print(f"pairs raw-grounded both sides and agreeing: {closed}/22")
    for a, b in PAIRS:
        ra, rb = recs[a], recs[b]
        print(f"  r{a}==r{b}: key {ra.get('key')} gate {ra.get('gate')} "
              f"third {ra.get('third')} caps {ra.get('third_cap')}/"
              f"{rb.get('third_cap')} agree="
              f"{ra.get('key') == rb.get('key') and ra.get('gate') == rb.get('gate') and ra.get('third') == rb.get('third')}")
    return c.done()


if __name__ == "__main__":
    sys.exit(main())
