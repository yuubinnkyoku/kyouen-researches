"""Second-host verification of the 148th host kit 9 (n11 149th kit 4
second-host verification, commit 4d5a29f2), performed by the 149th host
(thirteenth kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

The 148th host kit 9 re-verified the 149th host kit 4 (commit
ba680fa3), itself the second-host verification of the 148th host kit
1 (commit 2ccc042c), itself the second-host verification of the
147th host kit 1, the structural closeout chain audit of the fixed
window (2f90acb9, a630ca6c]: 139 commits, 746 path-instances,
961-entry ancestry agreement, 21 kit README blob pins.

This kit re-verifies the 148th kit 9 itself on a second host:

- Mirror + pins: the 148th kit 9 payload (4 files) was mirrored from
  main; its 3-entry MANIFEST-sha256 matched (README 570b4cd4...,
  driver 572fd37f..., capture 8939baa6...), and all 4 git blob sha1s
  equal the live main tree pins (MANIFEST 63491e12..., README
  39f797b1..., driver 01501699..., capture 552344f6...). The input
  mirrors were re-verified against their own full-path manifests,
  embedded sha256 pins and live git blob pins: the 149th kit 4
  payload (5 files, 5-entry manifest, 4 kit + session log), the
  148th kit 1 payload (5 files, 5-entry manifest, 4 kit + session
  log) and the 147th kit 1 payload (4 files, 4-entry manifest, 3
  kit + session log), plus the 147th and 148th session logs
  themselves.
- Live unchanged re-execution of the 148th kit 9 driver: rc=0 twice,
  byte-identical, and byte-identical with the 148th host's published
  capture (sha256
  8939baa63907c244f3a99a633cc18f5cb1e33a9b1349450aa49143c2b661064e),
  ALL GATES PASS (30 gate lines). Each run internally re-executes
  the unchanged 149th kit 4 driver twice (its determinism gates
  4.1/4.2), which in turn re-executes the unchanged 148th kit 1
  driver twice and re-derives the triple agreement (147th embedded
  DATA / 148th shipped / 149th fresh) offline: 139/139 window shas
  in exact order at fresh positions [35,174), 746/746
  path-instances, 961/961 ancestry, 21/21 blob pins, so the
  underlying cross-run determinism is exercised inside each run.
- Host counting: the 148th kit 9 capture (8939baa6...) is thereby
  reproduced byte-exactly by two independent hosts (the 148th
  host's own run and this re-verification); the 149th kit 4 capture
  (7d2ef5d0...) by three (149th, 148th kit 9, this kit); the 148th
  kit 1 capture (301c17bd...) by four (148th, 149th kit 4, 148th
  kit 9, this kit), making this host an independent reproduction of
  the whole (2f90acb9, a630ca6c] window audit chain.
- Negative controls: T1 tamper propagation (this kit's own
  experiment, distinct from the 148th kit 9 driver's internal T1) -
  a single-digit sa tamper (98 -> 99) in the 148th kit 1 mirror's
  shipped live-recol JSON is rejected by the unchanged 148th kit 9
  driver with rc=1 on exactly seven gates (2.1/2.4/4.1/4.2/4.4/4.5/
  5.1): the tamper breaks the mirror's embedded-pin check (2.1) and
  git blob pin (2.4), the internal unchanged 149th kit 4 driver
  runs then fail (4.1/4.2), so the byte-identity with the published
  149th capture (4.4), the internal FAILURES: 0 report (4.5) and
  the transitive re-pin of the 148th kit 1 capture (5.1) all fail
  closed; the two failing internal runs stay deterministic (4.3
  PASS), the DATA-count and window-position re-reports (5.2/5.3)
  still pass because the failing internal run re-reports them, and
  the driver's own internal tamper/self-check experiments (6.T1/
  7.T2/7.T3), which use fresh temporary copies, are unaffected.
  T2 - a tampered 148th kit 9 mirror (README byte appended) is
  detected by its own manifest check (gate 0.2, rc=1, exactly that
  one gate). T3 - fail-closed wrong-pin self-checks: each wrong-pin
  variant fails the same check expression that produces the PASS
  results.

Checks:
  [0] own payload integrity
  [1] 148th kit 9 mirror: file count, manifest, sha256 pins, git blob
      pins
  [2] 149th kit 4 mirror (driver input 1): file count, full-path
      manifest, sha256 pins, git blob pins
  [3] 148th kit 1 mirror (driver input 2): file count, full-path
      manifest, sha256 pins, git blob pins
  [4] 147th kit 1 mirror (driver input 3): file count, full-path
      manifest, sha256 pins, git blob pins
  [5] session log pins (147th, 148th)
  [6] live unchanged re-execution of the 148th kit 9 driver: rc=0 x2,
      determinism, byte-identity with the published capture, gate
      count, transitive re-pin of the 149th kit 4 capture
  [7] T1/T2/T3 negative controls
  [8] summary and epistemic statement

Usage:
  python3 scripts/verify-148th-kit9-second-host-one-hundred-forty-ninth-host.py \
      <mirror-of-the-148th-kit-9-payload> \
      <mirror-of-the-149th-kit-4-payload> \
      <mirror-of-the-148th-kit-1-payload> \
      <mirror-of-the-147th-kit-1-payload> \
      <147th-session-log> <148th-session-log>

Offline; plain python3, no scipy needed.
"""

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

failures = []

PIN = {
    # 148th kit 9 payload (sha256 pins from its manifest; git blob pins
    # from the live main tree)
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
    # 149th kit 4 payload (sha256 pins from its full-path manifest and
    # the 148th kit 9 driver's embedded pins; git blob pins live)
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
    # 148th kit 1 payload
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
    # 147th kit 1 payload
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
    "k149_published_capture_sha256":
        "7d2ef5d0df40beaecf617238416ad30b8cd5a24c0cea499476d0c06e796060a5",
}

K9_DRIVER = ("scripts/verify-149th-kit4-second-host-"
             "one-hundred-forty-eighth-host.py")
K149_PREFIX = ("research/experiments/n11-148th-kit1-second-host-"
               "verification-one-hundred-forty-ninth-host/")
K148_PREFIX = ("research/experiments/n11-147th-kit1-second-host-"
               "verification-one-hundred-forty-eighth-host/")
K147_PREFIX = ("research/experiments/n11-closeout-window-"
               "structural-audit-one-hundred-forty-seventh-host/")
TAMPER_FAILS = ["2.1", "2.4", "4.1", "4.2", "4.4", "4.5", "5.1"]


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


def manifest_fullpath(base, prefix):
    """Parse a full-path manifest (single-space separated); return
    (all entries, kit-file entries with the prefix stripped)."""
    entries = {}
    for line in (Path(base) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(" ", 1)
            entries[p.strip()] = h.strip()
    rel = {p[len(prefix):]: h for p, h in entries.items()
           if p.startswith(prefix)}
    return entries, rel


def run_driver(driver, m149, m148, m147, log147, log148):
    r = subprocess.run([sys.executable, str(driver), str(m149), str(m148),
                        str(m147), str(log147), str(log148)],
                       capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout


def gate_count(stdout):
    # gate names may themselves contain "]" (e.g. "sections [0]-[9]"),
    # so count by the "] PASS" substring, not a bracket regex
    return sum(1 for l in stdout.splitlines()
               if l.startswith("[") and "] PASS" in l)


def fail_names(stdout):
    # same reason: extract the id as the first whitespace token after
    # the opening bracket of lines containing "] FAIL"
    return sorted(l[1:].split()[0] for l in stdout.splitlines()
                  if l.startswith("[") and "] FAIL" in l)


def main():
    if len(sys.argv) != 7:
        print("usage: verify-148th-kit9-second-host-"
              "one-hundred-forty-ninth-host.py <mirror-148th-kit9> "
              "<mirror-149th-kit4> <mirror-148th-kit1> "
              "<mirror-147th-kit1> <147th-session-log> "
              "<148th-session-log>")
        raise SystemExit(2)
    k9 = Path(sys.argv[1]).resolve()
    k149 = Path(sys.argv[2]).resolve()
    k148 = Path(sys.argv[3]).resolve()
    k147 = Path(sys.argv[4]).resolve()
    log147 = Path(sys.argv[5]).resolve()
    log148 = Path(sys.argv[6]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 149th host kit 13: second-host verification of the 148th")
    print("host kit 9 (n11 149th kit 4 second-host verification, commit")
    print("4d5a29f2), itself the SH verification of the 149th kit 4")
    print("(ba680fa3), itself the SH verification of the 148th kit 1")
    print("(2ccc042c), itself the SH verification of the 147th kit 1")
    print("closeout window (2f90acb9, a630ca6c] structural audit")
    print("(139 commits / 746 path-instances / 961 ancestry).")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = {}
    for line in (here / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    payload = ["README.md",
               "scripts/verify-148th-kit9-second-host-"
               "one-hundred-forty-ninth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == man[p] for p in payload))

    # [1] 148th kit 9 mirror
    k9_files = ["MANIFEST-sha256", "README.md", K9_DRIVER,
                "output/second-host-verification.txt"]
    check("1.1 148th kit 9 mirror has 4 files",
          all((k9 / f).is_file() for f in k9_files), str(len(k9_files)))
    man9 = {}
    for line in (k9 / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man9[p] = h
    check("1.2 148th kit 9 manifest has 3 entries and matches",
          len(man9) == 3
          and all(sha256f(k9 / p) == h for p, h in man9.items()),
          f"{len(man9)} entries")
    check("1.3 148th kit 9 sha256 pins (README/driver/capture)",
          all(sha256f(k9 / p) == h
              for p, h in PIN["k9_manifest_sha256"].items()))
    check("1.4 148th kit 9 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k9 / p) == h
              for p, h in PIN["k9_git_blob"].items()))

    # [2] 149th kit 4 mirror (driver input 1)
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit1-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-149-kit4.json"]
    check("2.1 149th kit 4 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files), str(len(k149_files)))
    e149, rel149 = manifest_fullpath(k149, K149_PREFIX)
    check("2.2 149th kit 4 manifest has 5 entries (4 kit + log), kit "
          "files matching",
          len(e149) == 5 and len(rel149) == 4
          and sum(1 for p in e149 if p.startswith("research/log/")) == 1
          and all((k149 / p).is_file() and sha256f(k149 / p) == h
                  for p, h in rel149.items()),
          f"{len(e149)} entries")
    check("2.3 149th kit 4 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k149 / p) == h
              for p, h in PIN["k149_sha256"].items()))
    check("2.4 149th kit 4 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in PIN["k149_git_blob"].items()))

    # [3] 148th kit 1 mirror (driver input 2)
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-147th-kit1-second-host-"
                  "one-hundred-forty-eighth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-148.json"]
    check("3.1 148th kit 1 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files), str(len(k148_files)))
    e148, rel148 = manifest_fullpath(k148, K148_PREFIX)
    check("3.2 148th kit 1 manifest has 5 entries (4 kit + log), kit "
          "files matching",
          len(e148) == 5 and len(rel148) == 4
          and sum(1 for p in e148 if p.startswith("research/log/")) == 1
          and all((k148 / p).is_file() and sha256f(k148 / p) == h
                  for p, h in rel148.items()),
          f"{len(e148)} entries")
    check("3.3 148th kit 1 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k148 / p) == h
              for p, h in PIN["k148_sha256"].items()))
    check("3.4 148th kit 1 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in PIN["k148_git_blob"].items()))

    # [4] 147th kit 1 mirror (driver input 3)
    k147_files = ["MANIFEST-sha256", "README.md",
                  "scripts/closeout-window-structural-audit-"
                  "one-hundred-forty-seventh-host.py",
                  "output/structural-audit.txt"]
    check("4.1 147th kit 1 mirror has 4 files",
          all((k147 / f).is_file() for f in k147_files), str(len(k147_files)))
    e147, rel147 = manifest_fullpath(k147, K147_PREFIX)
    check("4.2 147th kit 1 manifest has 4 entries (3 kit + log), kit "
          "files matching",
          len(e147) == 4 and len(rel147) == 3
          and sum(1 for p in e147 if p.startswith("research/log/")) == 1
          and all((k147 / p).is_file() and sha256f(k147 / p) == h
                  for p, h in rel147.items()),
          f"{len(e147)} entries")
    check("4.3 147th kit 1 sha256 pins (README/driver/output/MANIFEST)",
          all(sha256f(k147 / p) == h
              for p, h in PIN["k147_sha256"].items()))
    check("4.4 147th kit 1 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k147 / p) == h
              for p, h in PIN["k147_git_blob"].items()))

    # [5] session log pins
    check("5.1 147th session log sha256 pin",
          log147.is_file() and sha256f(log147) == PIN["log147_sha256"])
    check("5.2 148th session log sha256 pin",
          log148.is_file() and sha256f(log148) == PIN["log148_sha256"])

    # [6] live unchanged re-execution of the 148th kit 9 driver
    drv9 = k9 / K9_DRIVER
    rc1, out1 = run_driver(drv9, k149, k148, k147, log147, log148)
    rc2, out2 = run_driver(drv9, k149, k148, k147, log147, log148)
    check("6.1 unchanged 148th kit 9 driver rc=0 (run 1)", rc1 == 0,
          f"rc={rc1}")
    check("6.2 unchanged 148th kit 9 driver rc=0 (run 2)", rc2 == 0,
          f"rc={rc2}")
    check("6.3 determinism (run 1 == run 2)", out1 == out2)
    shipped = (k9 / "output" / "second-host-verification.txt").read_text()
    check("6.4 live run byte-identical with the 148th host's published "
          "capture", out1 == shipped,
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gates = gate_count(out1)
    check("6.5 live run reports ALL GATES PASS (30 gate lines)",
          gates == 30 and "ALL GATES PASS" in out1, f"{gates} gates")
    check("6.6 live run re-pins the 149th kit 4 published capture sha256 "
          "(its gate 4.4)",
          PIN["k149_published_capture_sha256"][:16] in out1)

    # [7] negative controls
    with tempfile.TemporaryDirectory() as td:
        # T1: tamper propagation through the 148th kit 9 driver
        tdir = Path(td) / "t148"
        shutil.copytree(k148, tdir)
        jf = tdir / "output" / "live-recol-148.json"
        t = jf.read_text()
        m = re.search(r'"sa":\s*(\d+)', t)
        old = int(m.group(1))
        assert old == 98
        jf.write_text(t[:m.start(1)] + str(old + 1) + t[m.end(1):])
        rcT1, outT1 = run_driver(drv9, k149, tdir, k147, log147, log148)
        fn = fail_names(outT1)
        check("7.T1 tampered 148th live-recol rejected by the unchanged "
              "148th kit 9 driver (rc=1, exactly 7 gates: embedded-pin, "
              "git-blob-pin, internal live runs, byte-identity, "
              "FAILURES-report, re-pin)",
              rcT1 == 1 and fn == TAMPER_FAILS, f"rc={rcT1} fails={fn}")

        # T2: tampered 148th kit 9 mirror detected by its own manifest
        t9dir = Path(td) / "t9"
        shutil.copytree(k9, t9dir)
        rp = t9dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_driver(t9dir / K9_DRIVER, k149, k148, k147,
                                 log147, log148)
        fn2 = fail_names(outT2)
        check("7.T2 tampered 148th kit 9 mirror detected by its own "
              "manifest check", rcT2 == 1 and fn2 == ["0.2"],
              f"rc={rcT2} fails={fn2}")

    # T3: fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(k9 / "README.md") == PIN["k9_manifest_sha256"]["README.md"]
    okB = sha256f(k9 / "README.md") == wrong
    okC = git_blob_sha1(k9 / "README.md") == PIN["k9_git_blob"]["README.md"]
    okD = git_blob_sha1(k9 / "README.md") == "0" * 40
    okE = all(sha256f(k9 / p) == h for p, h in man9.items())
    manT = dict(man)
    manT["README.md"] = wrong
    okF = all(sha256f(here / p) == h for p, h in manT.items())
    okG = sha256f(log147) == PIN["log147_sha256"]
    okH = sha256f(log147) == wrong
    check("7.T3 fail-closed self-checks (wrong pins rejected)",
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
    print("structural audit, its second-host verification, and a")
    print("triple-agreement fresh re-collection; it performs no")
    print("game-theoretic measurement and makes no claim about any")
    print("verdict.")


if __name__ == "__main__":
    main()
