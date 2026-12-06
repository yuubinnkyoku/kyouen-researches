"""Second-host verification of the 150th host kit 10 (n11 149th kit 13
second-host verification, commit 1fd56729), performed by the 154th
host (fourth kit of its session; kits 1-3 re-verified the 149th host
kit 14 and the 150th host kits 8 and 9).

Audit-only. No game-theoretic measurement is made or claimed.

The 150th host kit 10 verified the 149th host kit 13 (commit
68b8ae70, namespace n11-148th-kit9-second-host-verification-one-
hundred-forty-ninth-host), itself the second-host verification of the
148th host kit 9 (commit 4d5a29f2), itself the second-host
verification of the 149th host kit 4 (commit ba680fa3), itself the
second-host verification of the 148th host kit 1 (commit 2ccc042c),
itself the second-host verification of the 147th host kit 1, the
structural closeout chain audit of the window (2f90acb9, a630ca6c]
(139 commits, 746 path-instances, 961 ancestry).

This kit re-verifies the 150th kit 10 itself on a second host:

- Mirror + pins: the 150th kit 10 payload (4 files) was mirrored
  from main; its 3-entry MANIFEST-sha256 matched (README 8be0d091...,
  driver f1ce64b3..., capture b5a6b149...), and all 4 git blob sha1s
  equal the live main tree pins (MANIFEST 57320e14..., README
  1c0f6bc6..., driver bea2c9e6..., capture 629dc322...). The input
  mirrors of the kit 10 driver were re-verified against their own
  manifests, embedded sha256 pins and live git blob pins: the 149th
  kit 13 payload (4 files, 3-entry relative manifest), the 148th kit
  9 payload (4 files, 3-entry relative manifest), the 149th kit 4
  payload (5 files, full-path 5-entry manifest that also pins its
  session log), the 148th kit 1 payload (5 files, full-path 5-entry
  manifest that also pins its session log) and the 147th kit 1
  window-audit payload (4 files, full-path 4-entry manifest that
  also pins its session log); the two session logs (147th and 148th
  host) were re-pinned by sha256.
- Live unchanged re-execution of the 150th kit 10 driver: rc=0
  twice, byte-identical, and byte-identical with the 150th host's
  published capture (sha256
  b5a6b149eefa21d3e0667dca216628d34a7e07753074e91827ceabdfd3b36e1a),
  ALL GATES PASS (34 gate lines, ~35 s per run on this host class).
  Each run internally re-executes the unchanged 149th kit 13 driver
  twice, which re-executes the unchanged 148th kit 9 driver twice,
  which re-runs the unchanged 149th kit 4 driver twice, which
  re-runs the unchanged 148th kit 1 driver twice, which re-verifies
  the unchanged 147th kit 1 window-audit facts, so the underlying
  cross-run determinism of the whole five-generation chain is
  exercised inside each run.
- Host counting: the 150th kit 10 capture (b5a6b149...) is now
  reproduced byte-exactly by two independent hosts (the 150th host's
  own run and this re-verification); the 149th kit 13 capture
  (e1fabc13...) by three; the 148th kit 9 capture (8939baa6...) by
  four; the 149th kit 4 capture (7d2ef5d0...) by five; the 148th kit
  1 capture (301c17bd...) by six; the 147th kit 1 structural audit
  by seven, making this host an eighth host in the 147th kit 1
  window-audit verification chain.
- Negative controls (each measured on this host before being
  pinned): T1a - a tampered 148th kit 1 mirror (README byte
  appended), an input of the kit 10 driver's internal kit 13
  driver, is rejected by the unchanged kit 10 driver with rc=1 on
  exactly ten gates (4.2/4.3/4.4/7.1/7.2/7.4/7.5/7.6/8.T1b/8.T2).
  The tamper breaks the mirror's manifest match, sha256 pins and
  git blob pin; both internal kit 13 driver runs then fail rc, so
  the byte-identity, gate-count, ALL-GATES-PASS and kit 9 capture
  re-pin gates all fail closed. The driver's own internal T1 still
  passes (its sa-tamper copy of the README-tampered mirror hits the
  same expected kit 13 driver failure set, because the README
  tamper does not touch the live-recol JSON the sa precondition
  reads), but its internal T1b and T2 controls, which run against
  the mirrors passed on the command line, are contaminated (the
  same non-isolation already disclosed by the 154th host kits 1-3
  and the 150th host kit 10 itself). T1b - a tampered 149th kit 13
  mirror (README byte appended) is rejected with rc=1 on exactly
  nine gates (1.2/1.4/7.1/7.2/7.4/7.5/8.T1/8.T1b/8.T3): the
  driver's gate 1.3 still passes because it compares the
  (untampered) manifest text against the embedded pins rather than
  the live file hashes - an honest structural observation; the
  manifest-match and blob-pin gates close the net. Both internal
  kit 13 driver runs fail rc (the kit 13 driver's own manifest gate
  0.2 fails on the tampered mirror), the internal T1/T1b controls
  are contaminated, the internal T2 still passes (its tampered
  copy of the already-tampered mirror fails exactly its own
  manifest gate) and the internal T3 wrong-pin self-check reads
  the tampered mirror and fails. T2 - a tampered 150th kit 10
  mirror (README byte appended) is detected by its own manifest
  check (gate 0.2, rc=1, exactly that one gate). T3 - fail-closed
  wrong-pin self-checks: each wrong-pin variant fails the same
  check expression that produces the PASS results.

Checks:
  [0] own payload integrity
  [1] 150th kit 10 mirror: file count, manifest, sha256 pins, git
      blob pins
  [2] 149th kit 13 mirror (kit 10 driver input 1): file count,
      manifest, sha256 pins, git blob pins
  [3] 148th kit 9 mirror (kit 10 driver input 2): file count,
      manifest, sha256 pins, git blob pins
  [4] 149th kit 4 mirror (kit 10 driver input 3): file count,
      full-path manifest (4 kit files + its session log), sha256
      pins, git blob pins
  [5] 148th kit 1 mirror (kit 10 driver input 4): file count,
      full-path manifest (4 kit files + its session log), sha256
      pins, git blob pins
  [6] 147th kit 1 mirror (kit 10 driver input 5): file count,
      full-path manifest (3 kit files + its session log), sha256
      pins, git blob pins
  [7] 147th/148th session log sha256 pins
  [8] live unchanged re-execution of the 150th kit 10 driver: rc=0
      x2, determinism, byte-identity with the published capture,
      gate count, kit 13 capture re-pin
  [9] chain facts re-derived inside the live runs
  [10] T1a/T1b/T2/T3 negative controls

Usage:
  python3 scripts/verify-150th-kit10-second-host-one-hundred-fifty-fourth-host.py \
      <mirror-of-the-150th-kit-10-payload> \
      <mirror-of-the-149th-kit-13-payload> \
      <mirror-of-the-148th-kit-9-payload> \
      <mirror-of-the-149th-kit-4-payload> \
      <mirror-of-the-148th-kit-1-payload> \
      <mirror-of-the-147th-kit-1-payload> \
      <147th-session-log> <148th-session-log>

Offline; plain python3, no scipy needed. One kit-10-driver run takes
~35 s on this host class (it nests four driver generations); the
whole driver including the tamper controls takes a few minutes.

Generated by Mistral Vibe.
"""

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PIN = {
    # 150th kit 10 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
    "k10_manifest_sha256": {
        "README.md":
            "8be0d0911aa16eec29a5e5374521bc4341ceccf076d9f7c52ba8fd96d0bfc399",
        "scripts/verify-149th-kit13-second-host-one-hundred-fiftieth-host.py":
            "f1ce64b3d43c98c6d823d287ceebc5b404fd19c59a8c78d868b788730d6a43e0",
        "output/second-host-verification.txt":
            "b5a6b149eefa21d3e0667dca216628d34a7e07753074e91827ceabdfd3b36e1a",
    },
    "k10_git_blob": {
        "MANIFEST-sha256":
            "57320e140e93ca169e2f7fbbae727a9c5c6bf892",
        "README.md":
            "1c0f6bc6e4275953807a6ed79928e83f38295d2a",
        "scripts/verify-149th-kit13-second-host-one-hundred-fiftieth-host.py":
            "bea2c9e6c59eec8eb6de1514c689cabdd8a220c4",
        "output/second-host-verification.txt":
            "629dc3220d4375ce980931cf98fd55623149d8a1",
    },
    # 149th kit 13 payload (kit 10 driver input 1; relative 3-entry
    # manifest)
    "k13_manifest_sha256": {
        "README.md":
            "dcdaa6ed839e28400df81693c71ee9ac9bfbe4189437a28a6cc1a523b695781f",
        "scripts/verify-148th-kit9-second-host-one-hundred-forty-ninth-host.py":
            "ceeefd1735dcc7e1a4bcb75874739a74014a36e69b7b327dcdd704453f47cab4",
        "output/second-host-verification.txt":
            "e1fabc13def0cddd0da74cf6c809cc133f069ff381340bdae1aabab2376614eb",
    },
    "k13_git_blob": {
        "MANIFEST-sha256":
            "e812aedbe31b0ea058920698f0247a765df4442f",
        "README.md":
            "ec3e32bd46266730d18db8531a87d0cea5a5162a",
        "scripts/verify-148th-kit9-second-host-one-hundred-forty-ninth-host.py":
            "90d175e679c7cf774870866bbc92de6bcc0a3b17",
        "output/second-host-verification.txt":
            "3ee8da66a9783383d90a0c67bfbc4aef5bb6d4c6",
    },
    # 148th kit 9 payload (kit 10 driver input 2; relative 3-entry
    # manifest)
    "k9_manifest_sha256": {
        "README.md":
            "570b4cd47f2dfe4509e48987d2c0ede7543681f44d18e6cc3f533962233b307d",
        "scripts/verify-149th-kit4-second-host-one-hundred-forty-eighth-host.py":
            "572fd37f920f5a623c2ec1234e37e1697bd6f721446a6f9ac395065cb8a650e2",
        "output/second-host-verification.txt":
            "8939baa63907c244f3a99a633cc18f5cb1e33a9b1349450aa49143c2b661064e",
    },
    "k9_git_blob": {
        "MANIFEST-sha256": "63491e1248c1623202f7a96781653f9116e3bc9a",
        "README.md": "39f797b16abc692b4ddc19da5ce477baac234e1b",
        "scripts/verify-149th-kit4-second-host-one-hundred-forty-eighth-host.py":
            "0150169965c7cec2eac632aa889e507eb6e34fb0",
        "output/second-host-verification.txt":
            "552344f6c1e06d09c527c4a47cd46d481e9d4e11",
    },
    # 149th kit 4 payload (kit 10 driver input 3; full-path 5-entry
    # manifest incl. its log)
    "k149_sha256": {
        "README.md":
            "c1ecf9912190056eaa98a11e05fa0fe2eb68de8c4ba3c23f89b1f27908606b98",
        "scripts/verify-148th-kit1-second-host-one-hundred-forty-ninth-host.py":
            "eaa1fed30180965a3c2fc596ba2c497fc771a04e0fc5e03bc95ac76064db97a6",
        "output/second-host-verification.txt":
            "7d2ef5d0df40beaecf617238416ad30b8cd5a24c0cea499476d0c06e796060a5",
        "output/live-recol-149-kit4.json":
            "8ae03acf9edb67c9a5f705fe059ba792dad37bc3869150964b7b000a4b9817eb",
        "MANIFEST-sha256":
            "7e81dcbaaf2e553ba1ef3866d697f59d6d64f14ab165b943f06da1bae3a774cd",
    },
    "k149_git_blob": {
        "MANIFEST-sha256": "d641c06b0231c68d997f1d979163e324ce63142e",
        "README.md": "6390ebc90534becc2da529ee5f918341fc5fcfd7",
        "scripts/verify-148th-kit1-second-host-one-hundred-forty-ninth-host.py":
            "bc385bfcba87cb9f1576ea8928c88c4560ab2bb2",
        "output/second-host-verification.txt":
            "0c151af0b33f1816039fb072148c0531ba569afe",
        "output/live-recol-149-kit4.json":
            "a518116579c3c4102437dfd3f89f0145d5f4805b",
    },
    # 148th kit 1 payload (kit 10 driver input 4; full-path 5-entry
    # manifest incl. its log)
    "k148_sha256": {
        "README.md":
            "357bbbf15b5668ebd7793c322fb8c6fa8ebe2e434e9218e84fb70eaf9eb93f4d",
        "scripts/verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py":
            "65458f313e14bde0f9bae0a850062924a7124fe0ec23a91d99b922ca2c6b3f43",
        "output/second-host-verification.txt":
            "301c17bd78c481870ab4eb6b87a3af2cca59b85627a6ff45dc56e85bdefe5f18",
        "output/live-recol-148.json":
            "f786e846200a1f5714610ed84aa733b2b38c3ad51e8b47f336f72e885b192915",
        "MANIFEST-sha256":
            "f16ec41873d53cd1f3860376e531825efa376bbf790fa83c6f06a0d2d96c7d09",
    },
    "k148_git_blob": {
        "MANIFEST-sha256": "07c0a6668221e5a6739f4c85465d5874aa518cfb",
        "README.md": "6abcf67fc9215bcc1ddcbf605a8c67082ef55324",
        "scripts/verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py":
            "419bdd449c7fd240b961ceac73938622dacfe612",
        "output/second-host-verification.txt":
            "f17e09cfb6dfec58738fd75c674c0724299913a0",
        "output/live-recol-148.json":
            "20e4ed606f1a2b872022a47d955a7b9c4cd5f118",
    },
    # 147th kit 1 payload (kit 10 driver input 5; full-path 4-entry
    # manifest incl. its log)
    "k147_sha256": {
        "README.md":
            "11bfcd3cf8fbb4611fb0832c2dea18bd4cc28f8ee30f9a3e35053fee9da66418",
        "scripts/closeout-window-structural-audit-one-hundred-forty-seventh-host.py":
            "a3ebe9a99464517f5244c67b63212825c70addaf6953e62100919872fb6993c0",
        "output/structural-audit.txt":
            "dbb29eda88c69f0a25ffc690a3e33fbaac4f3ca49f7eaa9d809d296290bb61c2",
        "MANIFEST-sha256":
            "9576eff2c6331d18c3221caf1510074c2e10a7c6df9b4f225d3d3f74916ebbfb",
    },
    "k147_git_blob": {
        "MANIFEST-sha256": "3e36957665e1f7d87d6b79c6b9917ac0529c749d",
        "README.md": "3d0bffdb718f0e8b6fd42b06a708d196da5f0086",
        "scripts/closeout-window-structural-audit-one-hundred-forty-seventh-host.py":
            "d7102d9963ec1775781cc3ab6365b5ed02ab6e6d",
        "output/structural-audit.txt":
            "67b8f7a66a893e45f2172d83f63097d118430547",
    },
    # session logs
    "log147_sha256":
        "2f5231126a0b11485efdcb0dcf9abce234cd40f02669f84b7aec2879f314787a",
    "log148_sha256":
        "d8b6e47e6797fa6a663628b5a48bc417644be36d7ba5ee21fc9d8c37657bfefe",
    # published captures re-pinned through the chain
    "k13_published_capture_sha256":
        "e1fabc13def0cddd0da74cf6c809cc133f069ff381340bdae1aabab2376614eb",
    "k9_published_capture_sha256":
        "8939baa63907c244f3a99a633cc18f5cb1e33a9b1349450aa49143c2b661064e",
}

K10_DRIVER = ("scripts/verify-149th-kit13-second-host-"
              "one-hundred-fiftieth-host.py")
K149_PREFIX = ("research/experiments/n11-148th-kit1-second-host-"
               "verification-one-hundred-forty-ninth-host/")
K148_PREFIX = ("research/experiments/n11-147th-kit1-second-host-"
               "verification-one-hundred-forty-eighth-host/")
K147_PREFIX = ("research/experiments/n11-closeout-window-"
               "structural-audit-one-hundred-forty-seventh-host/")
T1A_FAILS = ["4.2", "4.3", "4.4", "7.1", "7.2", "7.4", "7.5", "7.6",
             "8.T1b", "8.T2"]
T1B_FAILS = ["1.2", "1.4", "7.1", "7.2", "7.4", "7.5",
             "8.T1", "8.T1b", "8.T3"]

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git_blob_sha1(p):
    data = Path(p).read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0"
                        + data).hexdigest()


def check(name, ok, detail=""):
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def manifest_rel(base):
    entries = {}
    for line in (Path(base) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            entries[p.strip()] = h.strip()
    return entries


def manifest_fullpath(base, prefix):
    entries = {}
    for line in (Path(base) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(" ", 1)
            entries[p.strip()] = h.strip()
    rel = {p[len(prefix):]: h for p, h in entries.items()
           if p.startswith(prefix)}
    return entries, rel


def gate_count(stdout):
    return sum(1 for l in stdout.splitlines()
               if l.startswith("[") and "] PASS" in l)


def gate_lines(stdout):
    return sum(1 for l in stdout.splitlines()
               if l.startswith("["))


def fail_names(stdout):
    return sorted(l[1:].split()[0] for l in stdout.splitlines()
                  if l.startswith("[") and "] FAIL" in l)


def run_driver7(driver, k13, k9, k149, k148, k147, log147, log148):
    r = subprocess.run([sys.executable, str(driver), str(k13), str(k9),
                        str(k149), str(k148), str(k147),
                        str(log147), str(log148)],
                       capture_output=True, text=True, timeout=900)
    return r.returncode, r.stdout


def main():
    if len(sys.argv) != 9:
        print("usage: verify-150th-kit10-second-host-"
              "one-hundred-fifty-fourth-host.py <mirror-150th-kit10> "
              "<mirror-149th-kit13> <mirror-148th-kit9> "
              "<mirror-149th-kit4> <mirror-148th-kit1> "
              "<mirror-147th-kit1> <147th-session-log> "
              "<148th-session-log>")
        raise SystemExit(2)
    k10 = Path(sys.argv[1]).resolve()
    k13 = Path(sys.argv[2]).resolve()
    k9 = Path(sys.argv[3]).resolve()
    k149 = Path(sys.argv[4]).resolve()
    k148 = Path(sys.argv[5]).resolve()
    k147 = Path(sys.argv[6]).resolve()
    log147 = Path(sys.argv[7]).resolve()
    log148 = Path(sys.argv[8]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 154th host kit 4: second-host verification of the 150th")
    print("host kit 10 (n11 149th kit 13 second-host verification,")
    print("commit 1fd56729), itself the SH verification of the 149th")
    print("kit 13 (68b8ae70), itself the SH verification of the 148th")
    print("kit 9 (4d5a29f2), itself the SH verification of the 149th")
    print("kit 4 (ba680fa3), itself the SH verification of the 148th")
    print("kit 1 (2ccc042c), itself the SH verification of the 147th")
    print("kit 1 closeout window (2f90acb9, a630ca6c] structural audit")
    print("(139 commits / 746 path-instances / 961 ancestry).")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = manifest_rel(here)
    payload = ["README.md",
               "scripts/verify-150th-kit10-second-host-"
               "one-hundred-fifty-fourth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == h for p, h in man.items()))

    # [1] 150th kit 10 mirror
    k10_files = ["MANIFEST-sha256", "README.md", K10_DRIVER,
                 "output/second-host-verification.txt"]
    check("1.1 150th kit 10 mirror has 4 files",
          all((k10 / f).is_file() for f in k10_files), str(len(k10_files)))
    man10 = manifest_rel(k10)
    check("1.2 150th kit 10 manifest has 3 entries and matches",
          len(man10) == 3
          and all(sha256f(k10 / p) == h for p, h in man10.items()),
          f"{len(man10)} entries")
    check("1.3 150th kit 10 sha256 pins (README/driver/capture)",
          all(sha256f(k10 / p) == h
              for p, h in PIN["k10_manifest_sha256"].items()))
    check("1.4 150th kit 10 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k10 / p) == h
              for p, h in PIN["k10_git_blob"].items()))

    # [2] 149th kit 13 mirror (kit 10 driver input 1)
    k13_files = ["MANIFEST-sha256", "README.md",
                 "scripts/verify-148th-kit9-second-host-"
                 "one-hundred-forty-ninth-host.py",
                 "output/second-host-verification.txt"]
    check("2.1 149th kit 13 mirror has 4 files",
          all((k13 / f).is_file() for f in k13_files), str(len(k13_files)))
    man13 = manifest_rel(k13)
    check("2.2 149th kit 13 manifest has 3 entries and matches",
          len(man13) == 3
          and all(sha256f(k13 / p) == h for p, h in man13.items()),
          f"{len(man13)} entries")
    check("2.3 149th kit 13 sha256 pins (README/driver/capture)",
          all(sha256f(k13 / p) == h
              for p, h in PIN["k13_manifest_sha256"].items()))
    check("2.4 149th kit 13 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k13 / p) == h
              for p, h in PIN["k13_git_blob"].items()))

    # [3] 148th kit 9 mirror (kit 10 driver input 2)
    k9_files = ["MANIFEST-sha256", "README.md",
                "scripts/verify-149th-kit4-second-host-"
                "one-hundred-forty-eighth-host.py",
                "output/second-host-verification.txt"]
    check("3.1 148th kit 9 mirror has 4 files",
          all((k9 / f).is_file() for f in k9_files), str(len(k9_files)))
    man9 = manifest_rel(k9)
    check("3.2 148th kit 9 manifest has 3 entries and matches",
          len(man9) == 3
          and all(sha256f(k9 / p) == h for p, h in man9.items()),
          f"{len(man9)} entries")
    check("3.3 148th kit 9 sha256 pins (README/driver/capture)",
          all(sha256f(k9 / p) == h
              for p, h in PIN["k9_manifest_sha256"].items()))
    check("3.4 148th kit 9 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k9 / p) == h
              for p, h in PIN["k9_git_blob"].items()))

    # [4] 149th kit 4 mirror (kit 10 driver input 3)
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit1-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-149-kit4.json"]
    check("4.1 149th kit 4 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files),
          str(len(k149_files)))
    e149, rel149 = manifest_fullpath(k149, K149_PREFIX)
    check("4.2 149th kit 4 manifest has 5 entries (4 kit + log), kit "
          "files matching",
          len(e149) == 5 and len(rel149) == 4
          and sum(1 for p in e149 if p.startswith("research/log/")) == 1
          and all((k149 / p).is_file() and sha256f(k149 / p) == h
                  for p, h in rel149.items()),
          f"{len(e149)} entries")
    check("4.3 149th kit 4 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k149 / p) == h
              for p, h in PIN["k149_sha256"].items()))
    check("4.4 149th kit 4 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in PIN["k149_git_blob"].items()))

    # [5] 148th kit 1 mirror (kit 10 driver input 4)
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-147th-kit1-second-host-"
                  "one-hundred-forty-eighth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-148.json"]
    check("5.1 148th kit 1 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files),
          str(len(k148_files)))
    e148, rel148 = manifest_fullpath(k148, K148_PREFIX)
    check("5.2 148th kit 1 manifest has 5 entries (4 kit + log), kit "
          "files matching",
          len(e148) == 5 and len(rel148) == 4
          and sum(1 for p in e148 if p.startswith("research/log/")) == 1
          and all((k148 / p).is_file() and sha256f(k148 / p) == h
                  for p, h in rel148.items()),
          f"{len(e148)} entries")
    check("5.3 148th kit 1 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k148 / p) == h
              for p, h in PIN["k148_sha256"].items()))
    check("5.4 148th kit 1 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in PIN["k148_git_blob"].items()))

    # [6] 147th kit 1 mirror (kit 10 driver input 5)
    k147_files = ["MANIFEST-sha256", "README.md",
                  "scripts/closeout-window-structural-audit-"
                  "one-hundred-forty-seventh-host.py",
                  "output/structural-audit.txt"]
    check("6.1 147th kit 1 mirror has 4 files",
          all((k147 / f).is_file() for f in k147_files),
          str(len(k147_files)))
    e147, rel147 = manifest_fullpath(k147, K147_PREFIX)
    check("6.2 147th kit 1 manifest has 4 entries (3 kit + log), kit "
          "files matching",
          len(e147) == 4 and len(rel147) == 3
          and sum(1 for p in e147 if p.startswith("research/log/")) == 1
          and all((k147 / p).is_file() and sha256f(k147 / p) == h
                  for p, h in rel147.items()),
          f"{len(e147)} entries")
    check("6.3 147th kit 1 sha256 pins (README/driver/output/MANIFEST)",
          all(sha256f(k147 / p) == h
              for p, h in PIN["k147_sha256"].items()))
    check("6.4 147th kit 1 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k147 / p) == h
              for p, h in PIN["k147_git_blob"].items()))

    # [7] session log pins
    check("7.1 147th session log sha256 pin",
          log147.is_file() and sha256f(log147) == PIN["log147_sha256"])
    check("7.2 148th session log sha256 pin",
          log148.is_file() and sha256f(log148) == PIN["log148_sha256"])

    # [8] live unchanged re-execution of the 150th kit 10 driver
    drv10 = k10 / K10_DRIVER
    rc1, out1 = run_driver7(drv10, k13, k9, k149, k148, k147,
                            log147, log148)
    rc2, out2 = run_driver7(drv10, k13, k9, k149, k148, k147,
                            log147, log148)
    check("8.1 unchanged 150th kit 10 driver rc=0 (run 1)", rc1 == 0,
          f"rc={rc1}")
    check("8.2 unchanged 150th kit 10 driver rc=0 (run 2)", rc2 == 0,
          f"rc={rc2}")
    check("8.3 determinism (run 1 == run 2)", out1 == out2)
    shipped = (k10 / "output" /
               "second-host-verification.txt").read_text()
    check("8.4 live run byte-identical with the 150th host's published "
          "capture", out1 == shipped
          and hashlib.sha256(out1.encode()).hexdigest()
          == PIN["k10_manifest_sha256"]["output/second-host-verification.txt"],
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gates = gate_count(out1)
    check("8.5 live run reports ALL GATES PASS (34 gate lines)",
          gates == 34 and "ALL GATES PASS" in out1, f"{gates} gates")
    check("8.6 live run re-pins the 149th kit 13 published capture "
          "sha256 (its gate 7.4 detail)",
          PIN["k13_published_capture_sha256"][:16] in out1)

    # [9] chain facts re-derived inside the live runs
    check("9.1 148th kit 9 mirror capture sha256 equals the pin whose "
          "presence the live run's gate 7.6 checked",
          sha256f(k9 / "output" / "second-host-verification.txt")
          == PIN["k9_published_capture_sha256"]
          and "[7.6 " in out1 and "] PASS" in
          [l for l in out1.splitlines() if l.startswith("[7.6 ")][0])
    t = (k148 / "output" / "live-recol-148.json").read_text()
    m = re.search(r'"sa":\s*(\d+)', t)
    check("9.2 148th live-recol JSON first sa == 98 (the kit 10 "
          "driver's internal T1 precondition)",
          m is not None and int(m.group(1)) == 98,
          "sa=" + (m.group(1) if m else "none"))
    t2 = (k149 / "output" / "live-recol-149-kit4.json").read_text()
    m2 = re.search(r'"sa":\s*(\d+)', t2)
    check("9.3 149th live-recol JSON first sa == 98 (the kit 10 "
          "driver's internal T1b precondition)",
          m2 is not None and int(m2.group(1)) == 98,
          "sa=" + (m2.group(1) if m2 else "none"))

    # [10] negative controls
    with tempfile.TemporaryDirectory() as td:
        # T1a: tampered 148th kit 1 mirror (README byte appended)
        t148dir = Path(td) / "t148"
        shutil.copytree(k148, t148dir)
        rp = t148dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcTa, outTa = run_driver7(drv10, k13, k9, k149, t148dir, k147,
                                  log147, log148)
        fna = fail_names(outTa)
        check("10.T1a tampered 148th kit 1 mirror rejected by the "
              "unchanged 150th kit 10 driver (rc=1, exactly 10 gates: "
              "manifest, sha256 pins, git-blob pin, internal live runs, "
              "byte-identity, gate count, ALL-GATES-PASS, kit 9 "
              "capture re-pin, and the two contaminated internal "
              "T1b/T2 controls)",
              rcTa == 1 and fna == T1A_FAILS
              and gate_lines(outTa) == 34,
              f"rc={rcTa} fails={fna} lines={gate_lines(outTa)}")

        # T1b: tampered 149th kit 13 mirror (README byte appended)
        t13dir = Path(td) / "t13"
        shutil.copytree(k13, t13dir)
        rp = t13dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcTb, outTb = run_driver7(drv10, t13dir, k9, k149, k148, k147,
                                  log147, log148)
        fnb = fail_names(outTb)
        check("10.T1b tampered 149th kit 13 mirror rejected by the "
              "unchanged 150th kit 10 driver (rc=1, exactly 9 gates: "
              "manifest, git-blob pin, internal live runs, "
              "byte-identity, gate count, ALL-GATES-PASS, the two "
              "contaminated internal T1/T1b controls, and the internal "
              "T3 wrong-pin self-check reading the tampered mirror)",
              rcTb == 1 and fnb == T1B_FAILS
              and gate_lines(outTb) == 34,
              f"rc={rcTb} fails={fnb} lines={gate_lines(outTb)}")

        # T2: tampered 150th kit 10 mirror detected by its own manifest
        t10dir = Path(td) / "t10"
        shutil.copytree(k10, t10dir)
        rp = t10dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_driver7(t10dir / K10_DRIVER, k13, k9, k149,
                                  k148, k147, log147, log148)
        fn2 = fail_names(outT2)
        check("10.T2 tampered 150th kit 10 mirror detected by its own "
              "manifest check", rcT2 == 1 and fn2 == ["0.2"],
              f"rc={rcT2} fails={fn2}")

    # T3: fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(k10 / "README.md") == PIN["k10_manifest_sha256"]["README.md"]
    okB = sha256f(k10 / "README.md") == wrong
    okC = git_blob_sha1(k10 / "README.md") == PIN["k10_git_blob"]["README.md"]
    okD = git_blob_sha1(k10 / "README.md") == "0" * 40
    okE = all(sha256f(k9 / p) == h for p, h in man9.items())
    manT = dict(man)
    manT["README.md"] = wrong
    okF = all(sha256f(here / p) == h for p, h in manT.items())
    okG = sha256f(log147) == PIN["log147_sha256"]
    okH = sha256f(log147) == wrong
    check("10.T3 fail-closed self-checks (wrong pins rejected)",
          okA and not okB and okC and not okD and okE and not okF
          and okG and not okH)

    print()
    if failures:
        print(f"summary: FAILURES: {len(failures)} ({', '.join(failures)})")
        raise SystemExit(1)
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a repository closeout-chain")
    print("structural audit and its layers of second-host verification;")
    print("it performs no game-theoretic measurement and makes no claim")
    print("about any verdict.")


if __name__ == "__main__":
    main()
