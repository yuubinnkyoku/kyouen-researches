"""Second-host verification of the 149th host kit 14 (n11 148th kit 10
second-host verification, commit f9c02888), performed by the 154th host
(first kit of its session).

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kit 14 verified the 148th host kit 10 (commit cb763d00,
namespace n11-149th-kit5-second-host-verification-one-hundred-forty-
eighth-host), itself the second-host verification of the 149th host kit
5 (commit 22fd58ed), itself the second-host verification of the 148th
host kit 5 (commit fc481cbd), the merge-aware structural closeout chain
audit of the merge-bearing window (23801146, fe859c39]: 15 commits =
10 spine + 5 side-arm, 4 merges, 106 path-instances, addsSum 14744 /
delsSum 15).

This kit re-verifies the 149th kit 14 itself on a second host:

- Mirror + pins: the 149th kit 14 payload (4 files) was mirrored from
  main; its 3-entry MANIFEST-sha256 matched (README 62035271...,
  driver ee5cc98a..., capture cdd1f0c7...), and all 4 git blob sha1s
  equal the live main tree pins (MANIFEST dfda605b..., README
  9e6282ac..., driver d4e640fc..., capture c9aad8ec...). The input
  mirrors were re-verified against their own manifests, embedded
  sha256 pins and live git blob pins: the 148th kit 10 payload (4
  files, 3-entry manifest), the 149th kit 5 payload (5 files, 5-entry
  full-path manifest, 4 kit files + session log) and the 148th kit 5
  payload (5 files, 3-entry kit-relative manifest; the published
  capture is a disclosed non-entry).
- Live unchanged re-execution of the 149th kit 14 driver: rc=0 twice,
  byte-identical, and byte-identical with the 149th host's published
  capture (sha256
  cdd1f0c797a8a8a7a97852553d53790502bbbad53450f2407193fa72b0b11261),
  ALL GATES PASS (23 gate lines). Each run internally re-executes the
  unchanged 148th kit 10 driver twice, which re-executes the unchanged
  149th kit 5 driver twice, which re-executes the unchanged 148th
  kit 5 driver twice, so the underlying cross-run determinism of the
  whole chain is exercised inside each run.
- Host counting: the 149th kit 14 capture (cdd1f0c7...) is now
  reproduced byte-exactly by two independent hosts (the 149th host's
  own run and this re-verification); the 148th kit 10 capture
  (b335b090...) by three (148th, 149th kit 14, this kit); the 149th
  kit 5 capture (3393cce8...) by four; the 148th kit 5 capture
  (358a6c87...) by five, making this host an independent reproduction
  of the whole (23801146, fe859c39] window audit chain.
- Negative controls (each measured on this host before being pinned):
  T1 - a single-character deletions tamper (0 -> 1) in the 148th kit 5
  mirror's shipped window-audit JSON (a different field from the kit
  14 driver's internal additions tamper, so the internal T1
  precondition "first additions == 745" is preserved) is rejected by
  the unchanged 149th kit 14 driver with rc=1 on exactly eight gates
  (3.2/3.3/3.4/4.1/4.2/4.4/4.5/5.T2): the tamper breaks the mirror's
  manifest check, embedded sha256 pin and git blob pin, both internal
  148th kit 10 driver runs then fail rc, so the byte-identity, the
  gate-count and the ALL-GATES-PASS report all fail closed, and the
  driver's own internal T2 (which runs the tampered-copy 148th kit 10
  driver against the passed tampered mirror) also loses its expected
  exactly-one-gate fail set - an honest structural observation: the
  kit 14 driver's internal negative controls are not isolated from
  input-mirror tampering because they run against the mirrors passed
  on the command line. T1b - a tampered 149th kit 5 mirror (README
  byte appended) is rejected with rc=1 on exactly nine gates
  (2.2/2.3/2.4/4.1/4.2/4.4/4.5/5.T1/5.T2), the same contamination
  mechanism on both internal controls. T2 - a tampered 149th kit 14
  mirror (README byte appended) is detected by its own manifest check
  (gate 0.2, rc=1, exactly that one gate). T3 - fail-closed wrong-pin
  self-checks: each wrong-pin variant fails the same check expression
  that produces the PASS results.

Checks:
  [0] own payload integrity
  [1] 149th kit 14 mirror: file count, manifest, sha256 pins, git
      blob pins
  [2] 148th kit 10 mirror (driver input 1): file count, manifest,
      sha256 pins, git blob pins
  [3] 149th kit 5 mirror (driver input 2): file count, full-path
      manifest, sha256 pins, git blob pins
  [4] 148th kit 5 mirror (driver input 3): file count, manifest,
      sha256 pins, git blob pins
  [5] live unchanged re-execution of the 149th kit 14 driver: rc=0 x2,
      determinism, byte-identity with the published capture, gate
      count
  [6] chain facts re-derived inside the live runs
  [7] T1/T1b/T2/T3 negative controls
  [8] summary and epistemic statement

Usage:
  python3 scripts/verify-149th-kit14-second-host-one-hundred-fifty-fourth-host.py \
      <mirror-of-the-149th-kit-14-payload> \
      <mirror-of-the-148th-kit-10-payload> \
      <mirror-of-the-149th-kit-5-payload> \
      <mirror-of-the-148th-kit-5-payload>

Offline; plain python3, no scipy needed. One 149th-kit-14-driver run
takes ~3 s on this host class; the whole driver including the tamper
controls takes well under a minute.

Generated by Mistral Vibe.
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
    # 149th kit 14 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
    "k14_manifest_sha256": {
        "README.md":
            "62035271ec00a6274b039991935d5dac3f3cdfd24b590988ef26ac9767f71b36",
        "scripts/verify-148th-kit10-second-host-one-hundred-forty-ninth-host.py":
            "ee5cc98a39cae305f0bbfca7f92744cf50690f911a4c1a08db91188cda893bfe",
        "output/second-host-verification.txt":
            "cdd1f0c797a8a8a7a97852553d53790502bbbad53450f2407193fa72b0b11261",
    },
    "k14_git_blob": {
        "MANIFEST-sha256": "dfda605bd119708715752eaedf1f8cc81e0f0b63",
        "README.md": "9e6282ac3ce8154962c6aa2a4790a36f04787fae",
        "scripts/verify-148th-kit10-second-host-one-hundred-forty-ninth-host.py":
            "d4e640fc38a3d93ee7108c2db6e595c6213e1d0c",
        "output/second-host-verification.txt":
            "c9aad8ecba81f5fc9eb2f2ba84adb413ae64ae0d",
    },
    # 148th kit 10 payload (driver input 1)
    "k10_manifest_sha256": {
        "README.md":
            "3fa5873430677833e0748a8acaaa650d07f676043217588f8c83e0a8f36dafa1",
        "scripts/verify-149th-kit5-second-host-one-hundred-forty-eighth-host.py":
            "e739fb500f54ebc357c5b6a1e60890b37270b9775bd469adab66702301d6aaa8",
        "output/second-host-verification.txt":
            "b335b0901012859f97236c5f1816b83137d3834c0a120628a368a21b6916be74",
    },
    "k10_git_blob": {
        "MANIFEST-sha256": "7da0817419c7877638b32eaa316ba4a202d1c47a",
        "README.md": "f1550cc28e386435d06252843e36aba863596e38",
        "scripts/verify-149th-kit5-second-host-one-hundred-forty-eighth-host.py":
            "d6c3e99588a12204f11daeb53f97ee4ea012b337",
        "output/second-host-verification.txt":
            "98f40a897b6f6814277970e6f6121b3c319b06c6",
    },
    # 149th kit 5 payload (driver input 2)
    "k149_sha256": {
        "README.md":
            "19014e782c9209e4409bafed516f5c24897b1b617eb514500b6b55f30d27eacd",
        "scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py":
            "aa834e42c0bc794e27cad2e19afcec2a0587c727c5c554e8c6cb92df4d072715",
        "output/second-host-verification.txt":
            "3393cce8d5647b37527508c6d1a3422f7edeeb1f7d2d3a2f622ba2bbd378a4a6",
        "output/live-recol-149-kit5.json":
            "63dd0e4f0d04fd1b42351e7fcdf6c46677731fe9ad05b5fa8b5a43993011205c",
        "MANIFEST-sha256":
            "a268699299edde517c618d55276264aa38bff48a49678f976b57f619ed0e2936",
    },
    "k149_git_blob": {
        "MANIFEST-sha256": "d57e7f53a6822ed13984ac2dee690ebb9e4a932a",
        "README.md": "ec644d6102fc5f9fdd34725c94ca64639e8cf479",
        "scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py":
            "4a000339e43902f145c4c9fa9af4a4a7b9a54b13",
        "output/second-host-verification.txt":
            "eece88f837fd9ac222e57b174460d586b42b9302",
        "output/live-recol-149-kit5.json":
            "c5906acff74a6026f75db33a685b7bf17a3946bf",
    },
    # 148th kit 5 payload (driver input 3)
    "k148_sha256": {
        "README.md":
            "3d854f01e7923b7f09f57d12d692840fd79fc336787355edc491649680183589",
        "scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py":
            "1202f42914558f6cdd7606f436059fa4e037ee56180e01a807fdc289faef6426",
        "output/window-audit-data-148-kit5.json":
            "fe5bb7741c33dfa27221caa6671e68304dd2df39a7b068edc62c9cdfe1eb6150",
        "MANIFEST-sha256":
            "515398c2abb3972658760fb9d58410fab92832ad59ade243fcbda497a7d8952b",
        "output/structural-audit.txt":
            "358a6c87d896a9a3e61e40450cec46f7cacfd13908c2f923ad01c148f2d788d1",
    },
    "k148_git_blob": {
        "MANIFEST-sha256": "2b330a6c98cedc4b8e271c954345b2013d26d132",
        "README.md": "36e77278a277908b1df8d45c47992cd0e13a1ea7",
        "scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py":
            "8a71fb15996ceac6f4c0570b337c45d5ca1a4702",
        "output/structural-audit.txt":
            "ca4f4209ab91a4c6489f402135ed7bb158de3a6f",
        "output/window-audit-data-148-kit5.json":
            "85e7c478fe3f7368c42dde90699785c1eb2c5238",
    },
    "k149_log_manifest_pin":
        "9a6a82a3827b321b6397a5a3760a70501b463b92c22243d25dbdca1eaa32279e",
    "k10_published_capture_sha256":
        "b335b0901012859f97236c5f1816b83137d3834c0a120628a368a21b6916be74",
}

K14_DRIVER = ("scripts/verify-148th-kit10-second-host-"
              "one-hundred-forty-ninth-host.py")
K149_PREFIX = ("research/experiments/n11-148th-kit5-second-host-"
               "verification-one-hundred-forty-ninth-host/")
K148_DATA = "output/window-audit-data-148-kit5.json"
T1_FAILS = ["3.2", "3.3", "3.4", "4.1", "4.2", "4.4", "4.5", "5.T2"]
T1B_FAILS = ["2.2", "2.3", "2.4", "4.1", "4.2", "4.4", "4.5", "5.T1",
             "5.T2"]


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


def fail_names(stdout):
    return sorted(l[1:].split()[0] for l in stdout.splitlines()
                  if l.startswith("[") and "] FAIL" in l)


def run_driver(driver, m10, m149, m148):
    r = subprocess.run([sys.executable, str(driver),
                        str(m10), str(m149), str(m148)],
                       capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout


def main():
    if len(sys.argv) != 5:
        print("usage: verify-149th-kit14-second-host-"
              "one-hundred-fifty-fourth-host.py <mirror-149th-kit14> "
              "<mirror-148th-kit10> <mirror-149th-kit5> "
              "<mirror-148th-kit5>")
        raise SystemExit(2)
    k14 = Path(sys.argv[1]).resolve()
    k10 = Path(sys.argv[2]).resolve()
    k149 = Path(sys.argv[3]).resolve()
    k148 = Path(sys.argv[4]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 154th host kit 1: second-host verification of the 149th")
    print("host kit 14 (n11 148th kit 10 second-host verification,")
    print("commit f9c02888), itself the SH verification of the 148th")
    print("kit 10 (cb763d00), itself the SH verification of the 149th")
    print("kit 5 (22fd58ed), itself the SH verification of the 148th")
    print("kit 5 (fc481cbd), merge-bearing closeout window (23801146,")
    print("fe859c39] structural audit, 15 commits / 4 merges / 106")
    print("path-instances).")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = manifest_rel(here)
    payload = ["README.md",
               "scripts/verify-149th-kit14-second-host-"
               "one-hundred-fifty-fourth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == h for p, h in man.items()))

    # [1] 149th kit 14 mirror
    k14_files = ["MANIFEST-sha256", "README.md", K14_DRIVER,
                 "output/second-host-verification.txt"]
    check("1.1 149th kit 14 mirror has 4 files",
          all((k14 / f).is_file() for f in k14_files), str(len(k14_files)))
    man14 = manifest_rel(k14)
    check("1.2 149th kit 14 manifest has 3 entries and matches",
          len(man14) == 3
          and all(sha256f(k14 / p) == h for p, h in man14.items()),
          f"{len(man14)} entries")
    check("1.3 149th kit 14 sha256 pins (README/driver/capture)",
          all(sha256f(k14 / p) == h
              for p, h in PIN["k14_manifest_sha256"].items()))
    check("1.4 149th kit 14 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k14 / p) == h
              for p, h in PIN["k14_git_blob"].items()))

    # [2] 148th kit 10 mirror (driver input 1)
    k10_files = ["MANIFEST-sha256", "README.md",
                 "scripts/verify-149th-kit5-second-host-"
                 "one-hundred-forty-eighth-host.py",
                 "output/second-host-verification.txt"]
    check("2.1 148th kit 10 mirror has 4 files",
          all((k10 / f).is_file() for f in k10_files), str(len(k10_files)))
    man10 = manifest_rel(k10)
    check("2.2 148th kit 10 manifest has 3 entries and matches",
          len(man10) == 3
          and all(sha256f(k10 / p) == h for p, h in man10.items()),
          f"{len(man10)} entries")
    check("2.3 148th kit 10 sha256 pins (README/driver/capture)",
          all(sha256f(k10 / p) == h
              for p, h in PIN["k10_manifest_sha256"].items()))
    check("2.4 148th kit 10 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k10 / p) == h
              for p, h in PIN["k10_git_blob"].items()))

    # [3] 149th kit 5 mirror (driver input 2)
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit5-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-149-kit5.json"]
    check("3.1 149th kit 5 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files), str(len(k149_files)))
    e149, rel149 = manifest_fullpath(k149, K149_PREFIX)
    check("3.2 149th kit 5 manifest has 5 entries (4 kit + log), kit "
          "files matching",
          len(e149) == 5 and len(rel149) == 4
          and sum(1 for p in e149 if p.startswith("research/log/")) == 1
          and all((k149 / p).is_file() and sha256f(k149 / p) == h
                  for p, h in rel149.items()),
          f"{len(e149)} entries")
    check("3.3 149th kit 5 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k149 / p) == h
              for p, h in PIN["k149_sha256"].items()))
    check("3.4 149th kit 5 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in PIN["k149_git_blob"].items()))
    logpin = [h for p, h in e149.items() if p.startswith("research/log/")]
    check("3.5 149th kit 5 session log manifest pin",
          logpin == [PIN["k149_log_manifest_pin"]])

    # [4] 148th kit 5 mirror (driver input 3)
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/closeout-window-structural-audit-4-"
                  "one-hundred-forty-eighth-host.py",
                  "output/structural-audit.txt",
                  "output/window-audit-data-148-kit5.json"]
    check("4.1 148th kit 5 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files), str(len(k148_files)))
    man148 = manifest_rel(k148)
    check("4.2 148th kit 5 manifest has 3 entries and matches",
          len(man148) == 3
          and all(sha256f(k148 / p) == h for p, h in man148.items()),
          f"{len(man148)} entries")
    check("4.3 148th kit 5 sha256 pins (README/driver/data/MANIFEST/"
          "capture)",
          all(sha256f(k148 / p) == h
              for p, h in PIN["k148_sha256"].items()))
    check("4.4 148th kit 5 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in PIN["k148_git_blob"].items()))

    # [5] live unchanged re-execution of the 149th kit 14 driver
    drv14 = k14 / K14_DRIVER
    rc1, out1 = run_driver(drv14, k10, k149, k148)
    rc2, out2 = run_driver(drv14, k10, k149, k148)
    check("5.1 unchanged 149th kit 14 driver rc=0 (run 1)", rc1 == 0,
          f"rc={rc1}")
    check("5.2 unchanged 149th kit 14 driver rc=0 (run 2)", rc2 == 0,
          f"rc={rc2}")
    check("5.3 determinism (run 1 == run 2)", out1 == out2)
    shipped = (k14 / "output" /
               "second-host-verification.txt").read_text()
    check("5.4 live run byte-identical with the 149th host's published "
          "capture", out1 == shipped,
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gates = gate_count(out1)
    check("5.5 live run reports ALL GATES PASS (23 gate lines)",
          gates == 23 and "ALL GATES PASS" in out1, f"{gates} gates")

    # [6] chain facts re-derived inside the live runs
    check("6.1 live run re-pins the 148th kit 10 published capture "
          "sha256 (its gate 4.4 detail)",
          PIN["k10_published_capture_sha256"][:16] in out1)
    t = (k148 / K148_DATA).read_text()
    m = re.search(r'"additions":\s*(\d+)', t)
    check("6.2 148th kit 5 window data first additions == 745 (the kit "
          "14 driver's internal T1 precondition)",
          m is not None and int(m.group(1)) == 745,
          "additions=" + (m.group(1) if m else "none"))

    # [7] negative controls
    with tempfile.TemporaryDirectory() as td:
        # T1: deletions tamper in the 148th kit 5 mirror window data
        tdir = Path(td) / "t148"
        shutil.copytree(k148, tdir)
        jf = tdir / K148_DATA
        t = jf.read_text()
        m = re.search(r'"deletions":\s*(\d+)', t)
        assert m is not None and int(m.group(1)) == 0
        jf.write_text(t[:m.start(1)] + "1" + t[m.end(1):])
        rcT1, outT1 = run_driver(drv14, k10, k149, tdir)
        fn = fail_names(outT1)
        check("7.T1 tampered 148th window data (deletions 0 -> 1) "
              "rejected by the unchanged 149th kit 14 driver (rc=1, "
              "exactly 8 gates: manifest, sha256 pin, git-blob pin, "
              "internal live runs, byte-identity, gate count, "
              "ALL-GATES-PASS, internal-T2 contamination)",
              rcT1 == 1 and fn == T1_FAILS, f"rc={rcT1} fails={fn}")

        # T1b: tampered 149th kit 5 mirror (README byte appended)
        t149dir = Path(td) / "t149"
        shutil.copytree(k149, t149dir)
        rp = t149dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT1b, outT1b = run_driver(drv14, k10, t149dir, k148)
        fnb = fail_names(outT1b)
        check("7.T1b tampered 149th kit 5 mirror rejected by the "
              "unchanged 149th kit 14 driver (rc=1, exactly 9 gates: "
              "manifest, sha256 pins, git-blob pins, internal live "
              "runs, byte-identity, gate count, ALL-GATES-PASS, both "
              "internal-control contaminations)",
              rcT1b == 1 and fnb == T1B_FAILS, f"rc={rcT1b} fails={fnb}")

        # T2: tampered 149th kit 14 mirror detected by its own manifest
        t14dir = Path(td) / "t14"
        shutil.copytree(k14, t14dir)
        rp = t14dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_driver(t14dir / K14_DRIVER, k10, k149, k148)
        fn2 = fail_names(outT2)
        check("7.T2 tampered 149th kit 14 mirror detected by its own "
              "manifest check", rcT2 == 1 and fn2 == ["0.2"],
              f"rc={rcT2} fails={fn2}")

    # T3: fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(k14 / "README.md") == PIN["k14_manifest_sha256"]["README.md"]
    okB = sha256f(k14 / "README.md") == wrong
    okC = git_blob_sha1(k14 / "README.md") == PIN["k14_git_blob"]["README.md"]
    okD = git_blob_sha1(k14 / "README.md") == "0" * 40
    okE = all(sha256f(k10 / p) == h for p, h in man10.items())
    manT = dict(man)
    manT["README.md"] = wrong
    okF = all(sha256f(here / p) == h for p, h in manT.items())
    check("7.T3 fail-closed self-checks (wrong pins rejected)",
          okA and not okB and okC and not okD and okE and not okF)

    print()
    if failures:
        print(f"summary: FAILURES: {len(failures)} ({', '.join(failures)})")
        raise SystemExit(1)
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a merge-aware repository")
    print("closeout-chain structural audit, its second-host")
    print("verifications, and a fresh re-collection; it performs no")
    print("game-theoretic measurement and makes no claim about any")
    print("verdict.")


if __name__ == "__main__":
    main()
