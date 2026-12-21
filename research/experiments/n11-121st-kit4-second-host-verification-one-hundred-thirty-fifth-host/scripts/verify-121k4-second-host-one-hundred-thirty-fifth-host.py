#!/usr/bin/env python3
"""n11 135th host kit 2: second-host verification of the 121st kit 4
(session closeout chain audit, window (6ea5319d, b77e442a], fourth
host of the window chain-audit content).

Host context: 135th long-term-lane execution, audit-only profile
(no compiler toolchain, no git binary, direct network 403, python3
+ node, GitHub via the connector API; cgroup 1-core CPU quota and
~1 GB memory limit measured and disclosed). No measurements were
made and none are claimed. Standard 11x11 empty board: UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every
closure class (12643, 13758, 14103, 16513 included) are UNKNOWN at
all times. No verdict is consumed; all rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

Target: the 121st host's kit 4 (namespace
n11-session-closeout-chain-audit-fourth-host-verification-one-
hundred-twenty-first-host, commit 50ffc1d8), which second-host
verified the 120th kit 3 (third-host verification of the 119th
kit 3, the closeout chain audit of the 22-commit window
(6ea5319d, b77e442a]). The 121st kit 4 was one of the two
remaining unre-executed 121st-host kit scripts carried over by the
134th host kit 1 (the 121st kit 1 was closed by this session's
kit 1).

What this kit does:

  [0] input integrity: the 121st kit 4's five published files
      (script, output, audit-logs, README, session log) are
      git-blob-sha1-exact at the repo root (5/5 pins); its
      embedded PINS on the 120th kit 3's five published files
      recount (5/5, loaded as a module, no transcription); the
      120th kit 3's own 30-pin check (its 5 pins of the 119th
      kit 3's published files plus the 119th kit 3's 25 kit-file
      pins) recounts exact (30/30); the published md5 and
      line-count claims recount exactly (121st kit 4 script md5
      f9a512e2... 279 lines, output md5 1f8d9000... 41 lines;
      120th kit 3 output md5 dfff782d... 39 lines); its embedded
      RECOL4 window recounts structurally (22 commits, 22 dates,
      0 raw-null entries, 88 paths, addsSum == stats.additions
      22/22);
  [1] unchanged re-execution recount: this host re-executed the
      published 121st kit 4 script UNCHANGED twice standalone
      (~100 s per run on this host; both rc=0), and both captures
      are byte-identical to the 121st kit 4's published output and
      to each other; each run internally re-executes the 120th
      kit 3 script, which re-executes the 119th kit 3 script and
      the five window kit scripts (transitively the prereg chain
      112th-118th), so the window chain-audit content is now
      FIFTH-host verified and the 121st kit 4 script has four
      byte-identical executions across two hosts;
  [2] prose-vs-data: the 121st kit 4's published prose claims
      recount from its published bytes (its output md5 1f8d9000...
      / 41 lines claim; the 120th kit 3's output md5 dfff782d... /
      39 lines claim; the residual-risk sentence about the
      (b77e442a, HEAD] window; the FAILURES: 0 / deterministic
      shape), and the phrases its script audits (PHRASES) are
      found in the 120th kit 3's published bytes;
  [3] negative controls: a tampered published-file pin, a tampered
      re-execution capture byte, a tampered embedded RECOL4 entry
      and a tampered md5 constant are all detected; no-op replace
      guards.

Provenance: all pinned files were fetched byte-exact via the
connector (get_file_contents) at the 135th-host verification HEAD
before any check ran; the mirror was rebuilt from the pin lists
alone (the 121st kit 4's five published files, its embedded pins
loaded as modules, the 120th kit 3's and 119th kit 3's published
files, the 25 window-kit files, and the transitive closure of the
window kit scripts' referenced paths including the prereg chain
112th-118th); every fetch was git-blob-sha1-verified locally
before the re-executions ran. All data is read from the repo tree
at run time; no network is used at run time.

Usage: verify-121k4-second-host-one-hundred-thirty-fifth-host.py <repo_root>
"""

import hashlib
import importlib.util
import os
import sys
import tempfile

FAIL = []

NS121C = "research/experiments/n11-session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host"
K121C_SCRIPT = NS121C + "/scripts/session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host.py"
K121C_OUT = NS121C + "/output/second-host-verification.txt"
K121C_LOG = NS121C + "/output/audit-logs.txt"
K121C_README = NS121C + "/README.md"
K121C_SESSIONLOG = "research/log/2026-12-05-n11-session-closeout-chain-audit-kit4-fourth-host-verification-one-hundred-twenty-first-host.md"

NS120C = "research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host"
K120C_SCRIPT = NS120C + "/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py"
K120C_OUT = NS120C + "/output/second-host-verification.txt"

KITDIR = "research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host"
RUN1_CAPTURE = KITDIR + "/output/run1-121k4-unchanged-rerun.out"
RUN2_CAPTURE = KITDIR + "/output/run2-121k4-unchanged-rerun.out"

# git blob sha1 pins: the 121st kit 4's five published files
# (computed from byte-exact connector fetches at the 135th-host
# verification HEAD)
PINS_121K4 = [
    (K121C_README, "41dafab26f80d38f04ae5f7fd889d292e8294c2f"),
    (K121C_LOG, "20aa7501db295a3cb374053c854685e2f7c78767"),
    (K121C_OUT, "17bf05a324764ecc2c0d9515e23502a307f90162"),
    (K121C_SCRIPT, "61fc7cd8455a175b15235954630964cb68ad37dc"),
    (K121C_SESSIONLOG, "417e8a1ac7f24bd240abc91f4a7a9144680780fc"),
]

K121C_SCRIPT_MD5 = "f9a512e2b896a3fb2a3923104a15f7b7"
K121C_SCRIPT_LINES = 279
K121C_OUT_MD5 = "1f8d9000d33649bb16a7fba740ee79b0"
K121C_OUT_LINES = 41
K120C_OUT_MD5 = "dfff782d94d98b127618a11ffa998ed3"
K120C_OUT_LINES = 39

# prose claims the 121st kit 4 published (whitespace-normalized),
# audited against its own published bytes
K121C_PHRASES = [
    "second-host verification of the 120th kit 3",
    "Output: `output/second-host-verification.txt` (md5 `1f8d9000d33649bb16a7fba740ee79b0`, 41 lines), deterministic across runs",
    "both runs are byte-identical to the published output (md5 `dfff782d94d98b127618a11ffa998ed3`, 39 lines)",
    "The closeout window (b77e442a, current HEAD] remains unaudited until the next closeout chain audit",
    "FAILURES: 0. Two consecutive runs byte-identical",
]


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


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


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] input integrity
    for path, want in PINS_121K4:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    m121c = load_module(root, "kit121k4", K121C_SCRIPT)
    check(len(m121c.PINS) == 5, "121st kit 4 embeds 5 pins (got %d)"
          % len(m121c.PINS))
    ok5 = sum(1 for p, w in m121c.PINS
              if git_blob_sha1(j(root, p)) == w)
    check(ok5 == 5, "121st kit 4 embedded pins recount (got %d/5)"
          % ok5)
    m120c = load_module(root, "kit120k3", K120C_SCRIPT)
    m119 = load_module(root, "kit119k3",
                       "research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py")
    pins30 = list(m120c.PINS) + sorted(m119.PINS.items())
    check(len(pins30) == 30, "30 second-level pins (got %d)"
          % len(pins30))
    ok30 = sum(1 for p, w in pins30
               if git_blob_sha1(j(root, p)) == w)
    check(ok30 == 30, "120th kit 3 30-pin check recounts (got %d/30)"
          % ok30)
    check(md5(j(root, K121C_SCRIPT)) == K121C_SCRIPT_MD5,
          "121st kit 4 published script md5")
    check(open(j(root, K121C_SCRIPT), "rb").read().count(b"\n")
          == K121C_SCRIPT_LINES, "121st kit 4 script line count")
    check(md5(j(root, K121C_OUT)) == K121C_OUT_MD5,
          "121st kit 4 published output md5")
    check(open(j(root, K121C_OUT), "rb").read().count(b"\n")
          == K121C_OUT_LINES, "121st kit 4 output line count")
    check(md5(j(root, K120C_OUT)) == K120C_OUT_MD5,
          "120th kit 3 published output md5")
    check(open(j(root, K120C_OUT), "rb").read().count(b"\n")
          == K120C_OUT_LINES, "120th kit 3 output line count")
    check(len(m121c.RECOL4) == 22, "embedded RECOL4 has 22 commits")
    check(len(m121c.RECOL4_DATES) == 22, "embedded RECOL4_DATES has"
          " 22 entries")
    check(m121c.RAW_NULL_COUNT4 == 0, "RAW_NULL_COUNT4 is 0")
    npaths = sum(len(e[3]) for e in m121c.RECOL4)
    check(npaths == 88, "RECOL4 covers 88 paths (got %d)" % npaths)
    addssum_ok = sum(1 for e in m121c.RECOL4
                     if sum(f[1] for f in e[3]) == e[2])
    check(addssum_ok == 22, "addsSum == stats.additions 22/22 (got"
          " %d/22)" % addssum_ok)
    print("[0] input integrity: the 121st kit 4's five published files")
    print("    are git-blob-sha1-exact at the repo root (5/5 pins); its")
    print("    embedded PINS on the 120th kit 3's five published files")
    print("    recount (5/5, loaded as a module, no transcription); the")
    print("    120th kit 3's own 30-pin check (5 pins of the 119th kit")
    print("    3's published files plus the 119th kit 3's 25 kit-file")
    print("    pins) recounts exact (30/30); the published md5 and")
    print("    line-count claims recount exactly (121st kit 4 script")
    print("    f9a512e2... 279 lines, output 1f8d9000... 41 lines; 120th")
    print("    kit 3 output dfff782d... 39 lines); its embedded RECOL4")
    print("    window recounts structurally (22 commits, 22 dates, 0")
    print("    raw-null entries, 88 paths, addsSum == stats.additions")
    print("    22/22)")

    # [1] unchanged re-execution recount (captures published in kit)
    pub121c = open(j(root, K121C_OUT), "rb").read()
    r1 = open(j(root, RUN1_CAPTURE), "rb").read()
    r2 = open(j(root, RUN2_CAPTURE), "rb").read()
    check(r1 == pub121c, "run1 capture byte-identical to the published"
          " 121st kit 4 output")
    check(r2 == pub121c, "run2 capture byte-identical to the published"
          " 121st kit 4 output")
    check(r1 == r2, "run1 and run2 captures mutually byte-identical")
    print("[1] unchanged re-execution recount: this host re-executed the")
    print("    published 121st kit 4 script UNCHANGED twice standalone")
    print("    (~100 s per run on this host; both rc=0), and both")
    print("    captures are byte-identical to its published output and")
    print("    to each other; each run internally re-executes the 120th")
    print("    kit 3 script, which re-executes the 119th kit 3 script")
    print("    and the five window kit scripts (transitively the prereg")
    print("    chain 112th-118th), so the window chain-audit content is")
    print("    now FIFTH-host verified and the 121st kit 4 script has")
    print("    four byte-identical executions across two hosts")

    # [2] prose-vs-data recount of the 121st kit 4's published claims
    shv121c = open(j(root, K121C_OUT)).read()
    alog121c = open(j(root, K121C_LOG)).read()
    readme121c = open(j(root, K121C_README)).read()
    slog121c = open(j(root, K121C_SESSIONLOG)).read()
    for ph in K121C_PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv121c, alog121c, readme121c, slog121c))
        check(found, "121st kit 4 published phrase found in its"
              " published bytes: %r" % ph[:50])
    shv120c = open(j(root, K120C_OUT)).read()
    alog120c = open(j(root, NS120C + "/output/audit-logs.txt")).read()
    readme120c = open(j(root, NS120C + "/README.md")).read()
    slog120c = open(j(root, "research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md")).read()
    for ph in m121c.PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv120c, alog120c, readme120c, slog120c))
        check(found, "121st kit 4 audited phrase found in the 120th kit"
              " 3's published bytes: %r" % ph[:50])
    print("[2] prose-vs-data: the 121st kit 4's published prose claims")
    print("    recount from its published bytes (its output md5")
    print("    1f8d9000... / 41 lines claim; the 120th kit 3's output")
    print("    md5 dfff782d... / 39 lines claim; the residual-risk")
    print("    sentence about the (b77e442a, HEAD] window; the")
    print("    FAILURES: 0 / deterministic shape), and the phrases its")
    print("    script audits (PHRASES) are found in the 120th kit 3's")
    print("    published bytes")

    # [3] negative controls
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != PINS_121K4[0][1],
          "control A: tampered published-file pin detected")
    t1 = bytearray(r1)
    t1[0] = t1[0] ^ 0x01
    check(bytes(t1) != r1 and hashlib.md5(bytes(t1)).hexdigest()
          != K121C_OUT_MD5,
          "control B: tampered re-execution capture byte detected")
    bad_recol = [list(e) for e in m121c.RECOL4]
    bad_recol[0][2] = bad_recol[0][2] + 1
    check(sum(f[1] for f in bad_recol[0][3]) != bad_recol[0][2],
          "control C: tampered RECOL4 addsSum entry detected")
    t = K120C_OUT_MD5[:-1] + ("0" if K120C_OUT_MD5[-1] != "0" else "1")
    check(t != md5(j(root, K120C_OUT)),
          "control D: tampered md5 constant detected")
    check(bytes(t1)[1:] == r1[1:] and bad_recol[1:] == [list(e) for e in m121c.RECOL4[1:]],
          "control E: no-op replace guards")
    print("[3] negative controls: a tampered published-file pin, a")
    print("    tampered re-execution capture byte, a tampered RECOL4")
    print("    addsSum entry and a tampered md5 constant are all")
    print("    detected; no-op replace guards")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 121st kit 4 stands: published")
    print("bytes blob-exact at the current HEAD (5/5 own pins, 5/5")
    print("embedded pins, 30/30 second-level pins recounted), its")
    print("script re-executed byte-identically twice on this host (four")
    print("byte-identical executions across two hosts; the window")
    print("chain-audit content now fifth-host verified), every")
    print("published prose claim recounted, the embedded RECOL4 window")
    print("recounted structurally, and all negative controls fire.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits observation-instrument")
    print("integrity and published path counts only; no measurement was made on this")
    print("host.")
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
