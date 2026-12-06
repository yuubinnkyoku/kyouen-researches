"""Second-host verification of the 149th host kit 13 (n11 148th
kit 9 second-host verification, commit 68b8ae70), performed by
the 150th host (tenth kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kit 13 re-verified the 148th host kit 9 (commit
4d5a29f2), itself the second-host verification of the 149th host
kit 4 (commit ba680fa3), itself the second-host verification of
the 148th host kit 1 (commit 2ccc042c), itself the second-host
verification of the 147th host kit 1, the structural closeout
chain audit of the window (2f90acb9, a630ca6c] (139 commits, 746
path-instances, 961 ancestry).

This kit re-verifies the 149th kit 13 itself on a second host:

- Mirror + unchanged re-run: the 149th kit 13 payload (4 files)
  was mirrored from main; its 3-entry MANIFEST-sha256 matched,
  and all 4 git blob sha1s equal the live main tree pins. The
  input mirrors of the kit 13 driver were re-verified against
  their own manifests (the 149th kit 4, 148th kit 1 and 147th
  kit 1 payloads use full-path manifests that also pin their
  session logs) and live git blob pins, and the two session logs
  (147th and 148th host) were re-pinned by sha256.
- Live unchanged re-execution of the 149th kit 13 driver: rc=0
  twice, byte-identical, and byte-identical with the 149th host's
  published capture (sha256
  e1fabc13def0cddd0da74cf6c809cc133f069ff381340bdae1aabab2376614eb),
  ALL GATES PASS (29 gate lines). Each run internally re-executes
  the unchanged 148th kit 9 driver twice (its determinism gates),
  which in turn re-runs the unchanged 149th kit 4 driver twice,
  which re-runs the unchanged 148th kit 1 driver twice, which
  re-verifies the 147th kit 1 window facts, so the underlying
  cross-run determinism is exercised inside each run. The 149th
  kit 13 capture is thereby reproduced byte-exactly by two
  independent hosts (the 149th host's own run and this
  re-verification), the 148th kit 9 capture (8939baa6...) by
  three, the 149th kit 4 capture (7d2ef5d0...) by four, the 148th
  kit 1 capture (301c17bd...) by five, and the 147th kit 1
  structural audit by six, making this host a seventh host in
  the 147th kit 1 window-audit verification chain.
- Negative controls: T1 tamper propagation (this kit's own
  experiment, distinct from the kit 13 driver's internal T1) - a
  single-character tamper (+1 on the first "sa" stats additions,
  98 -> 99) in the 148th kit 1 mirror's live-recol JSON is
  rejected by the unchanged kit 13 driver with rc=1 on exactly
  seven gates (3.2/3.3/3.4/6.1/6.2/6.4/6.5), the driver then
  aborting fail-closed on its own internal-T1 precondition
  assert (its negative-control section expects the untampered
  98), so its 7.* gates are never printed (26 gate lines of 29).
  T1b: the same tamper in the 149th kit 4 mirror's live-recol
  JSON is rejected with rc=1 on exactly nine gates (2.2/2.3/2.4/
  6.1/6.2/6.4/6.5/7.T1/7.T2, all 29 gate lines printed - the
  driver's own internal T1 and T2 experiments then also see
  the tampered input mirror, so their expected internal fail
  sets no longer match). T2: a tampered kit 13 mirror (README
  byte appended) is detected by its own manifest check (gate
  0.2, rc=1, the only failing gate). T3: fail-closed wrong-pin
  self-checks - each wrong-pin variant fails the same check
  expression that produces the PASS results.

Usage:
    verify-149th-kit13-second-host-one-hundred-fiftieth-host.py \
        <fresh-mirror-of-the-149th-kit-13-payload> \
        <fresh-mirror-of-the-148th-kit-9-payload> \
        <fresh-mirror-of-the-149th-kit-4-payload> \
        <fresh-mirror-of-the-148th-kit-1-payload> \
        <fresh-mirror-of-the-147th-kit-1-payload> \
        <147th-session-log> <148th-session-log>
"""

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PIN = {
    # 149th kit 13 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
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
    # 148th kit 9 payload (relative 3-entry manifest)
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
    # 149th kit 4 payload (full-path 5-entry manifest incl. its log)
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
    # 148th kit 1 payload (full-path 5-entry manifest incl. its log)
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
    # 147th kit 1 payload (full-path 4-entry manifest incl. its log)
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
    "k9_published_capture_sha256":
        "8939baa63907c244f3a99a633cc18f5cb1e33a9b1349450aa49143c2b661064e",
    "k13_published_capture_sha256":
        "e1fabc13def0cddd0da74cf6c809cc133f069ff381340bdae1aabab2376614eb",
}

K149_PREFIX = ("research/experiments/n11-148th-kit1-second-host-"
               "verification-one-hundred-forty-ninth-host/")
K148_PREFIX = ("research/experiments/n11-147th-kit1-second-host-"
               "verification-one-hundred-forty-eighth-host/")
K147_PREFIX = ("research/experiments/n11-closeout-window-"
               "structural-audit-one-hundred-forty-seventh-host/")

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
    man = {}
    for line in (Path(base) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    ok = all(sha256f(Path(base) / p) == h for p, h in man.items())
    return ok, man


def manifest_fullpath(base, prefix):
    entries = {}
    for line in (Path(base) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(" ", 1)
            entries[p.strip()] = h.strip()
    rel = {p[len(prefix):]: h for p, h in entries.items()
           if p.startswith(prefix)}
    return entries, rel


def run_driver6(driver, a1, a2, a3, a4, a5, a6):
    r = subprocess.run([sys.executable, str(driver), str(a1), str(a2),
                        str(a3), str(a4), str(a5), str(a6)],
                       capture_output=True, text=True, timeout=900)
    return r.returncode, r.stdout


def fail_names(stdout):
    return sorted(re.findall(r"^\[([0-9A-Za-z.]+)\s[^\]]*\]\sFAIL",
                             stdout, re.M))


def gate_lines(stdout):
    return len(re.findall(r"^\[[0-9A-Za-z.]+", stdout, re.M))


def tamper_sa(json_path):
    t = json_path.read_text()
    m = re.search(r'"sa":\s*(\d+)', t)
    old = int(m.group(1))
    assert old == 98, old
    json_path.write_text(t[:m.start(1)] + str(old + 1) + t[m.end(1):])


def main():
    if len(sys.argv) != 8:
        print("usage: verify-149th-kit13-second-host-"
              "one-hundred-fiftieth-host.py <mirror-149th-kit13> "
              "<mirror-148th-kit9> <mirror-149th-kit4> "
              "<mirror-148th-kit1> <mirror-147th-kit1> "
              "<147th-session-log> <148th-session-log>")
        raise SystemExit(2)
    k13 = Path(sys.argv[1]).resolve()
    k9 = Path(sys.argv[2]).resolve()
    k149 = Path(sys.argv[3]).resolve()
    k148 = Path(sys.argv[4]).resolve()
    k147 = Path(sys.argv[5]).resolve()
    log147 = Path(sys.argv[6]).resolve()
    log148 = Path(sys.argv[7]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 150th host kit 10: second-host verification of the 149th")
    print("host kit 13 (n11 148th kit 9 second-host verification, commit")
    print("68b8ae70), itself the SH verification of the 148th kit 9")
    print("(4d5a29f2), itself the SH verification of the 149th kit 4")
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
               "scripts/verify-149th-kit13-second-host-"
               "one-hundred-fiftieth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == man[p] for p in payload))

    # [1] 149th kit 13 mirror (the verified kit)
    k13_files = ["MANIFEST-sha256", "README.md",
                 "scripts/verify-148th-kit9-second-host-"
                 "one-hundred-forty-ninth-host.py",
                 "output/second-host-verification.txt"]
    check("1.1 149th kit 13 mirror has 4 files",
          all((k13 / f).is_file() for f in k13_files), str(len(k13_files)))
    ok13, man13 = manifest_rel(k13)
    check("1.2 149th kit 13 manifest has 3 entries and matches",
          ok13 and len(man13) == 3, f"{len(man13)} entries")
    check("1.3 149th kit 13 sha256 pins (README/driver/capture)",
          all(man13.get(p) == h
              for p, h in PIN["k13_manifest_sha256"].items()))
    check("1.4 149th kit 13 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k13 / p) == h
              for p, h in PIN["k13_git_blob"].items()))

    # [2] 148th kit 9 mirror (kit 13 driver input 1)
    k9_files = ["MANIFEST-sha256", "README.md",
                "scripts/verify-149th-kit4-second-host-"
                "one-hundred-forty-eighth-host.py",
                "output/second-host-verification.txt"]
    check("2.1 148th kit 9 mirror has 4 files",
          all((k9 / f).is_file() for f in k9_files), str(len(k9_files)))
    ok9, man9 = manifest_rel(k9)
    check("2.2 148th kit 9 manifest has 3 entries and matches",
          ok9 and len(man9) == 3, f"{len(man9)} entries")
    check("2.3 148th kit 9 manifest sha256 pins",
          all(man9.get(p) == h
              for p, h in PIN["k9_manifest_sha256"].items()))
    check("2.4 148th kit 9 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k9 / p) == h
              for p, h in PIN["k9_git_blob"].items()))

    # [3] 149th kit 4 mirror (kit 13 driver input 2)
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit1-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-149-kit4.json"]
    check("3.1 149th kit 4 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files),
          str(len(k149_files)))
    e149, rel149 = manifest_fullpath(k149, K149_PREFIX)
    check("3.2 149th kit 4 manifest has 5 entries (4 kit + log), kit "
          "files matching",
          len(e149) == 5 and len(rel149) == 4
          and sum(1 for p in e149 if p.startswith("research/log/")) == 1
          and all((k149 / p).is_file() and sha256f(k149 / p) == h
                  for p, h in rel149.items()),
          f"{len(e149)} entries")
    check("3.3 149th kit 4 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k149 / p) == h
              for p, h in PIN["k149_sha256"].items()))
    check("3.4 149th kit 4 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in PIN["k149_git_blob"].items()))

    # [4] 148th kit 1 mirror (kit 13 driver input 3)
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-147th-kit1-second-host-"
                  "one-hundred-forty-eighth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-148.json"]
    check("4.1 148th kit 1 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files),
          str(len(k148_files)))
    e148, rel148 = manifest_fullpath(k148, K148_PREFIX)
    check("4.2 148th kit 1 manifest has 5 entries (4 kit + log), kit "
          "files matching",
          len(e148) == 5 and len(rel148) == 4
          and sum(1 for p in e148 if p.startswith("research/log/")) == 1
          and all((k148 / p).is_file() and sha256f(k148 / p) == h
                  for p, h in rel148.items()),
          f"{len(e148)} entries")
    check("4.3 148th kit 1 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k148 / p) == h
              for p, h in PIN["k148_sha256"].items()))
    check("4.4 148th kit 1 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in PIN["k148_git_blob"].items()))

    # [5] 147th kit 1 mirror (kit 13 driver input 4)
    k147_files = ["MANIFEST-sha256", "README.md",
                  "scripts/closeout-window-structural-audit-"
                  "one-hundred-forty-seventh-host.py",
                  "output/structural-audit.txt"]
    check("5.1 147th kit 1 mirror has 4 files",
          all((k147 / f).is_file() for f in k147_files),
          str(len(k147_files)))
    e147, rel147 = manifest_fullpath(k147, K147_PREFIX)
    check("5.2 147th kit 1 manifest has 4 entries (3 kit + log), kit "
          "files matching",
          len(e147) == 4 and len(rel147) == 3
          and sum(1 for p in e147 if p.startswith("research/log/")) == 1
          and all((k147 / p).is_file() and sha256f(k147 / p) == h
                  for p, h in rel147.items()),
          f"{len(e147)} entries")
    check("5.3 147th kit 1 sha256 pins (README/driver/output/MANIFEST)",
          all(sha256f(k147 / p) == h
              for p, h in PIN["k147_sha256"].items()))
    check("5.4 147th kit 1 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k147 / p) == h
              for p, h in PIN["k147_git_blob"].items()))

    # [6] session log pins
    check("6.1 147th session log sha256 pin",
          log147.is_file() and sha256f(log147) == PIN["log147_sha256"])
    check("6.2 148th session log sha256 pin",
          log148.is_file() and sha256f(log148) == PIN["log148_sha256"])

    # [7] live unchanged re-execution of the 149th kit 13 driver
    drv13 = k13 / "scripts" / ("verify-148th-kit9-second-host-"
                               "one-hundred-forty-ninth-host.py")
    rc1, out1 = run_driver6(drv13, k9, k149, k148, k147, log147, log148)
    rc2, out2 = run_driver6(drv13, k9, k149, k148, k147, log147, log148)
    check("7.1 unchanged 149th kit 13 driver rc=0 (run 1)",
          rc1 == 0, f"rc={rc1}")
    check("7.2 unchanged 149th kit 13 driver rc=0 (run 2)",
          rc2 == 0, f"rc={rc2}")
    check("7.3 determinism (run 1 == run 2)", out1 == out2)
    check("7.4 live run byte-identical with the 149th host's "
          "published capture",
          sha256f(k13 / "output" / "second-host-verification.txt")
          == PIN["k13_published_capture_sha256"]
          and hashlib.sha256(out1.encode()).hexdigest()
          == PIN["k13_published_capture_sha256"],
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gates = len(re.findall(r"^\[[0-9A-Za-z.]+[^\]]*\]\sPASS", out1, re.M))
    check("7.5 live run reports ALL GATES PASS (29 gate lines)",
          gates == 29 and "summary: ALL GATES PASS" in out1,
          f"{gates} gates")
    check("7.6 live run re-pins the 148th kit 9 published capture "
          "sha256 (its gate 6.4)",
          PIN["k9_published_capture_sha256"][:16] in out1)

    # [8] negative controls
    with tempfile.TemporaryDirectory() as td:
        # T1: tamper propagation through the kit 13 driver (its
        # input 3, the 148th kit 1 mirror live-recol JSON)
        t148 = Path(td) / "t148"
        shutil.copytree(k148, t148)
        tamper_sa(t148 / "output" / "live-recol-148.json")
        rcT1, outT1 = run_driver6(drv13, k9, k149, t148, k147,
                                  log147, log148)
        fn = fail_names(outT1)
        expect = ["3.2", "3.3", "3.4", "6.1", "6.2", "6.4", "6.5"]
        check("8.T1 tampered 148th live-recol input mirror rejected "
              "by the unchanged kit 13 driver (rc=1, exactly 7 "
              "gates, then fail-closed abort before its 7.* gates; "
              "26 gate lines of 29)",
              rcT1 == 1 and fn == expect and gate_lines(outT1) == 26
              and "summary: ALL GATES PASS" not in outT1,
              f"rc={rcT1} fails={fn} lines={gate_lines(outT1)}")

        # T1b: the same tamper in the kit 13 driver's input 2 (the
        # 149th kit 4 mirror live-recol JSON)
        t149 = Path(td) / "t149"
        shutil.copytree(k149, t149)
        tamper_sa(t149 / "output" / "live-recol-149-kit4.json")
        rcT1b, outT1b = run_driver6(drv13, k9, t149, k148, k147,
                                    log147, log148)
        fnb = fail_names(outT1b)
        expectb = ["2.2", "2.3", "2.4", "6.1", "6.2", "6.4", "6.5",
                   "7.T1", "7.T2"]
        check("8.T1b tampered 149th live-recol input mirror rejected "
              "by the unchanged kit 13 driver (rc=1, exactly 9 "
              "gates incl. its own 7.T1/7.T2; 29 gate lines)",
              rcT1b == 1 and fnb == expectb
              and gate_lines(outT1b) == 29,
              f"rc={rcT1b} fails={fnb} lines={gate_lines(outT1b)}")

        # T2: tampered kit 13 mirror detected by its own manifest
        t13dir = Path(td) / "t13"
        shutil.copytree(k13, t13dir)
        rp = t13dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_driver6(t13dir / "scripts" /
                                  ("verify-148th-kit9-second-host-"
                                   "one-hundred-forty-ninth-host.py"),
                                  k9, k149, k148, k147,
                                  log147, log148)
        fn2 = fail_names(outT2)
        check("8.T2 tampered 149th kit 13 mirror detected by its own "
              "manifest check", rcT2 == 1 and fn2 == ["0.2"],
              f"rc={rcT2} fails={fn2}")

    # T3: fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(k13 / "README.md") == PIN["k13_manifest_sha256"]["README.md"]
    okB = sha256f(k13 / "README.md") == wrong
    okC = git_blob_sha1(k13 / "README.md") == PIN["k13_git_blob"]["README.md"]
    okD = git_blob_sha1(k13 / "README.md") == "0" * 40
    okE = manifest_rel(k13)[0]
    manT = dict(man)
    manT["README.md"] = wrong
    okF = all(sha256f(here / p) == h for p, h in manT.items())
    okG = sha256f(log147) == PIN["log147_sha256"]
    okH = sha256f(log147) == wrong
    check("8.T3 fail-closed self-checks (wrong pins rejected)",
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
    print("game-theoretic measurement and makes no claim")
    print("about any verdict.")


if __name__ == "__main__":
    main()
