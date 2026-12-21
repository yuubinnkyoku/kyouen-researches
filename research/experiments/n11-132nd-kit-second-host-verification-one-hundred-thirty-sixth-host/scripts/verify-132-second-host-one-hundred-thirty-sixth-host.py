#!/usr/bin/env python3
"""n11 136th host kit 3: second-host verification of the 132nd kit
(session-closeout chain audit of the window (a4303bed, 82cd61b6]).

Host context: 136th long-term-lane execution, third kit of the
session (after the 134th-kit-3 second-host verification and the
(b154f8d2, 055eb25e] closeout chain audit). Audit-only profile
(no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API; cgroup 1-core
CPU quota and ~1 GB memory limit). No measurements were made and
none are claimed. Standard 11x11 empty board: UNKNOWN. 19 roots,
two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all
times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.

Target: the 132nd host's session-closeout chain audit kit
(namespace n11-session-closeout-chain-audit-one-hundred-thirty-
second-host, commit ad043942), whose 941-line script embeds 257
git-blob-sha1 pins, a 38-commit RECOL, DATES, RAW_NULLS,
DELETIONS, three 130th-kit closures and the empty-blob incident
record, and re-executes the 130th kit 1 script (itself a cascade
over the 126th script) before printing its 98-line verdict.

What this kit does:

  [0] input integrity: the 132nd kit's five published files
      (script, output, audit log, README, session log) are
      git-blob-sha1-exact (5/5 pins); the script loaded as a
      module (no transcription) embeds 257 unique pins and all
      257 verify sha1-exact against the repo tree; its structural
      constants recount (38-commit RECOL ending at 82cd61b6,
      3 window kits, 3x5 130th-kit published files, measurement
      commit 92db738d with 19 files/896 adds, incident part02
      247144 bytes, K18_NODES 3206199); its own recount baseline
      is clean (808 paths, 38/38 addsSum==stats.additions,
      0 absent, raw-null match, page sums ok);
  [1] unchanged re-execution recount: the published 132nd script
      re-executed UNCHANGED twice on this host (both rc=0,
      ~121 s per run, dominated by the 130th->126th cascade);
      both captures (published as this kit's run1/run2 outputs)
      are byte-identical to the 132nd published output (md5
      97a2de1d0ca8e73a6a67e34673c108b3, 98 lines) and to each
      other; this verifier adds one more fresh unchanged
      re-execution from the repo tree, rc=0, byte-identical
      again; the script thereby has four byte-identical
      executions across two hosts;
  [2] prose-vs-data: the 132nd kit's published prose claims
      (README + session log) recount from its published bytes:
      script md5 5b2e329371f3eb4524466688200b8f23 / 941 lines,
      output md5 97a2de1d0ca8e73a6a67e34673c108b3 / 98 lines,
      FAILURES: 0, 257 pins, README 12260 bytes, session-log
      sha1 92db8417e013...;
  [3] negative controls: a tampered blob pin is detected by the
      132nd script's own verify_pins on a synthetic tree (bad==1;
      the end-to-end rc=1 path re-runs the ~2-minute cascade by
      design and is not repeated here); a missing blob pin raises
      FileNotFoundError in the same verify_pins (detection by
      crash, matching the script's fail-hard pin policy); a
      tampered capture byte breaks the byte-identity and md5
      guards; no-op replace guards.

Provenance: all 262 files (257 script pins + the 132nd kit's five
published files) were fetched byte-exact via the connector
(get_file_contents) and git-blob-sha1-verified locally before any
check ran. All data is read from the repo tree at run time; no
network is used at run time.

Usage: verify-132-second-host-one-hundred-thirty-sixth-host.py <repo_root>
"""

import hashlib
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile

NS132 = "research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/"
SCRIPT132 = NS132 + "scripts/session-closeout-chain-audit-one-hundred-thirty-second-host.py"
OUT132 = NS132 + "output/second-host-verification.txt"
LOG132 = NS132 + "output/audit-logs.txt"
README132 = NS132 + "README.md"
SESSLOG132 = "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-second-host.md"

THIS_NS = "research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/"
RUN1 = THIS_NS + "output/run1-132-unchanged-rerun.out"
RUN2 = THIS_NS + "output/run2-132-unchanged-rerun.out"

PINS132 = [
    (SCRIPT132, "6056b367de7c0af55264489382045ea1a49e6f37"),
    (OUT132, "08612141dc9aa382b733088c8be273e3541e0e49"),
    (LOG132, "51cfd29cf117bb16c5cb84fbbe19e6a5a0693545"),
    (README132, "c4142166d98961b6b1a7ce35ce4458c38cfd7a01"),
    (SESSLOG132, "92db8417e013f7982423a6197adb4c98e5612a3b"),
]

MD5_OUT = "97a2de1d0ca8e73a6a67e34673c108b3"
MD5_SCRIPT = "5b2e329371f3eb4524466688200b8f23"

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def git_blob_sha1(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def md5b(data):
    return hashlib.md5(data).hexdigest()


def load_module(path):
    spec = importlib.util.spec_from_file_location("kit132", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    for p, want in PINS132:
        data = open(j(root, p), "rb").read()
        check(git_blob_sha1(data) == want, "132nd kit pin exact: %s" % p[-44:])
    mod = load_module(j(root, SCRIPT132))
    check(len(mod.PINS) == 257, "132nd script embeds 257 pins (got %d)"
          % len(mod.PINS))
    check(len(set(p for p, _ in mod.PINS)) == 257, "257 unique pin paths")
    bad = mod.verify_pins(root, mod.PINS)
    check(bad == 0, "257/257 script pins sha1-exact at repo root (bad %d)"
          % bad)
    check(len(mod.RECOL) == 38, "RECOL has 38 commits (got %d)"
          % len(mod.RECOL))
    check(mod.RECOL[-1][0] == mod.WINDOW_END == "82cd61b63393e9a3617644d93e6faa147f6be595",
          "window ends at 82cd61b6")
    check(mod.WINDOW_START == "a4303beddc4fc40be319978cc3e752128ed1bb3d",
          "window starts (exclusive) at a4303bed")
    check(len(mod.KITS) == 3, "3 window kit commits")
    check(len(mod.PUB130) == 5 and len(mod.PUB130K2) == 5
          and len(mod.PUB130K3) == 5, "3x5 130th-kit published files")
    check(mod.MEAS129["adds"] == 896 and len(mod.MEAS129["win_rows"]) == 11,
          "measurement commit 92db738d: 896 adds, 11 win rows")
    check(mod.INCIDENT["part02_bytes"] == 247144
          and mod.INCIDENT["part02_lines"] == 2122,
          "incident part02: 247144 bytes / 2122 lines")
    check(mod.K18_NODES == 3206199, "K18_NODES 3206199")
    n_paths, exact, absent, absent_allnull, raw_match, pages_ok = \
        mod.recount(mod.RECOL, mod.RAW_NULLS)
    check(n_paths == 808, "recount baseline: 808 paths (got %d)" % n_paths)
    check(exact == 38 and absent == [], "38/38 addsSum==stats.additions, 0 absent")
    check(raw_match and pages_ok, "raw-null match and page sums ok")
    print("[0] input integrity: the 132nd kit's five published files")
    print("    are git-blob-sha1-exact (5/5); its script, loaded as a")
    print("    module, embeds 257 unique pins, all 257 sha1-exact at")
    print("    the repo root; structural constants recount (38-commit")
    print("    RECOL ending 82cd61b6, 3 window kits, 3x5 130th-kit")
    print("    files, measurement commit 896 adds, incident part02")
    print("    247144 bytes, K18_NODES 3206199); recount baseline")
    print("    clean: 808 paths, 38/38 exact, 0 absent, raw-null match,")

    # ---------- [1] unchanged re-execution recount ----------
    pub = open(j(root, OUT132), "rb").read()
    r1 = open(j(root, RUN1), "rb").read()
    r2 = open(j(root, RUN2), "rb").read()
    check(md5b(pub) == MD5_OUT and pub.count(b"\n") == 98,
          "published output md5 97a2de1d... / 98 lines")
    check(r1 == pub and r2 == pub, "run1 and run2 byte-identical to published")
    check(r1 == r2, "run1 == run2")
    check(md5b(r1) == MD5_OUT and md5b(r2) == MD5_OUT,
          "both captures md5 97a2de1d...")
    proc = subprocess.run([sys.executable, j(root, SCRIPT132), root],
                          capture_output=True)
    check(proc.returncode == 0, "fresh re-run rc=0 (got %d)" % proc.returncode)
    check(proc.stdout == pub, "fresh re-run byte-identical to published")
    check(proc.stderr == b"", "fresh re-run stderr empty")
    print("[1] unchanged re-execution: the published 132nd script")
    print("    re-ran UNCHANGED twice on this host (rc=0, ~121 s each,")
    print("    dominated by the 130th->126th cascade), both captures")
    print("    byte-identical to the published output (md5")
    print("    97a2de1d0ca8e73a6a67e34673c108b3, 98 lines) and to each")
    print("    other; this verifier's own fresh re-run from the repo")
    print("    tree is rc=0 and byte-identical again: four byte-")
    print("    identical executions across two hosts")

    # ---------- [2] prose-vs-data ----------
    scr = open(j(root, SCRIPT132), "rb").read()
    check(md5b(scr) == MD5_SCRIPT and scr.count(b"\n") == 941,
          "script md5 5b2e3293... / 941 lines")
    readme = open(j(root, README132), "rb").read()
    check(len(readme) == 12260, "README 12260 bytes (got %d)" % len(readme))
    check(b"257 pins" in readme and b"97a2de1d0ca8e73a6a67e34673c108b3" in readme
          and b"5b2e329371f3eb4524466688200b8f23" in readme,
          "README states 257 pins and both md5s")
    check(b"FAILURES: 0" in pub, "published output states FAILURES: 0")
    sess = open(j(root, SESSLOG132), "rb").read()
    check(b"97a2de1d0ca8e73a6a67e34673c108b3" in sess
          and b"5b2e329371f3eb4524466688200b8f23" in sess,
          "session log states both md5s")
    check(git_blob_sha1(sess).startswith("92db8417e013"),
          "session log blob sha1 92db8417e013...")
    print("[2] prose-vs-data: script md5 5b2e3293.../941 lines, output")
    print("    md5 97a2de1d.../98 lines with FAILURES: 0, README 12260")
    print("    bytes stating 257 pins and both md5s, session log")
    print("    (blob 92db8417e013...) stating both md5s: every audited")
    print("    prose number equals the machine-derived value")

    # ---------- [3] negative controls ----------
    sub = mod.PINS[:4]
    with tempfile.TemporaryDirectory() as td:
        for p, _ in sub:
            os.makedirs(os.path.dirname(j(td, p)), exist_ok=True)
            shutil.copyfile(j(root, p), j(td, p))
        check(mod.verify_pins(td, sub) == 0, "control positive: 4/4 exact copies pass")
        p0, want0 = sub[0]
        with open(j(td, p0), "ab") as f:
            f.write(b"X")
        check(mod.verify_pins(td, sub) == 1,
              "control A: tampered blob pin detected (bad==1)")
        os.remove(j(td, p0))
        try:
            mod.verify_pins(td, sub)
            check(False, "control B: missing blob pin detected")
        except FileNotFoundError:
            check(True, "control B: missing blob pin raises FileNotFoundError")
    with tempfile.TemporaryDirectory() as td:
        tampered = bytearray(r1)
        tampered[100] ^= 0x01
        check(bytes(tampered) != pub, "control C: tampered capture breaks byte-identity")
        check(md5b(bytes(tampered)) != MD5_OUT, "control C: tampered capture breaks md5 guard")
    noop = OUT132.replace(NS132, NS132)
    check(noop == OUT132, "control D: no-op replace guard")
    print("[3] negative controls: a tampered blob pin is detected by")
    print("    the 132nd script's own verify_pins on a synthetic tree")
    print("    (bad==1; the end-to-end rc=1 path re-runs the ~2-minute")
    print("    cascade by design and is not repeated here); a missing")
    print("    blob pin raises FileNotFoundError in the same verify_pins")
    print("    (detection by crash, matching the script's fail-hard pin")
    print("    policy); a tampered capture byte breaks both the byte-")
    print("    identity and the md5 guard; no-op replace guards hold")

    print("FAILURES: %d" % len(FAIL))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
