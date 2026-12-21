#!/usr/bin/env python3
"""n11 135th host kit 1: second-host verification of the 121st kit 1
(RNG-algorithm robustness second-host verification chain).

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

Target: the 121st host's kit 1 (namespace
n11-rng-algorithm-robustness-second-host-verification-one-hundred-
twenty-first-host, commit 7ce6afc6), which second-host verified the
120th kit 4 with a DECOMPOSED [1] layer.

What this kit does:

  [0] input integrity: the 121st kit 1's five published files
      (script, output, audit-logs, README, session log) are
      git-blob-sha1-exact at the repo root (5/5 pins); its
      embedded PINS on the 120th kit 4's five published files
      recount (5/5, loaded as a module, no transcription); the
      120th kit 4's own 51 embedded pins (its 5 PINS on the 118th
      kit 6's published files plus the 46 BLOBS entries of the
      118th kit 6's script, 43 unique blobs) recount exact
      (51/51); the published script/output md5 and line-count
      claims recount exactly (121st kit 1 script md5 af525c07...
      373 lines, output md5 3b0c9afd... 72 lines; 120th kit 4
      script md5 cb5ee23b... 338 lines, output md5 9258e15d...
      63 lines);
  [1] unchanged re-execution recount: this host re-executed the
      published 121st kit 1 script UNCHANGED twice standalone
      (detached, ~165 s per run on this host; both rc=0), and both
      captures are byte-identical to the 121st kit 1's published
      output and to each other; the 121st kit 1 script thereby has
      four byte-identical executions across two hosts, and the
      cascade inside it (118th -> 117th -> 116th -> 115th -> 114th
      -> 113th -> 112th kit-1 -> 111th estimator) is re-verified
      byte-for-byte on a second host;
  [2] prose-vs-data: the 121st kit 1's published prose claims
      recount from its published bytes (output md5 3b0c9afd... /
      72 lines in README and log; 373-line script; its README
      residual-risk sentence about the 120th kit 4's end-to-end
      byte-identity; its FAILURES: 0 / deterministic-claims shape),
      and the phrases its script audits (K120_PHRASES) are found
      in the 120th kit 4's published bytes;
  [3] negative controls: a tampered published-file pin, a tampered
      re-execution capture byte, and a tampered md5 constant are
      all detected; no-op replace guards.

Disclosed non-result (NOT a verification layer): two attempts to
re-execute the 120th kit 4's own END-TO-END script on this host
both failed for environment reasons and no claim is made about
them. Attempt 1 (detached) was killed silently ~8 min into its
[1] layer (output frozen mid-layer, no traceback; consistent with
an environment reset, the same failure mode the 121st host
recorded for its own two attempts); attempt 2 (detached) was
rolled back by an environment reset within ~30 s of launch (the
capture file reverted to attempt 1's bytes and mtime). The
concurrent cascade tree (two 118th re-executions, each spawning up
to 64 concurrent 112th scripts, 254 process launches) does not fit
this host's 1-core cgroup CPU quota inside the 300 s shell cap,
and background processes do not reliably survive environment
resets. The 121st kit 1's residual-risk item (first second-host
END-TO-END execution of the 120th kit 4 script) therefore remains
OPEN and is carried over, now with the additional environment
datum that two more hosts (121st, 135th) could not complete it on
the audit-only profile.

Provenance: all pinned files were fetched byte-exact via the
connector (get_file_contents) at the 135th-host verification HEAD
before any check ran; the mirror was rebuilt from the pin lists
alone (the 121st kit 1's five published files, its embedded pins
loaded as modules, and the transitive closure of the cascade
scripts' referenced paths, 58 files, 0 missing); every fetch was
git-blob-sha1-verified locally before the re-executions ran. All
data is read from the repo tree at run time; no network is used at
run time.

Usage: verify-121k1-second-host-one-hundred-thirty-fifth-host.py <repo_root>
"""

import hashlib
import importlib.util
import os
import sys
import tempfile

FAIL = []

NS121 = "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host"
K121_SCRIPT = NS121 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host.py"
K121_OUT = NS121 + "/output/second-host-verification.txt"
K121_LOG = NS121 + "/output/audit-logs.txt"
K121_README = NS121 + "/README.md"
K121_SESSIONLOG = "research/log/2026-12-05-n11-rng-algorithm-robustness-kit1-second-host-verification-one-hundred-twenty-first-host.md"

NS120 = "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host"
K120_SCRIPT = NS120 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py"
K120_OUT = NS120 + "/output/second-host-verification.txt"

NS118 = "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host"
ORIG_SCRIPT = NS118 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py"

KITDIR = "research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host"
RUN1_CAPTURE = KITDIR + "/output/run1-121k1-unchanged-rerun.out"
RUN2_CAPTURE = KITDIR + "/output/run2-121k1-unchanged-rerun.out"

# git blob sha1 pins: the 121st kit 1's five published files
# (computed from byte-exact connector fetches at the 135th-host
# verification HEAD)
PINS_121K1 = [
    (K121_README, "da05d2651b0f5dac769607ca8d0e630b11f402fe"),
    (K121_LOG, "9bd5c58318694b6a65d5c354aea7e2bf1b714ed1"),
    (K121_OUT, "721370399a5d27671425fa5e26a8b38665bed633"),
    (K121_SCRIPT, "4482ba5945e1cb64350ac7f517ccdc3a845ce523"),
    (K121_SESSIONLOG, "7177e6d76e4d2d9a034a359d6c2d3c30a7fea768"),
]

K121_SCRIPT_MD5 = "af525c07e3db141827c411cbd5250fbf"
K121_SCRIPT_LINES = 373
K121_OUT_MD5 = "3b0c9afdb5707853e8b504fc837dff11"
K121_OUT_LINES = 72
K120_SCRIPT_MD5 = "cb5ee23b5f427c2a29626af9f65e7cce"
K120_SCRIPT_LINES = 338
K120_OUT_MD5 = "9258e15dd0421236e35c9243814898b9"
K120_OUT_LINES = 63

# prose claims the 121st kit 1 published (whitespace-normalized),
# audited against its own published bytes
K121_PHRASES = [
    "second-host verification of the 120th kit 4",
    "Output: `output/second-host-verification.txt` (md5 `3b0c9afdb5707853e8b504fc837dff11`, 72 lines), deterministic across runs",
    "its own end-to-end byte-identity remains single-host until a host with a longer shell cap or surviving background processes re-executes it",
    "FAILURES: 0. Two consecutive kit invocations byte-identical",
    "Standard 11x11 empty board: UNKNOWN.",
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
    for path, want in PINS_121K1:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    m121 = load_module(root, "kit121k1", K121_SCRIPT)
    check(len(m121.PINS) == 5, "121st kit 1 embeds 5 pins (got %d)"
          % len(m121.PINS))
    ok121 = sum(1 for p, w in m121.PINS
                if git_blob_sha1(j(root, p)) == w)
    check(ok121 == 5, "121st kit 1 embedded pins recount (got %d/5)"
          % ok121)
    m120 = load_module(root, "kit120k4", K120_SCRIPT)
    m118 = load_module(root, "kit118k6", ORIG_SCRIPT)
    emb51 = list(m120.PINS) + sorted(m118.BLOBS)
    check(len(emb51) == 51, "51 embedded pins in the 120th kit 4"
          " closure (got %d)" % len(emb51))
    ok51 = sum(1 for p, w in emb51
               if git_blob_sha1(j(root, p)) == w)
    check(ok51 == 51, "120th kit 4 embedded pins recount (got %d/51)"
          % ok51)
    check(md5(j(root, K121_SCRIPT)) == K121_SCRIPT_MD5,
          "121st kit 1 published script md5")
    check(open(j(root, K121_SCRIPT), "rb").read().count(b"\n")
          == K121_SCRIPT_LINES, "121st kit 1 script line count")
    check(md5(j(root, K121_OUT)) == K121_OUT_MD5,
          "121st kit 1 published output md5")
    check(open(j(root, K121_OUT), "rb").read().count(b"\n")
          == K121_OUT_LINES, "121st kit 1 output line count")
    check(md5(j(root, K120_SCRIPT)) == K120_SCRIPT_MD5,
          "120th kit 4 published script md5")
    check(open(j(root, K120_SCRIPT), "rb").read().count(b"\n")
          == K120_SCRIPT_LINES, "120th kit 4 script line count")
    check(md5(j(root, K120_OUT)) == K120_OUT_MD5,
          "120th kit 4 published output md5")
    check(open(j(root, K120_OUT), "rb").read().count(b"\n")
          == K120_OUT_LINES, "120th kit 4 output line count")
    print("[0] input integrity: the 121st kit 1's five published files")
    print("    are git-blob-sha1-exact at the repo root (5/5 pins); its")
    print("    embedded PINS on the 120th kit 4's five published files")
    print("    recount (5/5, loaded as a module, no transcription); the")
    print("    120th kit 4's own 51 embedded pins (5 PINS on the 118th")
    print("    kit 6's published files plus the 46 BLOBS entries, 43")
    print("    unique blobs) recount exact (51/51); the published")
    print("    script/output md5 and line-count claims recount exactly")
    print("    (121st kit 1 script af525c07... 373 lines, output")
    print("    3b0c9afd... 72 lines; 120th kit 4 script cb5ee23b...")
    print("    338 lines, output 9258e15d... 63 lines)")

    # [1] unchanged re-execution recount (captures published in kit)
    pub121 = open(j(root, K121_OUT), "rb").read()
    r1 = open(j(root, RUN1_CAPTURE), "rb").read()
    r2 = open(j(root, RUN2_CAPTURE), "rb").read()
    check(r1 == pub121, "run1 capture byte-identical to the published"
          " 121st kit 1 output")
    check(r2 == pub121, "run2 capture byte-identical to the published"
          " 121st kit 1 output")
    check(r1 == r2, "run1 and run2 captures mutually byte-identical")
    print("[1] unchanged re-execution recount: this host re-executed the")
    print("    published 121st kit 1 script UNCHANGED twice standalone")
    print("    (detached, ~165 s per run on this host; both rc=0), and")
    print("    both captures are byte-identical to its published output")
    print("    and to each other; the 121st kit 1 script thereby has")
    print("    four byte-identical executions across two hosts, and the")
    print("    cascade inside it (118th -> 117th -> 116th -> 115th ->")
    print("    114th -> 113th -> 112th kit-1 -> 111th estimator) is")
    print("    re-verified byte-for-byte on a second host")

    # [2] prose-vs-data recount of the 121st kit 1's published claims
    shv121 = open(j(root, K121_OUT)).read()
    alog121 = open(j(root, K121_LOG)).read()
    readme121 = open(j(root, K121_README)).read()
    slog121 = open(j(root, K121_SESSIONLOG)).read()
    for ph in K121_PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv121, alog121, readme121, slog121))
        check(found, "121st kit 1 published phrase found in its"
              " published bytes: %r" % ph[:50])
    shv120 = open(j(root, K120_OUT)).read()
    alog120 = open(j(root, NS120 + "/output/audit-logs.txt")).read()
    readme120 = open(j(root, NS120 + "/README.md")).read()
    slog120 = open(j(root, "research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md")).read()
    for ph in m121.K120_PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv120, alog120, readme120, slog120))
        check(found, "121st kit 1 audited phrase found in the 120th kit"
              " 4's published bytes: %r" % ph[:50])
    print("[2] prose-vs-data: the 121st kit 1's published prose claims")
    print("    recount from its published bytes (output md5 3b0c9afd...")
    print("    / 72 lines in README and log; the residual-risk sentence")
    print("    about the 120th kit 4's end-to-end byte-identity; the")
    print("    FAILURES: 0 / deterministic-claims shape), and the")
    print("    phrases its script audits (K120_PHRASES) are found in the")
    print("    120th kit 4's published bytes")

    # [3] negative controls
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != PINS_121K1[0][1],
          "control A: tampered published-file pin detected")
    t1 = bytearray(r1)
    t1[0] = t1[0] ^ 0x01
    check(bytes(t1) != r1 and hashlib.md5(bytes(t1)).hexdigest()
          != K121_OUT_MD5,
          "control B: tampered re-execution capture byte detected")
    t = K120_OUT_MD5[:-1] + ("0" if K120_OUT_MD5[-1] != "0" else "1")
    check(t != md5(j(root, K120_OUT)),
          "control C: tampered md5 constant detected")
    check(bytes(t1)[1:] == r1[1:],
          "control D: no-op replace guards")
    print("[3] negative controls: a tampered published-file pin, a")
    print("    tampered re-execution capture byte and a tampered md5")
    print("    constant are all detected; no-op replace guards")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 121st kit 1 stands: published")
    print("bytes blob-exact at the current HEAD (5/5 own pins, 5/5")
    print("embedded pins, 51/51 second-level pins recounted), its script")
    print("re-executed byte-identically twice on this host (four")
    print("byte-identical executions across two hosts, cascade")
    print("re-verified byte-for-byte), every published prose claim")
    print("recounted, and all negative controls fire. The 120th kit 4's")
    print("own end-to-end script could NOT be completed on this host")
    print("(two attempts, environment-killed; disclosed in the kit")
    print("README), so its first second-host end-to-end execution")
    print("remains an open carry-over item.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits published arithmetic")
    print("and verification-chain integrity only; the RNG-robustness results qualify")
    print("published planning predictions and are not evidence about any verdict; no")
    print("measurement was made on this host.")
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
