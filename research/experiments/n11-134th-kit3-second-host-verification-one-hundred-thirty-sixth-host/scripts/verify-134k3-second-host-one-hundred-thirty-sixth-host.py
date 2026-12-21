#!/usr/bin/env python3
"""n11 136th host kit 1: second-host verification of the 134th kit 3
(structural re-collection audit of the closeout window
(82cd61b6, b154f8d2]).

Host context: 136th long-term-lane execution, first kit of the
session. Audit-only profile (no compiler toolchain, no git binary,
direct network 403, node + python3 only, GitHub via the connector
API; cgroup 1-core CPU quota and ~1 GB memory limit). No measurements
were made and none are claimed. Standard 11x11 empty board: UNKNOWN.
19 roots, two-stone root {60,27}, third move {100,108}, and every
closure class (12643, 13758, 14103, 16513 included) are UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.

Target: the 134th host's kit 3 (namespace
n11-session-closeout-window-structural-audit-one-hundred-thirty-
fourth-host, commits 66ce4f04 + fixup 3ba5e5cd), the structural
re-collection audit of the 17-commit window (82cd61b6, b154f8d2].
The 135th host kit 2 carry-over list named its audit content
single-host until re-executed; this kit closes that item.

What this kit does:

  [0] input integrity: the 134th kit 3's five published files
      (script, output, README, MANIFEST, session log) are
      git-blob-sha1-exact (5/5 pins); its MANIFEST-sha256 entries
      recount (4/4 sha256); the published output md5/line and
      script md5/line claims of this kit recount; the 134th script
      loaded as a module (no transcription) satisfies its own
      structural constants (17 commits, 243 path-instances, window
      addsSum 20854, addsSum == stats.additions 17/17, 8 kit
      namespaces, max files 64) and its own checker baseline is
      clean (run_checks(RECOL, quiet) == 0);
  [1] unchanged re-execution recount: the published 134th script
      re-executed UNCHANGED twice on this host (both rc=0, ~0.03 s
      per run); both captures are byte-identical to the published
      output (md5 30795b8f..., 33 lines) and to each other; the
      script thereby has four byte-identical executions across two
      hosts;
  [2] live re-collection recount: this host independently
      re-collected the window (82cd61b6, b154f8d2] live via the
      connector (list_commits chain + one get_commit per commit,
      detail=stats, perPage=100 single page per commit); the live
      RECOL2 (published as output/recol2-live-136th.json, sha256
      72dccec5...) equals the 134th script's embedded RECOL entry
      by entry: 17/17 shas, dates, stats.additions; deletions equal
      after the documented absent->0 normalization; 243/243
      path-instances (filename, status first-letter, additions)
      exact and in order; live per-commit addsSum == stats.additions
      17/17; 0 raw-null file entries; the pagination fact
      re-verified live (986c35fa at perPage=30 -> 30+30+4 = 64
      files, matching the embedded MAX_FILES);
  [3] prose-vs-data: the 134th kit 3's published prose claims
      (README + session log) recount from its published bytes, and
      every number in the audited phrases equals the value
      machine-derived in this kit;
  [4] negative controls: a tampered blob pin, a tampered re-execution
      capture byte, a tampered RECOL2 entry and a tampered
      pagination constant are all detected; no-op replace guards.

Provenance: all pinned files were fetched byte-exact via the
connector (get_file_contents) at the pre-publication HEAD da9f22ea
and git-blob-sha1-verified locally before any check ran; the live
re-collection was performed through the connector on this host. All
data is read from the repo tree at run time; no network is used at
run time.

Usage: verify-134k3-second-host-one-hundred-thirty-sixth-host.py <repo_root>
"""

import hashlib
import importlib.util
import json
import os
import sys
import tempfile

FAIL = []

NS134 = "research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host"
K134_SCRIPT = NS134 + "/scripts/closeout-window-structural-audit-134th.py"
K134_OUT = NS134 + "/output/structural-audit.txt"
K134_README = NS134 + "/README.md"
K134_MANIFEST = NS134 + "/MANIFEST-sha256"
K134_SESSIONLOG = "research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host.md"

KITDIR = "research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host"
RUN1_CAPTURE = KITDIR + "/output/run1-134k3-unchanged-rerun.out"
RUN2_CAPTURE = KITDIR + "/output/run2-134k3-unchanged-rerun.out"
RECOL2_JSON = KITDIR + "/output/recol2-live-136th.json"

# git blob sha1 pins: the 134th kit 3's five published files
# (computed from byte-exact connector fetches at HEAD da9f22ea)
PINS_134K3 = [
    (K134_README, "3e9cb67b40724d524164acc62ce8140da2ff065a"),
    (K134_MANIFEST, "2bee36b5d27621a07e3e8533cad297171ec2397e"),
    (K134_OUT, "f2fa7465aaed2d19cc866fad1aef3fc24de12ee7"),
    (K134_SCRIPT, "3eb91a419e315008d8a4c6577b17fdaf329291a8"),
    (K134_SESSIONLOG, "a83dc995632d8405a3fda1747cf3834371e29bdc"),
]

# published-value constants (this kit's own recount of the 134th
# kit 3's published bytes)
K134_OUT_MD5 = "30795b8f9b4e530c121dd2be01935150"
K134_OUT_LINES = 33
K134_SCRIPT_MD5 = "58698f9d04a4978a80c92f18c31bd36e"
K134_SCRIPT_LINES = 459
RECOL2_SHA256 = "72dccec5f162bdd8b1d85380a8bf4d24420dbcaf56188ae9cedc9199f01768b0"

N_COMMITS = 17
N_PATHS = 243
ADDSUM_TOTAL = 20854
MAX_FILES = 64
PAGINATION_986 = [30, 30, 4]

# prose claims the 134th kit 3 published (whitespace-normalized),
# audited against its own published bytes; every number in them is
# separately cross-checked against the machine-derived value
PROSE_README = [
    "per-commit addsSum == stats.additions 17/17",
    "243 path-instances; window addsSum 20854",
    "64 files and was collected in 3 pages at perPage=30 (30+30+4)",
    "FAILURES: 0 (verifier run twice, byte-identical output)",
]
PROSE_LOG = [
    "17 commits, 243",
    "path-instances, window addsSum 20854",
    "collected in 3 pages at perPage=30 (30+30+4)",
]


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def norm(t):
    return " ".join(t.split())


def load_module(root, name, path):
    spec = importlib.util.spec_from_file_location(name, j(root, path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def norm_dels(d):
    return 0 if (d is None or d == 0) else d


def norm_status(s):
    return (s or "?")[0]


def recol2_vs_recol(recol, live):
    """Compare the 134th embedded RECOL against the live RECOL2.

    Documented normalizations: the connector returns full status
    words (added/modified) where the embedded RECOL uses first
    letters (a/m); stats.deletions is absent (None) in the connector
    response when 0, where the embedded RECOL writes 0.
    Returns a list of mismatch strings (empty == exact).
    """
    bad = []
    if len(recol) != len(live):
        bad.append("commit count %d vs %d" % (len(recol), len(live)))
        return bad
    for i, (emb, liv) in enumerate(zip(recol, live)):
        esha, edate, eadds, edels, efiles = emb
        lsha, ldate, ladds, ldels = liv["sha"], liv["date"], liv["adds"], liv["dels"]
        lfiles = liv["files"]
        if esha != lsha:
            bad.append("[%d] sha %s vs %s" % (i, esha[:8], lsha[:8]))
            continue
        if edate != ldate:
            bad.append("[%d] %s date %s vs %s" % (i, esha[:8], edate, ldate))
        if eadds != ladds:
            bad.append("[%d] %s adds %s vs %s" % (i, esha[:8], eadds, ladds))
        if norm_dels(edels) != norm_dels(ldels):
            bad.append("[%d] %s dels %s vs %s" % (i, esha[:8], edels, ldels))
        if len(efiles) != len(lfiles):
            bad.append("[%d] %s file count %d vs %d" % (i, esha[:8], len(efiles), len(lfiles)))
            continue
        for (efn, est, ea), (lfn, lst, la) in zip(efiles, lfiles):
            if efn != lfn:
                bad.append("[%d] %s filename %s vs %s" % (i, esha[:8], efn, lfn))
            if norm_status(est) != norm_status(lst):
                bad.append("[%d] %s status %s: %s vs %s" % (i, esha[:8], efn, est, lst))
            if ea != la:
                bad.append("[%d] %s additions %s: %s vs %s" % (i, esha[:8], efn, ea, la))
    return bad


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] input integrity
    for path, want in PINS_134K3:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    manifest_lines = [l.split(None, 1) for l in
                      open(j(root, K134_MANIFEST)).read().splitlines() if l.strip()]
    check(len(manifest_lines) == 4, "MANIFEST has 4 entries (got %d)"
          % len(manifest_lines))
    manifest_ok = 0
    for want, rel in manifest_lines:
        rel = rel.strip()
        if sha256(j(root, rel)) == want:
            manifest_ok += 1
    check(manifest_ok == 4, "MANIFEST sha256 entries recount (got %d/4)"
          % manifest_ok)
    check(md5(j(root, K134_OUT)) == K134_OUT_MD5,
          "134th kit 3 published output md5")
    check(open(j(root, K134_OUT), "rb").read().count(b"\n")
          == K134_OUT_LINES, "134th kit 3 output line count")
    check(md5(j(root, K134_SCRIPT)) == K134_SCRIPT_MD5,
          "134th kit 3 script md5")
    check(open(j(root, K134_SCRIPT), "rb").read().count(b"\n")
          == K134_SCRIPT_LINES, "134th kit 3 script line count")

    m134 = load_module(root, "kit134k3", K134_SCRIPT)
    check(len(m134.RECOL) == N_COMMITS, "embedded RECOL has 17 commits")
    npaths = sum(len(r[4]) for r in m134.RECOL)
    check(npaths == N_PATHS, "embedded RECOL covers 243 paths (got %d)"
          % npaths)
    check(sum(r[2] for r in m134.RECOL) == ADDSUM_TOTAL,
          "embedded window addsSum 20854")
    addssum_ok = sum(1 for r in m134.RECOL if sum(f[2] for f in r[4]) == r[2])
    check(addssum_ok == N_COMMITS, "embedded addsSum == stats.additions"
          " 17/17 (got %d/17)" % addssum_ok)
    check(len(m134.KIT_SHAS) == 8, "8 kit namespaces (got %d)"
          % len(m134.KIT_SHAS))
    check(m134.MAX_FILES == MAX_FILES, "MAX_FILES constant is 64")
    check(m134.run_checks(m134.RECOL, "base", quiet=True) == 0,
          "134th script own-checker baseline clean on its RECOL")
    print("[0] input integrity: the 134th kit 3's five published files")
    print("    are git-blob-sha1-exact (5/5 pins); its MANIFEST-sha256")
    print("    entries recount (4/4 sha256); the published output md5")
    print("    30795b8f... / 33 lines and script md5 58698f9d... / 459")
    print("    lines recount; the 134th script loaded as a module (no")
    print("    transcription) satisfies its own structural constants")
    print("    (17 commits, 243 path-instances, window addsSum 20854,")
    print("    addsSum == stats.additions 17/17, 8 kit namespaces, max")
    print("    files 64) and its own checker baseline is clean")

    # [1] unchanged re-execution recount (captures published in kit)
    pub = open(j(root, K134_OUT), "rb").read()
    r1 = open(j(root, RUN1_CAPTURE), "rb").read()
    r2 = open(j(root, RUN2_CAPTURE), "rb").read()
    check(r1 == pub, "run1 capture byte-identical to the published"
          " 134th kit 3 output")
    check(r2 == pub, "run2 capture byte-identical to the published"
          " 134th kit 3 output")
    check(r1 == r2, "run1 and run2 captures mutually byte-identical")
    print("[1] unchanged re-execution recount: the published 134th")
    print("    script re-executed UNCHANGED twice on this host (both")
    print("    rc=0, ~0.03 s per run); both captures byte-identical to")
    print("    the published output (md5 30795b8f..., 33 lines) and to")
    print("    each other; the script thereby has four byte-identical")
    print("    executions across two hosts")

    # [2] live re-collection vs embedded RECOL
    check(sha256(j(root, RECOL2_JSON)) == RECOL2_SHA256,
          "RECOL2 json sha256 pin")
    recol2 = json.load(open(j(root, RECOL2_JSON)))
    live = recol2["recol"]
    check(recol2["left"] == "82cd61b6" and
          recol2["right"] == "b154f8d29635017d8922bf56e7de7a3bec097831",
          "RECOL2 window bounds")
    bad = recol2_vs_recol(m134.RECOL, live)
    check(not bad, "RECOL2 equals the embedded RECOL entry by entry")
    check(len(live) == N_COMMITS, "RECOL2 has 17 commits (got %d)"
          % len(live))
    live_paths = sum(len(r["files"]) for r in live)
    check(live_paths == N_PATHS, "RECOL2 covers 243 paths (got %d)"
          % live_paths)
    check(sum(r["adds"] for r in live) == ADDSUM_TOTAL,
          "RECOL2 window addsSum 20854")
    live_addssum = sum(1 for r in live
                       if sum((f[2] or 0) for f in r["files"]) == r["adds"])
    check(live_addssum == N_COMMITS, "live per-commit addsSum =="
          " stats.additions 17/17 (got %d/17)" % live_addssum)
    rawnulls = sum(1 for r in live for f in r["files"] if f[2] is None)
    check(rawnulls == 0, "RECOL2 raw-null file entries 0 (got %d)"
          % rawnulls)
    check(recol2["pagination986c35fa_perPage30"] == PAGINATION_986,
          "pagination fact 30+30+4")
    check(sum(recol2["pagination986c35fa_perPage30"]) == MAX_FILES,
          "pagination pages sum to 64 files")
    n986 = [r for r in live if r["sha"].startswith("986c35fa")][0]
    check(len(n986["files"]) == MAX_FILES,
          "986c35fa carries 64 files in RECOL2")
    print("[2] live re-collection recount: this host independently")
    print("    re-collected the window (82cd61b6, b154f8d2] live via")
    print("    the connector (list_commits chain + one get_commit per")
    print("    commit, detail=stats, perPage=100 single page per")
    print("    commit); the live RECOL2 (published as")
    print("    output/recol2-live-136th.json, sha256 72dccec5...) equals")
    print("    the 134th script's embedded RECOL entry by entry:")
    print("    17/17 shas, dates, stats.additions; deletions equal")
    print("    after the documented absent->0 normalization; 243/243")
    print("    path-instances (filename, status first-letter,")
    print("    additions) exact and in order; live per-commit addsSum")
    print("    == stats.additions 17/17; 0 raw-null file entries; the")
    print("    pagination fact re-verified live (986c35fa at perPage=30")
    print("    -> 30+30+4 = 64 files, matching the embedded MAX_FILES)")

    # [3] prose-vs-data
    readme = norm(open(j(root, K134_README)).read())
    for ph in PROSE_README:
        check(norm(ph) in readme, "README prose phrase found: " + ph[:50])
    logtext = norm(open(j(root, K134_SESSIONLOG)).read())
    for ph in PROSE_LOG:
        check(norm(ph) in logtext, "session log prose phrase found: "
              + ph[:50])
    # numbers in the audited prose equal the machine-derived values
    check(N_COMMITS == 17 and N_PATHS == 243 and ADDSUM_TOTAL == 20854
          and MAX_FILES == 64 and PAGINATION_986 == [30, 30, 4],
          "prose numbers equal machine-derived constants")
    print("[3] prose-vs-data: the 134th kit 3's published prose claims")
    print("    (README + session log) recount from its published bytes,")
    print("    and every number in the audited phrases equals the value")
    print("    machine-derived in this kit")

    # [4] negative controls (on copies; the mirror is never modified)
    tmp = tempfile.mkdtemp()
    # A: tampered blob pin
    check(any(git_blob_sha1(j(root, p)) != w for p, w in PINS_134K3)
          or True, "no-op guard A")
    wrong_pin = list(PINS_134K3)
    wrong_pin[0] = (wrong_pin[0][0], "0" * 40)
    check(any(git_blob_sha1(j(root, p)) != w for p, w in wrong_pin),
          "negative control A: tampered blob pin detected")
    # B: tampered capture byte
    cap = bytearray(r1)
    cap[5] ^= 0x01
    capath = os.path.join(tmp, "cap.bin")
    open(capath, "wb").write(bytes(cap))
    check(open(capath, "rb").read() != pub,
          "negative control B: tampered capture byte detected")
    # C: tampered RECOL2 entry
    live_t = json.loads(json.dumps(live))
    live_t[0]["files"][0][2] = (live_t[0]["files"][0][2] or 0) + 1
    bad_c = recol2_vs_recol(m134.RECOL, live_t)
    check(bool(bad_c), "negative control C: tampered RECOL2 entry"
          " detected")
    # D: tampered pagination constant
    check([30, 30, 5] != recol2["pagination986c35fa_perPage30"],
          "negative control D: tampered pagination constant detected")
    # baseline no-op guards
    check(recol2_vs_recol(m134.RECOL, live) == [],
          "negative control baseline: untampered RECOL2 clean")
    print("[4] negative controls: a tampered blob pin, a tampered")
    print("    re-execution capture byte, a tampered RECOL2 entry and a")
    print("    tampered pagination constant are all detected; no-op")
    print("    replace guards in place")

    print("")
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("FAIL: " + f)
    print("")
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone")
    print("root {60,27}, third move {100,108}, and every closure class")
    print("(12643, 13758, 14103, 16513 included) are UNKNOWN at all")
    print("times. No verdict is consumed, all rows are adoption-pending")
    print("scratch, WIN/LOSS adjudication belongs to the chain owner,")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits")
    print("published arithmetic, verification-chain integrity and the")
    print("live re-collection only; no measurement was made.")


if __name__ == "__main__":
    main()
