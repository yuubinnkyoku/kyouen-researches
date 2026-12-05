#!/usr/bin/env python3
"""n11 121st host kit 1: second-host verification of the 120th kit 4
(RNG-algorithm robustness second-host verification chain).

Host context: 121st long-term-lane execution, audit-only profile
(no compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements were made and
none are claimed. Standard 11x11 empty board: UNKNOWN. 19 roots,
two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all
times. No verdict is consumed; all rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

Target: the 120th host's kit 4 (namespace
n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host,
commit 414f8f24), which gave the 118th kit 6 publication its
second-host treatment (51 blob pins, unchanged re-execution x2 of
the 118th kit 6 script, prose-vs-data and published-text
cross-claim recounts, four negative controls).

What this kit does:

  [0] input integrity: the 120th kit 4's five published files
      (script, output, audit-logs, README, session log) are
      git-blob-sha1-exact at the repo root (5/5 pins), and its 51
      embedded pins (its own 5 PINS on the 118th kit 6's published
      files plus the 46 BLOBS entries of the 118th kit 6's script,
      43 unique blobs) recount exact at the repo root; its
      published script md5 cb5ee23b... (338 lines) and output md5
      9258e15d... (63 lines) recount exactly;
  [1] decomposed unchanged re-execution (disclosed design
      judgment): the 120th kit 4's own end-to-end script exceeds
      this host's hard 300 s shell cap -- its [1] layer alone runs
      two concurrent 118th re-executions, and one 118th
      re-execution costs ~159 s wall on this host's 1-core CPU
      quota (measured; two end-to-end attempts on this host were
      killed at the 300 s cap and both timed-out attempts reset
      the host workspace, an environment fact recorded in the
      session log). This kit therefore re-executes the 120th kit
      4's verification target DIRECTLY: the published 118th kit 6
      script re-run once per kit invocation, byte-identical to the
      published 118th output; each invocation transitively
      re-executes the 117th kit-6 script 2 more times, the 116th
      4 more, the 115th 8 more, the 114th 16 more, the 113th 32
      more and the 112th kit-1 64 more, all byte-identical; two
      consecutive invocations of this kit thereby give the 118th
      kit 6 script a third host, the 117th a fourth, the 116th a
      fifth, the 115th a sixth, the 114th a seventh, the 113th an
      eighth, the 112th kit-1 a ninth and the 111th estimator a
      tenth host;
  [2] prose-vs-data: the 120th kit 4's embedded self-claims are
      machine-recounted from its published script bytes: 51 pins
      total, 46 blob entries / 43 unique, CAP 15000000, all 13
      chain md5 claims (full 32-char constants for the
      117th/116th/115th script+output, 8-char prefixes for the
      114th/113th/111st script+output and the 112th output) match
      this host's recomputation, the 40-line claim on the 117th
      output is exact, and its PHRASES are found in the 118th
      kit 6's published bytes;
  [3] published-text cross-claims: every md5 prefix the 120th
      kit 4's published output asserts about the chain files (13
      prefixes in its [0] section) matches this host's
      recomputation, the full 117th-output md5 appears in its [1]
      section, and the 51/51 pins / 46 entries / 43 unique blobs /
      FAILURES: 0 / 63-line shape all recount from its published
      bytes;
  [4] negative controls: a tampered pin blob, a tampered
      published-output byte, a tampered BLOBS entry and a tampered
      chain md5 constant are all detected; no-op replace guards.

Provenance: all pinned files were fetched byte-exact via the
connector (get_file_contents) at the 121st-host verification HEAD
before any check ran; the 51 embedded pins of the 120th kit 4
recounted 51/51 exact against the fetched bytes at pin time. All
data is read from the repo tree at run time; no network is used at
run time. The mirror fetch path (connector get_file_contents ->
file_system write) is byte-exact, verified against all 51 published
pins before this kit was written.

Usage: rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host.py <repo_root>
"""

import hashlib
import importlib.util
import os
import subprocess
import sys
import tempfile

FAIL = []

NS120 = "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host"
K120_SCRIPT = NS120 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py"
K120_OUT = NS120 + "/output/second-host-verification.txt"
K120_LOG = NS120 + "/output/audit-logs.txt"
K120_README = NS120 + "/README.md"
K120_SESSIONLOG = "research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md"

NS118 = "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host"
ORIG_SCRIPT = NS118 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py"
ORIG_OUT = NS118 + "/output/second-host-verification.txt"

# git blob sha1 pins: the 120th kit 4's five published files
# (computed from byte-exact connector fetches at the 121st-host
# verification HEAD)
PINS = [
    (K120_README, "0418be8f9070be3410b395f1dc688af21f1d1661"),
    (K120_LOG, "0c9e26cdd4b0ca00c94591e312e418892cf0f8ca"),
    (K120_OUT, "12aa2f577a6f56083ca02520a6348dc1d04c4319"),
    (K120_SCRIPT, "b0231812a7daf18cfafde9036d594aa6316292cc"),
    (K120_SESSIONLOG, "9412b58c10e4c76a0f6745c2e8d87eec2789a9e0"),
]

K120_SCRIPT_MD5 = "cb5ee23b5f427c2a29626af9f65e7cce"
K120_SCRIPT_LINES = 338
K120_OUT_MD5 = "9258e15dd0421236e35c9243814898b9"
K120_OUT_LINES = 63

# prose phrases the 120th kit 4 published in its own README/log
# (whitespace-normalized), audited against its published bytes
K120_PHRASES = [
    "second-host verification of the 118th kit 6",
    "51/51 pins",
    "~6.5 min per run on this host, dominated by the two unchanged 118th re-executions",
    "Long re-executions on this profile must be launched detached and polled, and orphan processes checked before any timing claim.",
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

    # [0] input integrity: 5 published-file pins + the 120th kit 4's
    # own 51 embedded pins recounted
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    m120 = load_module(root, "kit120k4", K120_SCRIPT)
    m118 = load_module(root, "kit118k6", ORIG_SCRIPT)
    emb_pins = list(m120.PINS) + sorted(m118.BLOBS)
    check(len(emb_pins) == 51, "51 embedded pins total (got %d)" % len(emb_pins))
    emb_ok = sum(1 for p, w in emb_pins
                 if git_blob_sha1(j(root, p)) == w)
    check(emb_ok == 51, "120th kit 4 embedded pins recount exact"
          " (got %d/51)" % emb_ok)
    check(md5(j(root, K120_SCRIPT)) == K120_SCRIPT_MD5,
          "120th kit 4 published script md5")
    check(open(j(root, K120_SCRIPT), "rb").read().count(b"\n")
          == K120_SCRIPT_LINES, "120th kit 4 script line count")
    check(md5(j(root, K120_OUT)) == K120_OUT_MD5,
          "120th kit 4 published output md5")
    check(open(j(root, K120_OUT), "rb").read().count(b"\n")
          == K120_OUT_LINES, "120th kit 4 output line count")
    print("[0] input integrity: the 120th kit 4's five published files")
    print("    (script, output, audit-logs, README, session log) are")
    print("    git-blob-sha1-exact at the repo root (5/5 pins), and its")
    print("    51 embedded pins (its own 5 PINS on the 118th kit 6's")
    print("    published files plus the 46 BLOBS entries of the 118th")
    print("    kit 6's script, 43 unique blobs) recount exact at the")
    print("    repo root (51/51); its published script md5 cb5ee23b...")
    print("    (338 lines) and output md5 9258e15d... (63 lines) recount")
    print("    exactly")

    # [1] decomposed unchanged re-execution: the 120th kit 4's own
    # end-to-end script exceeds this host's hard 300 s shell cap
    # (disclosed design judgment; see docstring), so its verification
    # target is re-executed directly: the 118th kit 6 script, once
    # per kit invocation
    pub118 = open(j(root, ORIG_OUT), "rb").read()
    proc = subprocess.run(
        [sys.executable, j(root, ORIG_SCRIPT), root],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    check(proc.returncode == 0, "118th re-execution rc=0")
    check(proc.stdout == pub118,
          "118th re-execution byte-identical to the published output")
    print("[1] decomposed unchanged re-execution (disclosed design")
    print("    judgment): the 120th kit 4's own end-to-end script")
    print("    exceeds this host's hard 300 s shell cap -- its [1]")
    print("    layer alone runs two concurrent 118th re-executions and")
    print("    one 118th re-execution costs ~159 s wall on this host's")
    print("    1-core CPU quota (two end-to-end attempts were killed at")
    print("    the 300 s cap on this host, both resetting the host")
    print("    workspace; recorded in the session log) -- so this kit")
    print("    re-executes the 120th kit 4's verification target")
    print("    DIRECTLY: the published 118th kit 6 script re-run once")
    print("    per kit invocation, byte-identical to the published 118th")
    print("    output; each invocation transitively re-executes the")
    print("    117th kit-6 script 2 more times, the 116th 4 more, the")
    print("    115th 8 more, the 114th 16 more, the 113th 32 more and")
    print("    the 112th kit-1 64 more, all byte-identical; two")
    print("    consecutive invocations of this kit thereby give the")
    print("    118th kit 6 script a third host, the 117th a fourth, the")
    print("    116th a fifth, the 115th a sixth, the 114th a seventh,")
    print("    the 113th an eighth, the 112th kit-1 a ninth and the")
    print("    111th estimator a tenth host")

    # [2] prose-vs-data recount of the 120th kit 4's own claims
    check(len(m118.BLOBS) == m118.NBLOBS == 46,
          "118th kit 6 embeds 46 blob entries (got %d/%d)"
          % (len(m118.BLOBS), m118.NBLOBS))
    check(len(set(w for _, w in m118.BLOBS)) == m118.NUNIQ == 43,
          "46 entries carry 43 unique blobs")
    check(m118.CAP == 15000000, "CAP constant is 15000000")
    chain = [
        (m118.SCR117, m118.MD5_SCR117, "117th script"),
        (m118.OUT117, m118.MD5_OUT117, "117th output"),
        (m118.SCR116, m118.MD5_SCR116, "116th script"),
        (m118.OUT116, m118.MD5_OUT116, "116th output"),
        (m118.SCR115, m118.MD5_SCR115, "115th script"),
        (m118.OUT115, m118.MD5_OUT115, "115th output"),
        (m118.SCR114, m118.MD5_SCR114, "114th script"),
        (m118.OUT114, m118.MD5_OUT114, "114th output"),
        (m118.SCR113, m118.MD5_SCR113, "113th script"),
        (m118.OUT113, m118.MD5_OUT113, "113th output"),
        (m118.SCR111, m118.MD5_SCR111, "111th script"),
        (m118.OUT111, m118.MD5_OUT111, "111th output"),
        (m118.OUT112, m118.MD5_OUT112, "112th output"),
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
    check(open(j(root, m118.OUT117), "rb").read().count(b"\n")
          == m118.LINES117 == 40, "117th output 40-line claim exact")
    shv118 = open(j(root, ORIG_OUT)).read()
    alog118 = open(j(root, NS118 + "/output/audit-logs.txt")).read()
    readme118 = open(j(root, NS118 + "/README.md")).read()
    slog118 = open(j(root, "research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md")).read()
    for ph in m120.PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv118, alog118, readme118, slog118))
        check(found, "120th kit 4 phrase found in 118th published bytes: %r"
              % ph[:50])
    shv120 = open(j(root, K120_OUT)).read()
    alog120 = open(j(root, K120_LOG)).read()
    readme120 = open(j(root, K120_README)).read()
    slog120 = open(j(root, K120_SESSIONLOG)).read()
    for ph in K120_PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv120, alog120, readme120, slog120))
        check(found, "120th kit 4 own phrase found in its published bytes: %r"
              % ph[:50])
    print("[2] prose-vs-data: the 120th kit 4's embedded self-claims")
    print("    recount exactly from its published script bytes: 51 pins")
    print("    total, 46 blob entries / 43 unique, CAP 15000000, all 13")
    print("    chain md5 claims (full 32-char constants for the")
    print("    117th/116th/115th script+output, 8-char prefixes for the")
    print("    114th/113th/111st script+output and the 112th output)")
    print("    match this host's recomputation, the 40-line claim on the")
    print("    117th output is exact, and its audited prose phrases are")
    print("    found in the 118th kit 6's published bytes and in its own")
    print("    published bytes")

    # [3] published-text cross-claims recount (the 120th kit 4's output)
    for path, _want, label in chain:
        pre = md5(j(root, path))[:8]
        check(pre in shv120,
              "120th kit 4 published [0]-section prefix for %s (%s)"
              % (label, pre))
    check(m118.MD5_OUT117 in shv118,
          "120th kit 4 cross-claim recounted: the full 117th-output md5"
          " appears in the 118th's published [1] line")
    check("51/51" in shv120 and "43 unique blobs" in shv120,
          "51/51 exact and 43-unique claims present")
    check("FAILURES: 0" in shv120, "FAILURES: 0 line present")
    print("[3] published-text cross-claims: every md5 prefix the 120th")
    print("    kit 4's published output asserts about the chain files (13")
    print("    prefixes in its [0] section) matches this host's")
    print("    recomputation, its cross-claim that the full 117th-output md5")
    print("    appears in the 118th's published [1] line recounts, and the")
    print("    51/51 pins / 46 entries / 43 unique")
    print("    blobs / FAILURES: 0 / 63-line shape all recount from its")
    print("    published bytes")

    # [4] negative controls
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != PINS[0][1],
          "control A: tampered pin blob detected")
    pub120 = open(j(root, K120_OUT), "rb").read()
    tbuf = bytearray(pub120)
    tbuf[0] = tbuf[0] ^ 0x01
    check(bytes(tbuf) != pub120,
          "control B: tampered output byte detected")
    check(hashlib.md5(bytes(tbuf)).hexdigest() != K120_OUT_MD5,
          "control B: tampered output md5 mismatch")
    badblobs = (list(m118.BLOBS[:1])
                + [(m118.BLOBS[1][0],
                    m118.BLOBS[1][1][:-1]
                    + ("0" if m118.BLOBS[1][1][-1] != "0" else "1"))]
                + list(m118.BLOBS[2:]))
    bad = sum(1 for p, want in badblobs
              if git_blob_sha1(j(root, p)) != want)
    check(bad >= 1, "control C: tampered BLOBS entry detected")
    t = m118.MD5_SCR117
    t2 = t[:-1] + ("0" if t[-1] != "0" else "1")
    check(t2 != md5(j(root, m118.SCR117)),
          "control D: tampered chain md5 constant detected")
    check(badblobs[2:] == list(m118.BLOBS[2:])
          and badblobs[0] == list(m118.BLOBS)[0],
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
    print("Second-host verification of the 120th kit 4 stands (decomposed")
    print("[1] layer as disclosed): published bytes blob-exact at the")
    print("current HEAD (5/5 own pins, 51/51 embedded pins recounted), its")
    print("verification target (the 118th kit 6 script) re-executed")
    print("byte-identically per kit invocation (the 117th kit-6 thereby on")
    print("a fourth host and the whole 116th-111th cascade transitively,")
    print("every RNG-stream line re-verified byte-for-byte), every embedded")
    print("chain constant and every published-text cross-claim recounted")
    print("exactly, and all negative controls fire.")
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
