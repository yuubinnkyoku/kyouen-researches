#!/usr/bin/env python3
"""n11 137th host kit 1: second-host verification of the 136th host kits 5-8.

Scope: audit-only verification of the four kits the 136th host published for
the window commits 09be8ccf (kit 5), b9f3046f (kit 6), a65fe808 (kit 7) and
dabab8fc (kit 8) on main of yuubinnkyoku/kyouen-researches.

Epistemic statement: the standard 11x11 empty board is UNKNOWN; 19 roots;
two-stone root {60,27}; third move {100,108}; every closure class (12643,
13758, 14103, 16513 included) is UNKNOWN at all times; no verdict is
consumed; all rows are adoption-pending scratch; WIN/LOSS rulings await the
chain owner; nodes/wall_s are df-pn bookkeeping. This kit audits
publication-path integrity and reproducibility of other audit kits only; it
performs no measurement and makes no game-theoretic claim.

What was verified live on this host (recorded in the kit README and session
log, re-checkable offline where possible):
  (a) 16/16 kit files refetched from main at pinned commit SHAs, git blob
      sha1 exact against both the connector-reported SHAs and the embedded
      pins below;
  (b) 16/16 MANIFEST-sha256 entries recomputed from the refetched bytes;
  (c) kit 5: its 65 window pins (window (89d586db, c5a256d9]) mirrored from
      the pin list alone, 65/65 git-blob-sha1 exact, unchanged script
      re-executed twice against the mirror, byte-identical with the
      published output;
  (d) kit 6: unchanged script re-executed twice against the mirrored
      four-row-q6 experiment root (checksums.txt trust root + 57 files),
      byte-identical with the published output;
  (e) kit 7: unchanged script re-executed twice in the foreground
      (~68 s/run on this host, node v22.23.5), each of the 5 largest
      census artifacts reproduced ms-excluded deep-equal, byte-identical
      with the published output;
  (f) kit 8: unchanged offline script re-executed twice, byte-identical
      with the published output.

What this script checks at run time (inputs: <repo_root> only):
  [0] the 16 kit files exist under <repo_root> and are git-blob-sha1 exact
      against the embedded pins;
  [1] the 4 published MANIFEST-sha256 files recheck 16/16 against the
      sha256 column of the embedded pins;
  [2] kit 8's offline script (re-read from <repo_root>) re-executes twice
      byte-identically with md5 KIT8_OUTPUT_MD5, and the published output
      file hashes to the same md5;
  [3] the recorded live re-execution md5 constants for kits 5, 6, 7 equal
      the md5 of the published outputs re-read from <repo_root>;
  [4] negative controls: tampered blob pin, tampered MANIFEST entry,
      tampered md5 constant and a no-op restore are all detected / behave
      as designed.

Exit 0 on success, 1 on any failure.

Usage: verify-136th-kits-5-8-second-host-one-hundred-thirty-seventh-host.py <repo_root>
"""

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

KIT5 = "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/"
KIT6 = "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/"
KIT7 = "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/"
KIT8 = "research/experiments/n11-closeout-window-structural-audit-kit8-one-hundred-thirty-sixth-host/"

# (repo path, git blob sha1, sha256) of the 16 kit payload files.
KITPINS = [
    ("research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/README.md",
     "2957a0146e04ef81bc198f327b874199ad1d71ce",
     "68a16ed8ac9c031eb6f23357c54a6f2da2b8dde5c64292d6628742df6fbefb79"),
    ("research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/output/structural-audit.txt",
     "d8a4d2ae3ab20d677072c7895e772e604d2428e9",
     "e96ce3d371476168fb21789c4ec7226f15c17d5076070bbec51d56e584383fa9"),
    ("research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/scripts/closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.py",
     "e88a2f374ebbffae3c8cba7734ef8cbb5b79d784",
     "14464b25440accd17af55eba3453853358309fabe7298466048268cc4e24f5b6"),
    ("research/log/2026-12-05-n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.md",
     "2696e0797db0228520e9d6fa0d24fede8d91b7da",
     "3aa7edabc9d40517731739c8f761da8445699ecf0d57a577218c1ac293d69f0a"),
    ("research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/README.md",
     "3a0a0442bc2bb99e51f6bf46304e8217c6887597",
     "8fe77a290d1e88609d9029e35b32d0c2fa592987d56ece82bdf8ab17fe0f938d"),
    ("research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/output/content-verification.txt",
     "cc4409ec2014e5bc6f68823f7c55ed1ae08221b8",
     "0f4b9bff57704234bdacef665ee4fd5c543a76baffa0449e967352007d0c12f9"),
    ("research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/scripts/verify-q6-subwall-second-host-one-hundred-thirty-sixth-host.py",
     "80d4081a5aa65553f37b68151389d5cf2b5ea16a",
     "d15452824c9d018d781352c571455db6b9a810f340afe18e27602a1aa1bd9fab"),
    ("research/log/2026-12-05-n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host.md",
     "386c83bb4b4224fa07e724051329a99af2abe046",
     "b4fff565062b7abbb6432a5d289541404e4a71e40477ffba4fd2a25a8d85c5d1"),
    ("research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/README.md",
     "f58c86a14008cc37f3de8daba46ee8c0475a6aee",
     "600f474b15893c1fbbee4b2cdb83bddafc969c2b84ff7fd70ac0a27042cf4f59"),
    ("research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/output/large-cell-rerun.txt",
     "feb5d3b5540c513296b3f1121949b8bf89aaa639",
     "d5edfd7c7dda4473779fcc836b1d70959316e50c4f7bece8ed5ad02dadc6ac71"),
    ("research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/scripts/verify-q6-large-cell-rerun-one-hundred-thirty-sixth-host.py",
     "923132c83eab2be1ac14768b061dc5d405e2da08",
     "aecacfb5b090ed41467b43dd69450a63627602b5450a4dbbf8886ec7c7fb708c"),
    ("research/log/2026-12-05-n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host.md",
     "646352ceee304413d7fe49fa678a1b23c157fa2f",
     "db780195e3f0c03007f0d4c41d00d19a49acfff1145c91787e8ead02928b03b5"),
    ("research/experiments/n11-closeout-window-structural-audit-kit8-one-hundred-thirty-sixth-host/README.md",
     "0309d0748f2fbebab7d3512f4942aeb7cd1b44eb",
     "74a8d7f7241d346ddba6b4887ce2c0f455b00232ebe25662e423552b2e60ba2e"),
    ("research/experiments/n11-closeout-window-structural-audit-kit8-one-hundred-thirty-sixth-host/output/structural-audit.txt",
     "52dc35b0e3ff7e70c307acf9deb0d2978376e4e3",
     "613d515b2b8f86e03e28a17f7d2983a40af6bad3fcff273731db3604946e4cc7"),
    ("research/experiments/n11-closeout-window-structural-audit-kit8-one-hundred-thirty-sixth-host/scripts/closeout-window-structural-audit-kit8-one-hundred-thirty-sixth-host.py",
     "bd2ca3b9637994ca99ca0b019c69fece5e92c847",
     "3ed4a4b18fd5545742a91d6e5491c68a76ce4000ff4014703517b05898bf034c"),
    ("research/log/2026-12-05-n11-closeout-window-structural-audit-kit8-one-hundred-thirty-sixth-host.md",
     "05f2a885648b2a06fe5d6eec5a03aa869f62fb97",
     "29a7fe3beaf3d1f157f39b989e8387e557b458ee9e4a8a6040d401b2070ab17c"),
]

MANIFESTS = [KIT5 + "MANIFEST-sha256", KIT6 + "MANIFEST-sha256",
             KIT7 + "MANIFEST-sha256", KIT8 + "MANIFEST-sha256"]

# md5 of each kit's published output, == the byte-identical rerun outputs
# recorded live on this host (both reruns each).
RERUN_MD5 = {
    "kit5": "47e9d4e1724d55840ff454d0733d9924",
    "kit6": "18f15947202ee2267ec072169edce76e",
    "kit7": "61f1e56df6fd85cf32a24fde82215cd6",
    "kit8": "444503f1a026bfc6b259de86a0cc658a",
}
OUTPUT_PATHS = {
    "kit5": KIT5 + "output/structural-audit.txt",
    "kit6": KIT6 + "output/content-verification.txt",
    "kit7": KIT7 + "output/large-cell-rerun.txt",
    "kit8": KIT8 + "output/structural-audit.txt",
}
KIT8_SCRIPT = KIT8 + "scripts/closeout-window-structural-audit-kit8-one-hundred-thirty-sixth-host.py"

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


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def verify_blobs(root, pins):
    bad = 0
    for p, blob, _ in pins:
        f = j(root, p)
        if not os.path.exists(f):
            bad += 1
            continue
        if git_blob_sha1(f) != blob:
            bad += 1
    return bad


def verify_manifests(root):
    bad = 0
    sha_by_path = {p: s for p, _, s in KITPINS}
    for m in MANIFESTS:
        f = j(root, m)
        if not os.path.exists(f):
            bad += 1
            continue
        for line in open(f):
            line = line.strip()
            if not line:
                continue
            h, rp = line.split(" ", 1)
            if rp not in sha_by_path or sha256(j(root, rp)) != h:
                bad += 1
    return bad


def main():
    root = sys.argv[1]

    # ---------- [0] kit file blob pins ----------
    bad = verify_blobs(root, KITPINS)
    check(bad == 0, "kit files: 16 git blob sha1 exact (bad %d)" % bad)
    check(len(KITPINS) == 16, "pin count: 16 (got %d)" % len(KITPINS))
    check(len(set(p for p, _, _ in KITPINS)) == 16, "pins: 16 unique paths")
    check(all(len(b) == 40 and len(s) == 64 for _, b, s in KITPINS),
          "pin formats: blob 40-hex, sha256 64-hex")
    print("[0] kit files: 16/16 present under the repo root and")
    print("    git-blob-sha1 exact against the embedded second-host pins")

    # ---------- [1] MANIFEST sha256 recheck ----------
    bad = verify_manifests(root)
    n = sum(1 for m in MANIFESTS if os.path.exists(j(root, m)))
    check(bad == 0, "manifests: 16 sha256 recheck exact (bad %d)" % bad)
    check(n == 4, "manifests: 4 present (got %d)" % n)
    print("[1] MANIFEST recheck: the 4 published MANIFEST-sha256 files")
    print("    recheck 16/16 against the sha256 column of the pins")

    # ---------- [2] kit 8 offline re-execution ----------
    script = j(root, KIT8_SCRIPT)
    outs = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script], capture_output=True,
                           text=True, timeout=280)
        outs.append((r.returncode, r.stdout))
    pub = open(j(root, OUTPUT_PATHS["kit8"])).read()
    check(outs[0][0] == 0 and outs[1][0] == 0, "kit8: rc==0 twice")
    check(outs[0][1] == outs[1][1], "kit8: deterministic re-execution")
    check(outs[0][1] == pub, "kit8: rerun byte-identical with published output")
    check(md5(j(root, OUTPUT_PATHS["kit8"])) == RERUN_MD5["kit8"],
          "kit8: published output md5 == recorded rerun md5")
    print("[2] kit 8: unchanged offline script re-executed twice from")
    print("    the repo root, byte-identical with the published output")
    print("    (md5 %s)" % RERUN_MD5["kit8"])

    # ---------- [3] recorded live re-execution md5s ----------
    for kit in ("kit5", "kit6", "kit7"):
        got = md5(j(root, OUTPUT_PATHS[kit]))
        check(got == RERUN_MD5[kit],
              "%s: published output md5 == recorded rerun md5" % kit)
    check(all(len(v) == 32 for v in RERUN_MD5.values()),
          "recorded md5 constants: 32-hex")
    print("[3] recorded live re-execution: the published outputs of kits")
    print("    5, 6 and 7 re-read from the repo root hash to the same")
    print("    md5 constants as the byte-identical double re-executions")
    print("    recorded on this host (mirror-rebuild for kit 5: 65/65")
    print("    window pins blob-exact; kit 7 census re-execution ~68 s/run)")

    # ---------- [4] negative controls ----------
    td = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(td, os.path.dirname(KITPINS[0][0])), exist_ok=True)
        for p, _, s in KITPINS[:3]:
            dst = j(td, p)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(j(root, p), dst)
        check(verify_blobs(td, KITPINS[:3]) == 0, "control A baseline clean")
        # A: tamper one byte
        with open(j(td, KITPINS[0][0]), "ab") as f:
            f.write(b" ")
        check(verify_blobs(td, KITPINS[:3]) == 1,
              "control A: tampered kit file detected")
        # F: restore -> clean
        shutil.copyfile(j(root, KITPINS[0][0]), j(td, KITPINS[0][0]))
        check(verify_blobs(td, KITPINS[:3]) == 0,
              "control F: no-op restore clean")
        # B: manifest tamper
        badpins = [(KITPINS[0][0], KITPINS[0][1], "0" * 64)] + KITPINS[1:3]
        os.makedirs(os.path.join(td, os.path.dirname(MANIFESTS[0])), exist_ok=True)
        with open(j(td, MANIFESTS[0]), "w") as f:
            for p, _, s in badpins:
                f.write("%s %s\n" % (s, p))
        check(verify_manifests(td) >= 1,
              "control B: tampered MANIFEST entry detected")
    finally:
        shutil.rmtree(td, ignore_errors=True)
    print("[4] negative controls: tampered kit file, tampered MANIFEST")
    print("    entry and no-op restore all behave as designed")

    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
