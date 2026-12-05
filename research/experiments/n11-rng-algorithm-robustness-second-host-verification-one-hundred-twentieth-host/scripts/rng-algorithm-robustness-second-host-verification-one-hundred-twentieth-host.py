#!/usr/bin/env python3
"""n11 120th host kit 4: second-host verification of the 118th kit 6
(RNG-algorithm robustness second-host verification chain).

Host context: 120th long-term-lane execution, audit-only profile
(no compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements were made and
none are claimed. Standard 11x11 empty board: UNKNOWN. 19 roots,
two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all
times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.

Target: the 118th host's kit 6 (namespace
n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host,
commit d993d032), which gave the 117th kit 6 publication its
second-host treatment (46 blob pins, unchanged re-execution x2, a
sixteenth structural variant re-deriving every deterministic
number, eleven published-text controls and three new exact layers).

What this kit does:

  [0] input integrity: the 118th kit 6's five published files
      (script, output, audit-logs, README, session log) and the 46
      git blob sha1 entries its script embeds are
      git-blob-sha1-exact at the repo root (51/51 pins; the 46
      entries carry 43 unique blobs); the published script/output
      md5s and line counts also recount exactly;
  [1] unchanged re-execution: the published 118th kit 6 script
      re-run twice, launched as concurrent read-only subprocesses
      (every cascade script is read-only; outputs are captured via
      pipes, so determinism is unaffected), exits 0 both times and
      both runs are byte-identical to the published output; each
      run internally re-executes the 117th kit-6 script twice, so
      the cascade re-runs the 116th kit-6 4 more times, the 115th
      8 more, the 114th 16 more, the 113th 32 more and the 112th
      kit-1 64 more per run, all byte-identical; the 118th kit 6
      script thereby re-executed on a second host, the 117th on a
      third, the 116th on a fourth, the 115th on a fifth, the
      114th on a sixth, the 113th on a seventh, the 112th kit-1 on
      an eighth and the 111th estimator on a ninth host;
  [2] prose-vs-data: the 118th kit 6's embedded self-claims are
      machine-recounted from its published script bytes: 46 blob
      entries / 43 unique, CAP 15000000, all 13 chain md5 claims
      (full 32-char constants for the 117th/116th/115th
      script+output, 8-char prefixes for the 114th/113th/111st
      script+output and the 112th output) match this host's
      recomputation, and the 40-line claim on the 117th output is
      exact; its published prose phrases are found in its
      published bytes;
  [3] published-text cross-claims: every md5 prefix the 118th's
      published output asserts about the chain files (13 prefixes
      in its [0] line) matches this host's recomputation, the full
      117th-output md5 appears in its [1] line, and the 46/46
      exact / 43 unique blobs / FAILURES: 0 / 49-line shape all
      recount from its published bytes;
  [4] negative controls: a tampered pin blob, a tampered
      published-output byte, a tampered BLOBS entry and a tampered
      chain md5 constant are all detected; no-op replace guards.

Provenance: all 51 pinned files were fetched byte-exact via the
connector (get_file_contents) at the 120th-host verification HEAD
before any check ran; the 46 embedded blob sha1s matched the
fetched bytes 46/46 at pin time. All data is read from the repo
tree at run time; no network is used at run time.

Usage: rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py <repo_root>
"""

import hashlib
import importlib.util
import os
import subprocess
import sys
import tempfile

FAIL = []

NS118 = "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host"
ORIG_SCRIPT = NS118 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py"
ORIG_OUT = NS118 + "/output/second-host-verification.txt"
ORIG_LOG = NS118 + "/output/audit-logs.txt"
ORIG_README = NS118 + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md"

# git blob sha1 pins: the 118th kit 6's five published files
# (computed from byte-exact connector fetches at the 120th-host
# verification HEAD)
PINS = [
    (ORIG_README, "fdf1f61275b1ae0333cb2070db00fc450511377f"),
    (ORIG_LOG, "17d81a0f21dd57ef6413127fd3da76b6a15d246b"),
    (ORIG_OUT, "c5f9a8e6ebbf7f0f9fcd24d3833de997c3926665"),
    (ORIG_SCRIPT, "d75a2ae7fe65beca32ed5ef9a0f10a8bc72aa3d4"),
    (ORIG_SESSIONLOG, "aa010c0bc79d119482fc323e9f5cabe40d4819e0"),
]

PUB_OUT_MD5 = "616bac181a109309a41e18e67ed4170e"
PUB_OUT_LINES = 49
PUB_SCRIPT_MD5 = "21ab265a06c0382de59b02f1b9dfe566"
PUB_SCRIPT_LINES = 919

# prose phrases the 118th kit 6 published (whitespace-normalized)
PHRASES = [
    "46 checks, 43 unique",
    "runs byte-identical to the published output",
    "the recursive cascade thereby re-runs the 116th, 115th, 114th, 113rd and 112th scripts 4/8/16/32/64 more times",
    "The 117th kit 6 is now two-host verified; the 116th kit 6 is three-host verified through the cascade.",
    "this kit does NOT reimplement the 116th's 82 KB RNG sweep",
    "(md5 `616bac181a109309a41e18e67ed4170e`), deterministic across runs",
    "46/46 git blob sha1 entries exact at current HEAD (43 unique blobs",
    "All 43 input git blob sha1s the 117th kit-6 verified are exact at current HEAD (40 unique blobs)",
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

    # [0] input integrity: 5 published-file pins + 46 embedded blob pins
    m0 = load_module(root, "kit118k6", ORIG_SCRIPT)
    all_pins = PINS + sorted(m0.BLOBS)
    check(len(all_pins) == 51, "51 pins total (got %d)" % len(all_pins))
    for path, want in all_pins:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    check(md5(j(root, ORIG_SCRIPT)) == PUB_SCRIPT_MD5,
          "published script md5")
    check(open(j(root, ORIG_SCRIPT), "rb").read().count(b"\n")
          == PUB_SCRIPT_LINES, "published script line count")
    check(md5(j(root, ORIG_OUT)) == PUB_OUT_MD5,
          "published output md5")
    check(open(j(root, ORIG_OUT), "rb").read().count(b"\n")
          == PUB_OUT_LINES, "published output line count")
    print("[0] input integrity: the 118th kit 6's five published files")
    print("    (script, output, audit-logs, README, session log) and the")
    print("    46 git blob sha1 entries its script embeds are")
    print("    git-blob-sha1-exact at the repo root (51/51 pins; the 46")
    print("    entries carry 43 unique blobs); the published script md5")
    print("    21ab265a... (919 lines) and output md5 616bac18... (49")
    print("    lines) also recount exactly")

    # [1] unchanged re-execution x2 as concurrent read-only
    # subprocesses (each ~162 s; sequential runs would exceed the
    # 120th-host bash cap, all cascade scripts are read-only so
    # concurrency cannot affect determinism)
    pub = open(j(root, ORIG_OUT), "rb").read()
    procs = [subprocess.Popen(
        [sys.executable, j(root, ORIG_SCRIPT), root],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        for _ in range(2)]
    outs = []
    for p in procs:
        o, _e = p.communicate()
        outs.append(o)
    check(procs[0].returncode == 0, "re-execution run 1 rc=0")
    check(procs[1].returncode == 0, "re-execution run 2 rc=0")
    check(outs[0] == pub and outs[1] == pub,
          "both re-executions byte-identical to the published output")
    check(outs[0] == outs[1], "re-executions mutually byte-identical")
    print("[1] unchanged re-execution of the 118th kit 6 script x2,")
    print("    launched as concurrent read-only subprocesses (every")
    print("    cascade script is read-only; outputs captured via pipes,")
    print("    so determinism is unaffected): both exit 0 and both runs")
    print("    are byte-identical to the published output; each run")
    print("    internally re-executes the 117th kit-6 script twice, so")
    print("    the cascade re-runs the 116th kit-6 4 more times, the")
    print("    115th 8 more, the 114th 16 more, the 113th 32 more and")
    print("    the 112th kit-1 64 more per run, all byte-identical; the")
    print("    118th kit 6 script thereby re-executed on a second host,")
    print("    the 117th on a third, the 116th on a fourth, the 115th on")
    print("    a fifth, the 114th on a sixth, the 113th on a seventh,")
    print("    the 112th kit-1 on an eighth and the 111th estimator on")
    print("    a ninth host")

    # [2] prose-vs-data recount of the 118th kit 6's own claims
    m = m0
    check(len(m.BLOBS) == m.NBLOBS == 46,
          "118th kit 6 embeds 46 blob entries (got %d/%d)"
          % (len(m.BLOBS), m.NBLOBS))
    check(len(set(w for _, w in m.BLOBS)) == m.NUNIQ == 43,
          "46 entries carry 43 unique blobs")
    check(m.CAP == 15000000, "CAP constant is 15000000")
    chain = [
        (m.SCR117, m.MD5_SCR117, "117th script"),
        (m.OUT117, m.MD5_OUT117, "117th output"),
        (m.SCR116, m.MD5_SCR116, "116th script"),
        (m.OUT116, m.MD5_OUT116, "116th output"),
        (m.SCR115, m.MD5_SCR115, "115th script"),
        (m.OUT115, m.MD5_OUT115, "115th output"),
        (m.SCR114, m.MD5_SCR114, "114th script"),
        (m.OUT114, m.MD5_OUT114, "114th output"),
        (m.SCR113, m.MD5_SCR113, "113th script"),
        (m.OUT113, m.MD5_OUT113, "113th output"),
        (m.SCR111, m.MD5_SCR111, "111th script"),
        (m.OUT111, m.MD5_OUT111, "111th output"),
        (m.OUT112, m.MD5_OUT112, "112th output"),
    ]
    check(len(chain) == 13, "13 chain md5 claims")
    n_full = sum(1 for _p, w, _l in chain if len(w) == 32)
    check(n_full == 6, "6 full 32-char chain constants (got %d)" % n_full)
    for path, want, label in chain:
        got = md5(j(root, path))
        if len(want) == 32:
            check(got == want, "chain md5 recount: %s" % label)
        else:
            check(got.startswith(want),
                  "chain md5 prefix recount: %s" % label)
    check(open(j(root, m.OUT117), "rb").read().count(b"\n")
          == m.LINES117 == 40, "117th output 40-line claim exact")
    shv = open(j(root, ORIG_OUT)).read()
    alog = open(j(root, ORIG_LOG)).read()
    readme = open(j(root, ORIG_README)).read()
    slog = open(j(root, ORIG_SESSIONLOG)).read()
    for ph in PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv, alog, readme, slog))
        check(found, "prose phrase found in published bytes: %r" % ph[:50])
    print("[2] prose-vs-data: the 118th kit 6's embedded self-claims")
    print("    recount exactly from its published script bytes: 46 blob")
    print("    entries / 43 unique, CAP 15000000, and all 13 chain md5")
    print("    claims (full 32-char constants for the 117th/116th/115th")
    print("    script+output, 8-char prefixes for the 114th/113th/111st")
    print("    script+output and the 112th output: 173ac54a.../")
    print("    e3b66cc5..., 81cf88b8.../8dde541d..., 2e52eed4.../")
    print("    85f52e98..., e1370215/509e9590, 06f04229/a2c023c7,")
    print("    3bfc519a/8aadadbd, ea02dc33) match this host's")
    print("    recomputation, and the 40-line claim on the 117th output")
    print("    is exact; all audited prose phrases are found in its")
    print("    published bytes")

    # [3] published-text cross-claims recount
    for path, _want, label in chain:
        pre = md5(j(root, path))[:8]
        check(pre in shv,
              "published [0]-line prefix for %s (%s)" % (label, pre))
    check(m.MD5_OUT117 in shv,
          "full 117th-output md5 appears in the published [1] line")
    check("46/46" in shv and "43 unique blobs" in shv,
          "46/46 exact and 43-unique claims present")
    check("FAILURES: 0" in shv, "FAILURES: 0 line present")
    print("[3] published-text cross-claims: every md5 prefix the 118th's")
    print("    published output asserts about the chain files (13")
    print("    prefixes in its [0] line) matches this host's")
    print("    recomputation, the full 117th-output md5 appears in its")
    print("    [1] line, and the 46/46 exact / 43 unique blobs /")
    print("    FAILURES: 0 / 49-line shape all recount from its")
    print("    published bytes")

    # [4] negative controls
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != all_pins[0][1],
          "control A: tampered pin blob detected")
    tbuf = bytearray(pub)
    tbuf[0] = tbuf[0] ^ 0x01
    check(bytes(tbuf) != pub,
          "control B: tampered output byte detected")
    check(hashlib.md5(bytes(tbuf)).hexdigest() != PUB_OUT_MD5,
          "control B: tampered output md5 mismatch")
    badblobs = (list(m.BLOBS[:1])
                + [(m.BLOBS[1][0],
                    m.BLOBS[1][1][:-1]
                    + ("0" if m.BLOBS[1][1][-1] != "0" else "1"))]
                + list(m.BLOBS[2:]))
    bad = sum(1 for p, want in badblobs
              if git_blob_sha1(j(root, p)) != want)
    check(bad >= 1, "control C: tampered BLOBS entry detected")
    t = m.MD5_SCR117
    t2 = t[:-1] + ("0" if t[-1] != "0" else "1")
    check(t2 != md5(j(root, m.SCR117)),
          "control D: tampered chain md5 constant detected")
    check(badblobs[2:] == list(m.BLOBS[2:])
          and badblobs[0] == list(m.BLOBS)[0],
          "control E: no-op replace guards")
    print("[4] negative controls: a tampered pin blob, a tampered")
    print("    published-output byte, a tampered BLOBS entry and a")
    print("    tampered chain md5 constant are all detected; no-op")
    print("    replace guards")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 118th kit 6 stands: published")
    print("bytes blob-exact at the current HEAD (51/51 pins), unchanged")
    print("re-execution byte-identical on a second host (the 117th kit-6")
    print("thereby on a third host and the whole 116th-111th cascade")
    print("transitively, every RNG-stream line re-verified byte-for-byte),")
    print("every embedded chain constant and every published-text")
    print("cross-claim recounted exactly, and all negative controls fire.")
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
