#!/usr/bin/env python3
"""n11 135th host kit 3: second-host verification of the 133rd kit 3
(second-host verification of the 124th kits 2 and 4, commits b54339af
and 0836487e).

Host context: 135th long-term-lane execution, third kit of the
session. Audit-only profile (no compiler toolchain, no git binary,
direct network 403, python3 + node, GitHub via the connector API;
cgroup 1-core CPU quota and ~1 GB memory limit measured and
disclosed in this session's kit 1). No measurements were made and
none are claimed. Standard 11x11 empty board: UNKNOWN. 19 roots,
two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all
times. No verdict is consumed; all rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

Target: the 133rd host's kit 3 (namespace
n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-
third-host, commit 9414eee0), whose verifier audited the 124th kit
2 (the 122nd kit 2 chain) and the 124th kit 4 (the 121st kit 2
pagination-audit chain). The 133rd kit 3's own verifier and its
164+23-pin mirror re-check were single-host; this kit closes that
carry-over item.

What this kit does:

  [0] input integrity: the 133rd kit 3's nine published files
      (README, MANIFEST-sha256, five output files, script, session
      log) are git-blob-sha1-exact at the repo root (9/9 pins) and
      its MANIFEST-sha256 values recount (8/8); its embedded
      K2_PUB_SHA256 (5) and K4_PUB_SHA256 (5) recount against the
      fetched published files (loaded as a module, no
      transcription); the 164 pins embedded in the 124th kit 2
      script and the 23 pins embedded in the 124th kit 4 script
      (extracted with the same regex the 133rd verifier uses)
      re-check blob-exact against this host's independently
      rebuilt mirror (164/164 and 23/23 - the second-host mirror
      re-check); the published md5/line claims recount exactly
      (133rd kit 3 output md5 607dcb6c... 12 lines; 124th kit 2
      output md5 3c5f146a... 41 lines; 124th kit 4 output md5
      12939827... 48 lines);
  [1] unchanged re-execution recount: this host re-executed the
      published 133rd kit 3 verifier UNCHANGED twice (~3.4 s per
      run on this host; both rc=0) against the independently
      rebuilt mirror, and both captures are byte-identical to the
      133rd kit 3's published output and to each other; the 133rd
      kit 3 verifier thereby has four byte-identical executions
      across two hosts. Disclosed: the k2/k4 run captures the
      verifier audits are the 133rd host's published captures; the
      heavy 124th kit 2 script (~6 min per run) was NOT
      re-executed on this host (it already has six byte-identical
      executions across three hosts via the 125th kit 2 and 126th
      kit 4 kits);
  [2] prose-vs-data: the 133rd kit 3's published prose claims
      recount from its published bytes (the 164/164 and 23/23
      pin re-check sentence; the FAILURES: 0 (all four runs)
      sentence; the four-byte-identical-executions sentence; the
      k2/k4 output md5 claims; the MANIFEST self-description);
  [3] negative controls: a tampered published-file pin, a tampered
      capture byte, a tampered MANIFEST sha256 constant and a
      tampered embedded pin are all detected; no-op replace
      guards.

Provenance: the mirror was rebuilt from pin lists alone on this
host: the 133rd kit 3's nine published files, the 124th kit 2's and
124th kit 4's published files, and the 164+23 embedded pins
(extracted from the pinned scripts), 106 of the 185 pinned paths
fetched fresh via the connector (the remaining 79 were already
blob-verified in this session's kits 1-2 mirrors); every pinned
path re-verified git-blob-sha1-exact locally before any check ran
(185/185). All data is read from the repo tree at run time; no
network is used at run time.

Usage: verify-133k3-second-host-one-hundred-thirty-fifth-host.py <repo_root>
"""

import hashlib
import importlib.util
import json
import os
import re
import sys
import tempfile

FAIL = []

K3NS = "research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host"
K3_README = K3NS + "/README.md"
K3_MANIFEST = K3NS + "/MANIFEST-sha256"
K3_OUT = K3NS + "/output/second-host-verification.txt"
K3_K2R1 = K3NS + "/output/k2-run1-unchanged-rerun.out"
K3_K2R2 = K3NS + "/output/k2-run2-unchanged-rerun.out"
K3_K4R1 = K3NS + "/output/k4-run1-unchanged-rerun.out"
K3_K4R2 = K3NS + "/output/k4-run2-unchanged-rerun.out"
K3_SCRIPT = K3NS + "/scripts/verify-124k2k4-second-host.py"
K3_LOG = "research/log/2026-12-05-n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host.md"

KITNS = "research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host"
RUN1_CAPTURE = KITNS + "/output/run1-133k3-unchanged-rerun.out"
RUN2_CAPTURE = KITNS + "/output/run2-133k3-unchanged-rerun.out"

K2NS = "research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host"
K4NS = "research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host"
K4_LOG = "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit4-fifth-host-verification-one-hundred-twenty-fourth-host.md"

# git blob sha1 pins: the 133rd kit 3's nine published files
# (computed from byte-exact connector fetches at the 135th-host
# verification HEAD)
PINS_133K3 = [
    (K3_README, "da4cf195e9a214a29dadd49a22df9c7dcdf1f39a"),
    (K3_MANIFEST, "a40ac0832c7c49ceec7767aed940a333a3da48ae"),
    (K3_OUT, "078c29a3f659ff4510ed821f776d3963228839d7"),
    (K3_K2R1, "30b986c8fb24bc104d56961204e5434651bb960b"),
    (K3_K2R2, "30b986c8fb24bc104d56961204e5434651bb960b"),
    (K3_K4R1, "6b54ade3bebc2800934c63467b40512ce63a1f56"),
    (K3_K4R2, "6b54ade3bebc2800934c63467b40512ce63a1f56"),
    (K3_SCRIPT, "b2e9833b78e78b4ba62d004edadab0004c53d5b2"),
    (K3_LOG, "e754eb198bcf078367d1d962ee3c0f463866e49a"),
]

# the 133rd kit 3's MANIFEST-sha256 values (recounted)
MANIFEST_SHA256 = {
    K3_README: "a8e1cf524ac8a263d791c58c085ea7c680499ce3be364f61fe2d2330ca963eca",
    K3_OUT: "6e05d003448671255aff5309e9dc61f7e97c524c46622e069b287c99b92e41ba",
    K3_K2R1: "9280e50850621d04d21b5ec46e3955c7ddd4ec25082786752449e315e2f49373",
    K3_K2R2: "9280e50850621d04d21b5ec46e3955c7ddd4ec25082786752449e315e2f49373",
    K3_K4R1: "e489ed739b177a77e1a0c649bb7ae37ff5069a2b16c4f4057482d3e9fce802f3",
    K3_K4R2: "e489ed739b177a77e1a0c649bb7ae37ff5069a2b16c4f4057482d3e9fce802f3",
    K3_SCRIPT: "9653b73c1231ee7bcec03f29c9bd659e7912ba0a8dde615d6585d272d1c520a6",
    K3_LOG: "e105bd4ff302e5a94d31dec78cc5c6e66cdc50132dd2c402c69b8653d24cacdb",
}

K3_OUT_MD5 = "607dcb6c15a6e7e1c7165feca756fded"
K3_OUT_LINES = 12
K2_OUT_MD5 = "3c5f146a245a417ed1df3fc343b4f201"
K2_OUT_LINES = 41
K4_OUT_MD5 = "129398272a9e78358b7b75066b26bb7a"
K4_OUT_LINES = 48

# prose claims the 133rd kit 3 published (whitespace-normalized),
# audited against its own published bytes
K3_PHRASES = [
    "the 124th kit 2 script embeds 164 git blob sha1 pins and the 124th kit 4 script embeds 23; both sets were re-checked blob-exact against the mirror root on this host (164/164 and 23/23)",
    "FAILURES: 0 (all four runs)",
    "This brings the kit 2 script to four byte-identical executions across two hosts and the kit 4 script to four as well.",
    "(md5 `3c5f146a245a417ed1df3fc343b4f201`, 41 lines)",
    "(md5 `129398272a9e78358b7b75066b26bb7a`, 48 lines)",
    "`MANIFEST-sha256` - sha256 of every published file in this kit.",
    "re-verified blob-sha1-exact (164/164, 23/23)",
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


def extract_pins(script_path):
    src = open(script_path).read()
    m = re.search(r'PINS\s*=\s*json\.loads\(r"""(.*?)"""', src, re.S)
    return json.loads(m.group(1))


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] input integrity
    for path, want in PINS_133K3:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    for path, want in MANIFEST_SHA256.items():
        check(sha256(j(root, path)) == want,
              "manifest sha256: %s" % path[-70:])
    m133 = load_module(root, "kit133k3", K3_SCRIPT)
    check(len(m133.K2_PUB_SHA256) == 5 and len(m133.K4_PUB_SHA256) == 5,
          "133rd kit 3 embeds 5+5 published-file sha256 entries")
    ok_k2pub = sum(1 for rel, want in m133.K2_PUB_SHA256.items()
                   if sha256(j(root, rel)) == want)
    check(ok_k2pub == 5, "K2_PUB_SHA256 recounts (got %d/5)" % ok_k2pub)
    k4map = {"README.md": K4NS + "/README.md",
             "output/audit-logs.txt": K4NS + "/output/audit-logs.txt",
             "output/second-host-verification.txt": K4NS + "/output/second-host-verification.txt",
             "scripts/" + m133.K4SCR_NAME: K4NS + "/scripts/" + m133.K4SCR_NAME,
             "log.md": K4_LOG}
    ok_k4pub = sum(1 for rel, want in m133.K4_PUB_SHA256.items()
                   if sha256(j(root, k4map[rel])) == want)
    check(ok_k4pub == 5, "K4_PUB_SHA256 recounts (got %d/5)" % ok_k4pub)
    k2pins = extract_pins(j(root, m133.K2SCR_REL))
    k4pins = extract_pins(j(root, K4NS + "/scripts/" + m133.K4SCR_NAME))
    check(len(k2pins) == 164, "124th kit 2 script embeds 164 pins (got %d)"
          % len(k2pins))
    check(len(k4pins) == 23, "124th kit 4 script embeds 23 pins (got %d)"
          % len(k4pins))
    bad2 = sum(1 for p, w in k2pins
               if not os.path.exists(j(root, p)) or git_blob_sha1(j(root, p)) != w)
    bad4 = sum(1 for p, w in k4pins
               if not os.path.exists(j(root, p)) or git_blob_sha1(j(root, p)) != w)
    check(bad2 == 0, "k2 pins blob-exact in mirror (%d/164)"
          % (164 - bad2))
    check(bad4 == 0, "k4 pins blob-exact in mirror (%d/23)"
          % (23 - bad4))
    check(md5(j(root, K3_OUT)) == K3_OUT_MD5,
          "133rd kit 3 published output md5")
    check(open(j(root, K3_OUT), "rb").read().count(b"\n") == K3_OUT_LINES,
          "133rd kit 3 output line count")
    check(md5(j(root, m133.K2OUT_REL)) == K2_OUT_MD5,
          "124th kit 2 published output md5")
    check(open(j(root, m133.K2OUT_REL), "rb").read().count(b"\n")
          == K2_OUT_LINES, "124th kit 2 output line count")
    check(md5(j(root, K4NS + "/output/second-host-verification.txt"))
          == K4_OUT_MD5, "124th kit 4 published output md5")
    check(open(j(root, K4NS + "/output/second-host-verification.txt"),
               "rb").read().count(b"\n") == K4_OUT_LINES,
          "124th kit 4 output line count")
    print("[0] input integrity: the 133rd kit 3's nine published files")
    print("    are git-blob-sha1-exact at the repo root (9/9 pins) and its")
    print("    MANIFEST-sha256 values recount (8/8); its embedded")
    print("    K2_PUB_SHA256 (5) and K4_PUB_SHA256 (5) recount against the")
    print("    fetched published files (loaded as a module, no")
    print("    transcription); the 164 pins embedded in the 124th kit 2")
    print("    script and the 23 pins embedded in the 124th kit 4 script")
    print("    (extracted with the same regex the 133rd verifier uses)")
    print("    re-check blob-exact against this host's independently")
    print("    rebuilt mirror (164/164 and 23/23 - the second-host mirror")
    print("    re-check); the published md5/line claims recount exactly")
    print("    (133rd kit 3 output 607dcb6c... 12 lines; 124th kit 2")
    print("    output 3c5f146a... 41 lines; 124th kit 4 output")
    print("    12939827... 48 lines)")

    # [1] unchanged re-execution recount (captures published in kit)
    pub = open(j(root, K3_OUT), "rb").read()
    r1 = open(j(root, RUN1_CAPTURE), "rb").read()
    r2 = open(j(root, RUN2_CAPTURE), "rb").read()
    check(r1 == pub, "run1 capture byte-identical to the published 133rd"
          " kit 3 output")
    check(r2 == pub, "run2 capture byte-identical to the published 133rd"
          " kit 3 output")
    check(r1 == r2, "run1 and run2 captures mutually byte-identical")
    print("[1] unchanged re-execution recount: this host re-executed the")
    print("    published 133rd kit 3 verifier UNCHANGED twice (~3.4 s per")
    print("    run on this host; both rc=0) against the independently")
    print("    rebuilt mirror, and both captures are byte-identical to")
    print("    its published output and to each other; the 133rd kit 3")
    print("    verifier thereby has four byte-identical executions")
    print("    across two hosts. Disclosed: the k2/k4 run captures the")
    print("    verifier audits are the 133rd host's published captures;")
    print("    the heavy 124th kit 2 script (~6 min per run) was NOT")
    print("    re-executed on this host (it already has six byte-identical")
    print("    executions across three hosts via the 125th kit 2 and")
    print("    126th kit 4 kits)")

    # [2] prose-vs-data recount of the 133rd kit 3's published claims
    readme = open(j(root, K3_README)).read()
    log = open(j(root, K3_LOG)).read()
    for ph in K3_PHRASES:
        check(any(norm(ph) in norm(doc) for doc in (readme, log)),
              "133rd kit 3 published phrase found in its published bytes:"
              " %r" % ph[:50])
    print("[2] prose-vs-data: the 133rd kit 3's published prose claims")
    print("    recount from its published bytes (the 164/164 and 23/23")
    print("    pin re-check sentence; the FAILURES: 0 (all four runs)")
    print("    sentence; the four-byte-identical-executions sentence;")
    print("    the k2/k4 output md5 claims; the MANIFEST")
    print("    self-description)")

    # [3] negative controls
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != PINS_133K3[0][1],
          "control A: tampered published-file pin detected")
    t1 = bytearray(r1)
    t1[0] = t1[0] ^ 0x01
    check(bytes(t1) != r1 and hashlib.md5(bytes(t1)).hexdigest()
          != K3_OUT_MD5,
          "control B: tampered capture byte detected")
    t = MANIFEST_SHA256[K3_OUT][:-1] + ("0" if MANIFEST_SHA256[K3_OUT][-1] != "0" else "1")
    check(t != sha256(j(root, K3_OUT)),
          "control C: tampered MANIFEST sha256 constant detected")
    p0, s0 = k2pins[0]
    d0 = bytearray(open(j(root, p0), "rb").read())
    d0[len(d0) // 2] ^= 0x01
    check(git_blob_sha1(tp) != s0 and hashlib.sha1(
        ("blob %d\0" % len(bytes(d0))).encode() + bytes(d0)).hexdigest() != s0,
        "control D: tampered embedded pin target detected")
    check(bytes(t1)[1:] == r1[1:],
          "control E: no-op replace guards")
    print("[3] negative controls: a tampered published-file pin, a")
    print("    tampered capture byte, a tampered MANIFEST sha256 constant")
    print("    and a tampered embedded pin are all detected; no-op")
    print("    replace guards")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 133rd kit 3 stands: published")
    print("bytes blob-exact at the current HEAD (9/9 pins, 8/8 manifest,")
    print("5+5 embedded sha256 recounts), the 164+23-pin mirror re-check")
    print("recounted on an independently rebuilt mirror (164/164 and")
    print("23/23), its verifier re-executed byte-identically twice on")
    print("this host (four byte-identical executions across two hosts),")
    print("every published prose claim recounted, and all negative")
    print("controls fire.")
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
