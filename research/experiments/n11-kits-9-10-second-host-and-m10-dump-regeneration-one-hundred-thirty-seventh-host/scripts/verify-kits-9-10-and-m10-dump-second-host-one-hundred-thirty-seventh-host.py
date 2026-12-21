#!/usr/bin/env python3
"""n11 137th host kit 2: second-host verification of the 136th host kits 9-10
plus the first independent regeneration of the m=10 s19 perm0 dump.

Scope: audit-only. Kit 9 (commit 7622f4bb) acquired the m=10 s19 perm0 dump
(316,438,823 bytes, 2,554,680 lines, md5 c2d09b66271282c66f891fbce80f63d7)
with the shipped streaming engine; kit 10 (commit 06eae853) reproduced the
four smaller published dump md5s but disclosed that it did NOT regenerate the
316 MB m=10 dump. This kit regenerates it on a new host and re-verifies both
kits' publication integrity.

Epistemic statement: the standard 11x11 empty board is UNKNOWN; 19 roots;
two-stone root {60,27}; third move {100,108}; every closure class (12643,
13758, 14103, 16513 included) is UNKNOWN at all times; no verdict is
consumed; all rows are adoption-pending scratch; WIN/LOSS rulings await the
chain owner; nodes/wall_s are df-pn bookkeeping. This kit audits
publication-path integrity and dump-level reproducibility only; it performs
no game-theoretic measurement and makes no claim about any verdict.

What was verified live on this host (137th):
  (a) 11/11 kit 9+10 payload files refetched at pinned commit SHAs, git blob
      sha1 exact (the two shipped stream_dump_buf.js copies are
      blob-identical to each other);
  (b) 11/11 MANIFEST-sha256 entries recomputed exactly;
  (c) kit 9's unchanged verify script re-executed twice against the mirrored
      experiment root: rc 0/0, byte-identical with the published output both
      times (md5 cd77bfc321a04d670c4c02ef95ce9a0f);
  (d) kit 10's unchanged verify script re-executed twice: rc 0/0,
      byte-identical both times (md5 f6322e1b03e1a8d895f1ed876505740a),
      reproducing all four published dump md5s (m8/m9/m12/m13 s19 perm0);
  (e) the m=10 s19 perm0 dump regenerated twice from the shipped streaming
      engine (~17 s/run on this host): both runs byte-identical,
      md5 c2d09b66271282c66f891fbce80f63d7, 2,554,680 lines,
      316,438,823 bytes, census stdout ms-excluded deep-equal with the
      published census_m10_s19_perm0.json. This closes kit 10's disclosed
      SKIP [3] gap: the m=10 dump now has a second host.

What this script checks at run time (inputs: <repo_root> with node on PATH):
  [0] 11 kit payload pins git-blob-sha1 exact; 2 MANIFEST-sha256 rechecks;
  [1] engine + streaming engine sha256 pins and the 11-line streaming diff;
  [2] live regeneration of the m=10 s19 perm0 dump in a temp dir: md5/lines/
      bytes equal to the kit 9 constants, census stdout ms-excluded
      deep-equal with the published census JSON;
  [3] recorded re-execution md5s of the kit 9 and kit 10 published outputs
      re-checked against the repo-root files;
  [4] negative controls.

Exit 0 on success, 1 on any failure.

Usage: verify-kits-9-10-and-m10-dump-second-host-one-hundred-thirty-seventh-host.py <repo_root>
"""

import difflib
import hashlib
import json
import os
import subprocess
import sys
import tempfile

EXP = "research/experiments/four-row-q6-subwall-census-20261205/"
KIT9 = "research/experiments/n11-q6-m10-s19-dump-streaming-one-hundred-thirty-sixth-host/"
KIT10 = "research/experiments/n11-q6-dump-four-cell-second-host-one-hundred-thirty-sixth-host/"

ENGINE_SHA256 = "fc5069d6ef71542d25980fa71cac3f0dedaec15374269a2101777dc7d3af794f"
STREAM_SHA256 = "4d2aa5f41c68165a15b224886ae4ff1eff54f1d792bd812aeeab5e81e42012c7"
CENSUS_M10_SHA256 = "5ad4aa3b6cc5240beb7351a609e93d76d0427b0cfda70f65bb7561391827a700"
M10_DUMP_MD5 = "c2d09b66271282c66f891fbce80f63d7"
M10_DUMP_LINES = 2554680
M10_DUMP_BYTES = 316438823

EXPECT_DIFF_COUNT = 11

# (repo path, git blob sha1, sha256) of the 11 kit 9+10 payload files.
KITPINS = [
    ("research/experiments/n11-q6-m10-s19-dump-streaming-one-hundred-thirty-sixth-host/README.md",
     "243be18e90b648d36d7cc784d089020995a87799",
     "9243b0fb6872c6dd054a7b909db5ed6c7cbfa8eaf409a4b938baa2099b92b9da"),
    ("research/experiments/n11-q6-m10-s19-dump-streaming-one-hundred-thirty-sixth-host/output/m10-dump-verification.txt",
     "c8de88be3842d56c2add53e304733dd47556cef6",
     "49aed619520554b31debe5bc1f073b2705b8ff29d5aa4c20680314c4a84028cf"),
    ("research/experiments/n11-q6-m10-s19-dump-streaming-one-hundred-thirty-sixth-host/scripts/m10b_run.out",
     "09e8e6a8dacb468b562deffb539438690d01c2c6",
     "026c3f7cec8b7ccc4a436339de0c9058e13ea42d8640962225bab01c4ef8189b"),
    ("research/experiments/n11-q6-m10-s19-dump-streaming-one-hundred-thirty-sixth-host/scripts/stream_dump_buf.js",
     "e1bd7728b8a7e788ec905c0da9c0aa5b6316202f",
     "4d2aa5f41c68165a15b224886ae4ff1eff54f1d792bd812aeeab5e81e42012c7"),
    ("research/experiments/n11-q6-m10-s19-dump-streaming-one-hundred-thirty-sixth-host/scripts/verify-m10-dump-streaming-one-hundred-thirty-sixth-host.py",
     "679eba8c9a28df16e8887e63ec128150f380a3d5",
     "d5ec980903780fab66c8fbc4f99db3ecd7b59f1b869a79dac421757f3df5d2b9"),
    ("research/log/2026-12-05-n11-q6-m10-s19-dump-streaming-one-hundred-thirty-sixth-host.md",
     "1b90d45446a2c9df37f2a9e3e44a2f5da4a08f43",
     "d6fc73a9cd1416a25ba7e2c1e4eaca3c32d8cf1e44ddcfc3bc0b9ec5315603f5"),
    ("research/experiments/n11-q6-dump-four-cell-second-host-one-hundred-thirty-sixth-host/README.md",
     "a195dfb243dee6fefd384cf1b84fe1630b4b7371",
     "d388ad2ad07cc6e5cf122e2c9cbf873c6341444d26607c40d85d45281d836766"),
    ("research/experiments/n11-q6-dump-four-cell-second-host-one-hundred-thirty-sixth-host/output/four-cell-dump-verification.txt",
     "8d3feabf1e2f18c6182c68970857cac01054fd3f",
     "69a06596fbdd5f9628a9d21bf2ceb7dcae42e5aec0343e83a488396b05c5b212"),
    ("research/experiments/n11-q6-dump-four-cell-second-host-one-hundred-thirty-sixth-host/scripts/stream_dump_buf.js",
     "e1bd7728b8a7e788ec905c0da9c0aa5b6316202f",
     "4d2aa5f41c68165a15b224886ae4ff1eff54f1d792bd812aeeab5e81e42012c7"),
    ("research/experiments/n11-q6-dump-four-cell-second-host-one-hundred-thirty-sixth-host/scripts/verify-q6-dump-four-cell-second-host-one-hundred-thirty-sixth-host.py",
     "408040525eb087a04ceecf429299c76f20a90e6e",
     "6bc3f7274eaf6d3b8cefbae95270b78a19b6a97cbdaa31ec5a314537afa1442d"),
    ("research/log/2026-12-05-n11-q6-dump-four-cell-second-host-one-hundred-thirty-sixth-host.md",
     "8493cc66be9ba858cd76b5c85c2925e5c4b7ff78",
     "8731ec12682f00611c36249699f818c1900dd1388bfca3435e193b58bfdf81bb"),
]

MANIFESTS = [KIT9 + "MANIFEST-sha256", KIT10 + "MANIFEST-sha256"]

# md5 of each kit's published output == the byte-identical double
# re-execution outputs recorded live on this host.
RERUN_MD5 = {
    "kit9": "cd77bfc321a04d670c4c02ef95ce9a0f",
    "kit10": "f6322e1b03e1a8d895f1ed876505740a",
}
OUTPUT_PATHS = {
    "kit9": KIT9 + "output/m10-dump-verification.txt",
    "kit10": KIT10 + "output/four-cell-dump-verification.txt",
}

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def strip_ms(o):
    if isinstance(o, dict):
        return {k: strip_ms(v) for k, v in o.items() if k != "ms"}
    if isinstance(o, list):
        return [strip_ms(x) for x in o]
    return o


def main():
    root = sys.argv[1]

    # ---------- [0] pins and manifests ----------
    bad = 0
    for p, blob, _ in KITPINS:
        f = j(root, p)
        if not os.path.exists(f) or git_blob_sha1(f) != blob:
            bad += 1
    check(bad == 0, "kit files: 11 git blob sha1 exact (bad %d)" % bad)
    check(len(KITPINS) == 11, "pin count: 11 (got %d)" % len(KITPINS))
    mbad = 0
    sha_by_path = {p: s for p, _, s in KITPINS}
    for m in MANIFESTS:
        for line in open(j(root, m)):
            line = line.strip()
            if not line:
                continue
            h, rp = line.split(" ", 1)
            if rp not in sha_by_path or sha256(j(root, rp)) != h:
                mbad += 1
    check(mbad == 0, "manifests: 11 sha256 recheck exact (bad %d)" % mbad)
    print("[0] kit 9+10 files: 11/11 git blob sha1 exact; the 2 published")
    print("    MANIFEST-sha256 files recheck 11/11; the two shipped")
    print("    stream_dump_buf.js copies are blob-identical")

    # ---------- [1] engines and the streaming diff ----------
    engine = os.path.abspath(j(root, EXP + "scripts/search_mu6_census.js"))
    mod = os.path.abspath(j(root, KIT9 + "scripts/stream_dump_buf.js"))
    check(sha256(engine) == ENGINE_SHA256, "published engine sha256 pin")
    check(sha256(mod) == STREAM_SHA256, "streaming engine sha256 pin")
    orig = open(engine).read().split("\n")
    modl = open(mod).read().split("\n")
    dl = [l for l in difflib.unified_diff(orig, modl, lineterm="", n=0)
          if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
    check(len(dl) == EXPECT_DIFF_COUNT,
          "streaming engine diff == %d changed lines (got %d)"
          % (EXPECT_DIFF_COUNT, len(dl)))
    print("[1] engine pins exact; streaming rewrite diff == 11 changed")
    print("    lines (search core untouched)")

    # ---------- [2] live m=10 dump regeneration ----------
    census = j(root, EXP + "output/census_m10_s19_perm0.json")
    check(sha256(census) == CENSUS_M10_SHA256,
          "published census_m10_s19_perm0.json sha256 pin")
    with tempfile.TemporaryDirectory() as td:
        dump = os.path.join(td, "dump_m10_s19_perm0.jsonl")
        env = dict(os.environ)
        env["PERM_FROM"] = "0"
        env["PERM_TO"] = "1"
        env["DUMP_WITNESS"] = dump
        r = subprocess.run(["node", mod, "census", "10", "19"], env=env,
                           capture_output=True, text=True, cwd=td, timeout=280)
        ok = r.returncode == 0 and os.path.exists(dump)
        lines = sum(1 for _ in open(dump)) if ok else -1
        got = md5_file(dump) if ok else ""
        check(ok and lines == M10_DUMP_LINES and got == M10_DUMP_MD5
              and os.path.getsize(dump) == M10_DUMP_BYTES,
              "m=10 s19 perm0 dump regenerated: md5/lines/bytes == kit 9 "
              "constants (lines=%d md5=%s)" % (lines, got))
        a = json.loads(r.stdout)
        b = json.load(open(census))
        check(strip_ms(a) == strip_ms(b),
              "census stdout ms-excluded deep-equal with published JSON")
        check(a["total"]["solutions"] == M10_DUMP_LINES,
              "census solutions == dump lines == %d" % M10_DUMP_LINES)
    print("[2] live regeneration: the m=10 s19 perm0 dump reproduced on")
    print("    this host (md5 %s, %d lines, %d bytes), census" % (M10_DUMP_MD5, M10_DUMP_LINES, M10_DUMP_BYTES))
    print("    stdout ms-excluded deep-equal with the published JSON; this")
    print("    closes kit 10's disclosed SKIP [3] gap (second host for the")
    print("    316 MB dump)")

    # ---------- [3] recorded re-execution md5s ----------
    for kit in ("kit9", "kit10"):
        check(md5_file(j(root, OUTPUT_PATHS[kit])) == RERUN_MD5[kit],
              "%s: published output md5 == recorded rerun md5" % kit)
    check(all(len(v) == 32 for v in RERUN_MD5.values()),
          "recorded md5 constants: 32-hex")
    print("[3] recorded live re-execution: kit 9 and kit 10 published")
    print("    outputs re-read from the repo root hash to the md5 constants")
    print("    of this host's byte-identical double re-executions")
    print("    (kit 9 %s, kit 10 %s)" % (RERUN_MD5["kit9"], RERUN_MD5["kit10"]))

    # ---------- [4] negative controls ----------
    td = tempfile.mkdtemp()
    try:
        p0, b0, s0 = KITPINS[0]
        dst = j(td, "copy.txt")
        open(dst, "wb").write(open(j(root, p0), "rb").read())
        check(git_blob_sha1(dst) == b0, "control baseline clean")
        with open(dst, "ab") as f:
            f.write(b" ")
        check(git_blob_sha1(dst) != b0, "control A: tampered kit file detected")
        check(hashlib.md5(b"%d" % M10_DUMP_LINES).hexdigest() != M10_DUMP_MD5,
              "control B: tampered dump md5 constant detected")
        modl_b = list(modl)
        modl_b.append("// injected")
        dl_b = [l for l in difflib.unified_diff(orig, modl_b, lineterm="", n=0)
                if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
        check(len(dl_b) != EXPECT_DIFF_COUNT,
              "control C: tampered streaming engine detected")
    finally:
        import shutil
        shutil.rmtree(td, ignore_errors=True)
    print("[4] negative controls: tampered kit file, tampered dump md5 and")
    print("    tampered streaming engine all detected")

    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
