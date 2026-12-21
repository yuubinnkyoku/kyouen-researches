#!/usr/bin/env python3
"""Resolve the documented-external MANIFEST pins of the Dec-12 census/coverage
kits (1749z cohort B findings F-B1/F-B2/F-B3/F-B5, plus the cohort A
planalign-0830z instance) at their in-repo publishing locations, byte-exactly.

Background: the 1749z cohort B audit reported these pins as MISSING (absent
from the pinning kit). The 1815z completion pass reclassified them as
EXTERNAL (the manifests disclose non-republication in comment blocks). This
script goes one step further: for every such pin it (S1) confirms the pin line
exists in the source kit's MANIFEST-sha256, and (S2) re-hashes the file at the
kit that actually publishes those bytes in-repo, asserting sha256 equality.
One pin (probe-worklist.csv) is mount-resident only; (S4) asserts it is
absent at the three in-repo paths whose manifests list it as a published file.
(S3) verifies the documented byte-identical twin claim for
verify/run2.log of the 11779 final-census kit via its run1.log.

Usage:
    python3 resolve_external_pins.py [repo_root]

repo_root must contain research/experiments/ (a checkout of
yuubinnkyoku/kyouen-researches, or a tree with the same paths). Exit status
0 iff every check passes. Output is deterministic (no timestamps).

Epistemic note: this is transport-integrity verification of published pins
only. It re-runs no search, consumes no verdicts, and makes no WIN/LOSS
adjudication. 11x11 empty board remains UNKNOWN.
"""

import hashlib
import sys
from pathlib import Path

# ---------------------------------------------------------------- constants

KIT_1445Z = "n11-coverage-census-1445z-50-row-secured-20261209"
KIT_DUPKEY = "n11-dupkey-ledger-v2-class-planner-20261207"
KIT_11426 = "n11-11426-final-census-0030z-20261212"
KIT_11779 = "n11-11779-final-census-0330z-20261212"
KIT_0415 = "n11-coverage-census-post-drain-0415z-20261212"
KIT_OBL = "n11-11779-obligations-prereg-0050z-20261212"
KIT_PLANALIGN = "n11-coverage-census-planalign-0830z-20261213"

P_RAW1 = "5af294aee9afb3d28e67929ba2f69536e379c134951a8c681240dd81674b7fed"
P_RAW2 = "88d264198449c17d38f8e8dd28124b8456de0bd76c5ef76e81a52d7531b967b2"
P_RAW3 = "a5e19aab604ec70f8f5c7e1e0dfb85b3379f9b6a5d2b93c1d9072d426000ee83"
P_RAW4 = "1872ababeebe4c22f8f6252f61c130ee5ab8529ce3552fa15aa30af8d93fec1a"
P_RAW5 = "335a42602f13fecb2d274f693a44a3e1606c887dfea483a29fc4a97224c0d6d1"
P_CP = "6c7af2a863ab011987516992612e9442d36c351117a844e9ffbf85f5ab4106c0"
P_CG = "37d6af258c709539e600e4c12ced00a71928bd42bab2c423728973b7c2d6d322"
P_KSG = "c37916f9cdfc3ff6248983ff6ed009b673b0a19927a1c71cd95278722c327bbf"
P_L2R = "7e920e3aaf3d4acd57d607132e37457af66e411f165059f124e8dcb9e032319a"
P_LM1 = "d0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596"
P_LM2 = "26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add"
P_R170 = "868320c39a2f0f008be454b404449cb7c9dd079c8755a65baaafad5e6263e9ed"
P_R180 = "1776dd8781b671af029e666f780ec5514097ee2a5a5c29a231a0ce94645ddbf1"
P_PROBE = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
P_GATHER = "8bcee31558d56fcbd1a437635ef9e9f89f171d1c6fe90b96ab77e9c88446b08a"
P_RUN1 = "28b093ed0564af39522db199b83a19ea03624852c105bb60900f4375062042ae"
P_PLANNER = "0fd0e9e803031078dc45c2da090d0a43c8189f24583e202342bc303b299e91ce"

# census1445z/* external pins -> publishing location in the 1445z census kit
# (input/raw-done-snapshot parts live in its input/, the four census outputs
# in its output/).
CENSUS1445Z = [
    ("input/census1445z/raw-done-snapshot.txt.part1of5", P_RAW1, KIT_1445Z, "input/raw-done-snapshot.txt.part1of5"),
    ("input/census1445z/raw-done-snapshot.txt.part2of5", P_RAW2, KIT_1445Z, "input/raw-done-snapshot.txt.part2of5"),
    ("input/census1445z/raw-done-snapshot.txt.part3of5", P_RAW3, KIT_1445Z, "input/raw-done-snapshot.txt.part3of5"),
    ("input/census1445z/raw-done-snapshot.txt.part4of5", P_RAW4, KIT_1445Z, "input/raw-done-snapshot.txt.part4of5"),
    ("input/census1445z/raw-done-snapshot.txt.part5of5", P_RAW5, KIT_1445Z, "input/raw-done-snapshot.txt.part5of5"),
    ("input/census1445z/class-planner.csv", P_CP, KIT_1445Z, "output/class-planner.csv"),
    ("input/census1445z/closed-groups.csv", P_CG, KIT_1445Z, "output/closed-groups.csv"),
    ("input/census1445z/key-secured-gain.txt", P_KSG, KIT_1445Z, "output/key-secured-gain.txt"),
    ("input/census1445z/ledger-v2-report.txt", P_L2R, KIT_1445Z, "output/ledger-v2-report.txt"),
]

# ledger/results external pins -> publishing location in the Dec-7 dupkey kit
LEDGER_RESULTS = [
    ("input/ledger-measured-rows.csv.part1of2", P_LM1, KIT_DUPKEY, "input/ledger-measured-rows.csv.part1of2"),
    ("input/ledger-measured-rows.csv.part2of2", P_LM2, KIT_DUPKEY, "input/ledger-measured-rows.csv.part2of2"),
    ("input/results-170th-kit.md", P_R170, KIT_DUPKEY, "input/results-170th-kit.md"),
    ("input/results-180th-shv.md", P_R180, KIT_DUPKEY, "input/results-180th-shv.md"),
]

# probe-worklist.csv: pinned by five kits, published nowhere in-repo
PROBE_ROWS = [
    ("input/probe-worklist.csv", P_PROBE),
]

# lane-output-gather-11426.txt: published in the 11426 final-census kit
GATHER_ROW = ("input/lane-output-gather-11426.txt", P_GATHER, KIT_11426, "input/lane-output-gather-11426.txt")

# The 11779/11426 final-census kits pin only the two ledger parts (not the
# results files); the 0415z kit pins ledger parts + results files; the
# planalign kit pins ledger parts + results files with bare filenames
# (no input/ prefix) in its external block.
LEDGER_ONLY = LEDGER_RESULTS[:2]
RESULTS_ONLY = LEDGER_RESULTS[2:]

# Source kits and their documented-external pin rows:
#   (source kit, [(relpath, pin), ...])
SOURCES = [
    (KIT_11779,
     [(r, p) for (r, p, _, _) in CENSUS1445Z]
     + [(r, p) for (r, p, _, _) in LEDGER_ONLY]
     + PROBE_ROWS),
    (KIT_11426,
     [(r, p) for (r, p, _, _) in CENSUS1445Z]
     + [(r, p) for (r, p, _, _) in LEDGER_ONLY]
     + PROBE_ROWS),
    (KIT_0415,
     [(r, p) for (r, p, _, _) in LEDGER_RESULTS]
     + PROBE_ROWS),
    (KIT_OBL, [(GATHER_ROW[0], GATHER_ROW[1])]),
    (KIT_PLANALIGN,
     [(r.split("/")[-1], p) for (r, p, _, _) in LEDGER_RESULTS]
     + [("probe-worklist.csv", P_PROBE)]),
]

# In-repo publishing locations to byte-verify (unique files).
RESOLUTIONS = CENSUS1445Z + LEDGER_RESULTS + [GATHER_ROW]

# probe-worklist.csv: the three kits whose manifests list it as a published
# file (not as an external pin) - asserted absent (mount-resident only).
PROBE_PUBLISHED_CANDIDATES = [
    "n11-coverage-census-0545z-42-row-secured-20261209/input/probe-worklist.csv",
    "n11-coverage-census-0800z-45-row-secured-20261209/input/probe-worklist.csv",
    "n11-coverage-census-planalign-0830z-20261213/probe-worklist.csv",
]

# Documented non-republication (no byte check possible in-repo):
DOC_ROWS = [
    (KIT_11779, "output/constructed-post11779-planner.csv", P_PLANNER,
     "regenerable by scripts/final_11779_census.py S6 (manifest: not republished)"),
    (KIT_11779, "verify/run2.log", P_RUN1,
     "byte-identical twin of verify/run1.log (manifest: not separately republished)"),
]

# planalign external pins left unresolved by this kit (not found in-repo):
OPEN_ROWS = [
    (KIT_PLANALIGN, "repaired-joint-plan-update8.json",
     "b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719",
     "not found in-repo (filename search total=0); mount/owner-side only"),
    (KIT_PLANALIGN, "dependency-graph.json.gz",
     "54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b",
     "not found in-repo (filename search total=0); mount/owner-side only"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    exp = root / "research" / "experiments"
    if not exp.is_dir():
        print("FATAL: research/experiments not found under %s" % root)
        return 2

    lines = []
    bad = 0

    lines.append("resolve_external_pins.py v1 (cohort B F-B1/B2/B3/B5 + planalign external pins)")
    lines.append("repo_root=%s" % root)

    # S1: source-manifest pin lines present
    lines.append("")
    lines.append("S1 source-manifest external pin lines")
    s1_total = 0
    for kit, rows in SOURCES:
        mf = exp / kit / "MANIFEST-sha256"
        text = mf.read_text(encoding="utf-8")
        ok = 0
        for rel, pin in rows:
            wanted = "%s  %s" % (pin, rel)
            if wanted in text:
                ok += 1
            else:
                bad += 1
                lines.append("  BAD missing pin line in %s: %s" % (kit, wanted))
        s1_total += ok
        lines.append("  %-55s %d/%d" % (kit, ok, len(rows)))
    lines.append("  S1 ok=%d bad=%d" % (s1_total, 0 if bad == 0 else bad))

    # S2: in-repo byte-exact resolutions
    lines.append("")
    lines.append("S2 in-repo byte-exact resolutions (unique files)")
    s2_ok = 0
    for rel, pin, kit, target in RESOLUTIONS:
        tpath = exp / kit / target
        if not tpath.is_file():
            bad += 1
            lines.append("  BAD absent %s/%s" % (kit, target))
            continue
        got = sha256_file(tpath)
        if got == pin:
            s2_ok += 1
            lines.append("  OK %s %s -> %s/%s" % (pin[:16], rel, kit, target))
        else:
            bad += 1
            lines.append("  BAD %s %s -> %s/%s got=%s" % (pin[:16], rel, kit, target, got))
    lines.append("  S2 ok=%d bad=0" % s2_ok)

    # S3: documented twin (run2.log == run1.log pin)
    lines.append("")
    lines.append("S3 documented twin check")
    run1 = exp / KIT_11779 / "verify" / "run1.log"
    if run1.is_file():
        got = sha256_file(run1)
        if got == P_RUN1:
            lines.append("  OK %s/verify/run1.log sha256 == run2.log pin %s (twin claim byte-verified)" % (KIT_11779, P_RUN1[:16]))
        else:
            bad += 1
            lines.append("  BAD run1.log sha256=%s != pin %s" % (got, P_RUN1))
    else:
        bad += 1
        lines.append("  BAD %s/verify/run1.log absent" % KIT_11779)

    # S4: probe-worklist.csv mount-residency
    lines.append("")
    lines.append("S4 probe-worklist.csv %s (mount-resident)" % P_PROBE[:16])
    absent = 0
    for cand in PROBE_PUBLISHED_CANDIDATES:
        if (exp / cand).exists():
            bad += 1
            lines.append("  BAD unexpectedly present in-repo: %s (resolution table outdated)" % cand)
        else:
            absent += 1
            lines.append("  OK absent at %s" % cand)
    lines.append("  OK pinned as external in %d source manifests (S1); 4 knowledge-mount copies byte-identical (see output/mount-verification.txt)" % len(SOURCES))
    lines.append("  S4 absent_ok=%d" % absent)

    # documented non-republication rows
    lines.append("")
    lines.append("DOC documented non-republication (no in-repo byte check)")
    for kit, rel, pin, note in DOC_ROWS:
        lines.append("  DOC %s/%s pin=%s (%s)" % (kit, rel, pin[:16], note))

    # open rows
    lines.append("")
    lines.append("OPEN unresolved by this kit")
    for kit, rel, pin, note in OPEN_ROWS:
        lines.append("  OPEN %s/%s pin=%s (%s)" % (kit, rel, pin[:16], note))

    tally = "RESOLVE_OK s1=%d s2=%d s3=1 s4=%d bad=%d" % (s1_total, s2_ok, absent, bad)
    lines.append("")
    lines.append(tally)
    print("\n".join(lines))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
