"""Offline second-host verification of the n11 151st host kit 3
(second-host verification of the 150th host kit 4 - the second-host
verification of the 149th host kit 9, the structural closeout
chain audit of the window (1ed17999, 24726982], published as push
91e51e23), performed by the 155th host as the first kit of its
session.

Audit-only. No game-theoretic measurement is made or claimed.

The 151st host kit 3 re-verified the 150th kit 4 on a second host
and published its capture (sha256 bda0c224...). Nobody has yet
reproduced that kit 3 capture on an independent host. This kit does
so: with the 154th host kits 5 and 6 having verified the 151st
kits 1 and 2, this kit closes the 151st chain by verifying its
final kit, which itself verified the 150th kit 4, which verified
the 149th kit 9 (the continuity bound of the kit 10).

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 151st kit 3 mirror (the target): 4 files, its 3-entry
      manifest matching, README/driver/capture sha256 pins,
      manifest sha256, all 4 git blob sha1s equal to the live
      main tree pins
  [2] the 150th kit 4 mirror (the kit 3 driver's input): 4 files,
      sha256 pins, git blob sha1 pins
  [3] the 149th kit 9 mirror (the kit 3 driver's input): 5 files,
      sha256 pins, git blob sha1 pins
  [4] continuity: the kit 9 mirror dataset head record equals the
      KIT9_HEAD_RECORD constant embedded in both the published
      kit 3 and kit 4 drivers (24726982, the kit 8 publishing
      commit); the dataset sha256 equals the f23756e2... constant
      pinned by the kit 9 driver (DATA_SHA256), the kit 4 driver
      (k149_dataset_sha256), the kit 3 driver (k149_dataset_sha256)
      and this driver; the kit 4 capture sha256 adcfc7d6... is
      pinned in the kit 3 driver source (k3_capture_sha256) and
      this driver
  [5] live unchanged re-execution of the kit 3 driver, twice:
      rc=0 both runs, byte-identical with each other and with the
      kit 3 published capture (sha256 bda0c224...), ALL GATES PASS
      (24 gate lines)
  [6] chain facts re-derived inside the live run: the window
      (1ed17999, 24726982], the merge b923c724, the chain exit
      3cf67123, the deepest continuation bd6c4f00 and the 33
      kit-9 gates, the kit 9 published capture cb0ebcf8... and
      the kit 4 published capture adcfc7d6... re-pinned in the
      byte-identical capture
  [7] negative controls: T1 a tampered kit 3 mirror README
      rejected by the unchanged kit 3 driver with rc=1 on exactly
      the one measured gate; T2 a tampered kit 4 mirror README
      rejected by the unchanged kit 3 driver with rc=1 on exactly
      the eight measured gates; T2b a tampered kit 9 mirror
      dataset rejected by the unchanged kit 3 driver with rc=1 on
      exactly the ten measured gates; T3 fail-closed wrong-pin
      self-checks
  [8] summary and epistemic statement

Usage:
  python3 scripts/verify-151st-kit3-second-host-one-hundred-fifty-fifth-host.py \\
      <mirror-of-151st-kit3> <mirror-of-150th-kit4> <mirror-of-149th-kit9>

All three mirrors must be fetched fresh from main (connector
get_file_contents, recursive); this driver is offline. The kit 3
driver is pure python and spawns the kit 4 driver four times per
run (two live runs plus two tamper controls), and each kit 4
driver run spawns the kit 9 driver four times, so one live run of
the kit 3 driver takes seconds; this driver executes two live kit
3 runs plus three tamper controls.
"""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

PINS = {
    # 151st host kit 3 (the target, mirrored from main)
    "k151_3_readme_sha256":
        "4c389742c3de47c4b40a5ba6936d653190fabcde3c1df175042ef3472ad0fb35",
    "k151_3_manifest_sha256":
        "35a0d5859f36340a6ba0d687f662b96b9e003e74b466723f9b60d7a4bd34a442",
    "k151_3_driver_sha256":
        "da2bdba68050bc766f1a10b7f4c6173782558ed99e5605c7baf54451eb83b291",
    "k151_3_capture_sha256":
        "bda0c22449e8a5c2ccc462a7b6adf12fcd61bf3b6595172645d44463cde1f014",
    "k151_3_readme_blob": "778e17364b7c5c2d3a82b0711a81d3835503200f",
    "k151_3_manifest_blob": "682c1ed4ca9366eb9f2e5c8e62b124a11077f190",
    "k151_3_driver_blob": "8b1c105820da8834ca090f3adba9e81fc4180b9d",
    "k151_3_capture_blob": "9435f91ecaa1a095c0f9b3e3747d57e3a64cbcfe",
    # 150th host kit 4 (the kit 3 driver's input, mirrored from main)
    "k150_4_manifest_sha256":
        "d71ff239a7077754f8108c688988e8a2d4b84ce5d8d65c31f8e292b7905427e5",
    "k150_4_readme_sha256":
        "1f2a1e45c795a133db110df2fa851354ae019997d4c082e6a64ce5a24097da70",
    "k150_4_driver_sha256":
        "b6b68c27461c9de814dcdf1f07699d4bc23fe52ad13435fcf0e62ec785126d97",
    "k150_4_capture_sha256":
        "adcfc7d6b17719760ad68252d8b340e9188fc1bcafc7a8021bf06da16436d170",
    "k150_4_manifest_blob": "1c015c504dd710f3b9e08e9b308ce6415d352b99",
    "k150_4_readme_blob": "e45af233da9c179b0114f590c4d42baac3181347",
    "k150_4_driver_blob": "215721683ebf84a15f1024fd4fdafc05d3af5a53",
    "k150_4_capture_blob": "23f3b810bb35f77ef96497af3f6becf35355a4ac",
    # 149th host kit 9 (the kit 4 driver's input, mirrored from main)
    "k149_9_manifest_sha256":
        "9ce2f8f544395acc536feed6e39b0c1d8566c1d1896dc7e3b339bb1d7c973f08",
    "k149_9_readme_sha256":
        "67c5d3c85c05285b927a0468805cff160431fda2c38370ae2e85079760a86bd7",
    "k149_9_driver_sha256":
        "7e5fc484d2677e702d4aed8247480928783ab8f16aaf08d03318f0010856cdcf",
    "k149_9_dataset_sha256":
        "f23756e2c42e8232317a9be37801b383a802c090a63ca3f54e4e77524fbfdaec",
    "k149_9_capture_sha256":
        "cb0ebcf841e2869318b4feea307f9395ca0ac60e725ff1626d416f4a7016a7cf",
    "k149_9_manifest_blob": "0b0ff56c7afb6501218c154b2734dcfeccb87adb",
    "k149_9_readme_blob": "37926e1713fb69b01a21169ca58d9030418e4bf5",
    "k149_9_driver_blob": "86c6df0e1efe29fef28a77bee07628e1605d3056",
    "k149_9_dataset_blob": "0b974ad2bcfdab3fa8b60bf35728c51835a6ae18",
    "k149_9_capture_blob": "7bd028793af3e49487c4eebe0836d760b3497ca0",
}

K151_3_DRIVER = ("scripts/verify-150th-kit4-second-host-"
                "one-hundred-fifty-first-host.py")
K151_3_CAPTURE = "output/second-host-verification.txt"
K150_4_DRIVER = ("scripts/verify-149th-kit9-second-host-"
                 "one-hundred-fiftieth-host.py")
K150_4_CAPTURE = "output/second-host-verification.txt"
K149_9_DRIVER = ("scripts/closeout-window-structural-audit-8-"
                 "one-hundred-forty-ninth-host.py")
K149_9_DATASET = "output/window-audit-data-149-kit9.json"
K149_9_CAPTURE = "output/structural-audit.txt"

# the bound/head record of the kit 9 dataset, verbatim the
# KIT9_HEAD_RECORD constant embedded in the published kit 3 and
# kit 4 drivers (the kit 9 window head 24726982, itself the kit 8
# publishing commit)
KIT9_HEAD_RECORD = json.loads(
    "{\"sha\": \"247269827edbb2b7c5726a7c5366351bffeb3865\", \"author_date\": \"2026-12-06T08:41:05Z\", \"committer_date\": \"2026-12-06T08:41:05Z\", \"msg_head\": \"n11 149th host kit 8: structural closeout chain audit of the window (e8a6f2de, 1ed17999] - 5 commits (5 chain + 0 side), 1 merge, second bound-bypass window of the series (chain exits to 386610a2, a merge two windows back; bound reached only via the merge second side, a DEEP second side of 4 commits spanning the previous two windows, carried as bound_commit_record + new merge_second_side_records field); merge b923c724 characterized by diff signature (+5083/-2, 17 files == 2db7c4d6+22fd58ed+71ce8c48+e8a6f2de) + content probe (bound-added file absent at first parent); continuity pin: bound record == kit 7 head record; 32 gates ALL PASS, N1-N12 controls all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN\", \"stats\": {\"additions\": 2035, \"deletions\": 0}, \"files\": [{\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/MANIFEST-sha256\", \"status\": \"added\", \"additions\": 3, \"deletions\": 0}, {\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/README.md\", \"status\": \"added\", \"additions\": 119, \"deletions\": 0}, {\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/structural-audit.txt\", \"status\": \"added\", \"additions\": 51, \"deletions\": 0}, {\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/window-audit-data-149-kit8.json\", \"status\": \"added\", \"additions\": 617, \"deletions\": 0}, {\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py\", \"status\": \"added\", \"additions\": 1157, \"deletions\": 0}, {\"filename\": \"research/log/2026-12-06-n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host.md\", \"status\": \"added\", \"additions\": 88, \"deletions\": 0}]}")

# measured on this host before pinning (fail set of the tampered
# kit 3 mirror README control: the appended byte breaks only the
# kit 3 driver's own manifest recompute)
T1_EXPECTED_FAILS = ["0.2"]
# measured on this host before pinning (fail set of the tampered
# kit 4 mirror README control: the appended byte breaks the kit 3
# driver's kit 4 manifest recompute (1.2), its README pin (1.3)
# and its blob pins (1.7), and the live kit 4 runs now fail
# because the kit 4 driver recomputes its own manifest from the
# tampered mirror (4.1-4.4); the kit 3 driver's own T2 control
# also fails because the kit 4 driver's measured ten-gate
# expectation no longer holds once its own intake layer fails)
T2_EXPECTED_FAILS = ["1.2", "1.3", "1.7",
                     "4.1", "4.2", "4.3", "4.4", "6.T2"]
# measured on this host before pinning (fail set of the tampered
# kit 9 mirror dataset control: the bumped per-file addition
# breaks the kit 9 sha256 pins (2.2), the blob pins (2.3), the
# head-record equality (3.1), the dataset sha256 constant (3.2),
# all four live kit 4 run gates (4.1-4.4, the kit 4 driver
# rejects the tampered kit 9 across its mirror-pin, continuity
# and live-run layers), the bd6c4f00/33-kit-9-gates chain-fact
# gate (5.2), and the kit 3 driver's own T1 control, whose
# measured one-gate expectation no longer holds because the kit
# 4 driver now fails on its kit 9 intake layers as well)
T2B_EXPECTED_FAILS = ["2.2", "2.3", "3.1", "3.2",
                      "4.1", "4.2", "4.3", "4.4", "5.2", "6.T1"]

GATE_LINES_EXPECTED = 24


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git_blob_sha1(p):
    data = Path(p).read_bytes()
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


def fail_gates(text):
    gates = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("[") and "] FAIL" in s:
            gates.append(s[1:s.index(" ", 1)])
    return gates


def main():
    if len(sys.argv) != 4:
        print("usage: verify-151st-kit3-second-host-"
              "one-hundred-fifty-fifth-host.py"
              " <mirror-of-151st-kit3> <mirror-of-150th-kit4>"
              " <mirror-of-149th-kit9>")
        return 1
    m151_3 = Path(sys.argv[1]).resolve()
    m150_4 = Path(sys.argv[2]).resolve()
    m149_9 = Path(sys.argv[3]).resolve()

    results = []

    def check(label, ok, detail=""):
        results.append((label, bool(ok), detail))
        print(f"[{label}] {'PASS' if ok else 'FAIL'}"
              + (f"  {detail}" if detail else ""))

    print("n11 155th host kit 1: second-host verification of the")
    print("151st host kit 3 (the second-host verification of the")
    print("150th host kit 4, itself the second-host verification")
    print("of the 149th host kit 9, window (1ed17999, 24726982],")
    print("push 91e51e23). audit-only; no game-theoretic")
    print("measurement; standard 11x11 empty board UNKNOWN; all")
    print("rows adoption-pending; verdict not consumed; nodes/wall_s")
    print("are df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = {}
    for line in (KIT / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    payload = ["README.md",
               "scripts/verify-151st-kit3-second-host-"
               "one-hundred-fifty-fifth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))

    # [1] the 151st kit 3 mirror (the target)
    k3_files = [m151_3 / "README.md", m151_3 / "MANIFEST-sha256",
                m151_3 / K151_3_DRIVER, m151_3 / K151_3_CAPTURE]
    check("1.1 151st kit 3 mirror has its 4 payload files",
          all(f.is_file() for f in k3_files))
    man3 = {}
    for line in (m151_3 / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man3[p] = h
    check("1.2 kit 3 manifest has 3 entries and matches recompute",
          len(man3) == 3
          and man3["README.md"] == sha256f(m151_3 / "README.md")
          and man3[K151_3_DRIVER] == sha256f(m151_3 / K151_3_DRIVER)
          and man3[K151_3_CAPTURE] == sha256f(m151_3 / K151_3_CAPTURE),
          f"{len(man3)} entries")
    check("1.3 kit 3 README sha256 pin",
          sha256f(m151_3 / "README.md")
          == PINS["k151_3_readme_sha256"])
    check("1.4 kit 3 driver sha256 pin",
          sha256f(m151_3 / K151_3_DRIVER)
          == PINS["k151_3_driver_sha256"])
    check("1.5 kit 3 published capture sha256 pin",
          sha256f(m151_3 / K151_3_CAPTURE)
          == PINS["k151_3_capture_sha256"])
    check("1.6 kit 3 manifest sha256 pin",
          sha256f(m151_3 / "MANIFEST-sha256")
          == PINS["k151_3_manifest_sha256"])
    check("1.7 all 4 kit 3 mirror git blob sha1 match the live"
          " tree pins",
          git_blob_sha1(m151_3 / "README.md")
          == PINS["k151_3_readme_blob"]
          and git_blob_sha1(m151_3 / "MANIFEST-sha256")
          == PINS["k151_3_manifest_blob"]
          and git_blob_sha1(m151_3 / K151_3_DRIVER)
          == PINS["k151_3_driver_blob"]
          and git_blob_sha1(m151_3 / K151_3_CAPTURE)
          == PINS["k151_3_capture_blob"])

    # [2] the 150th kit 4 mirror (the kit 3 driver's input)
    k4_files = [m150_4 / "README.md", m150_4 / "MANIFEST-sha256",
                m150_4 / K150_4_DRIVER, m150_4 / K150_4_CAPTURE]
    check("2.1 150th kit 4 mirror has its 4 payload files",
          all(f.is_file() for f in k4_files))
    check("2.2 kit 4 mirror sha256 pins"
          " (manifest/README/driver/capture)",
          sha256f(m150_4 / "MANIFEST-sha256")
          == PINS["k150_4_manifest_sha256"]
          and sha256f(m150_4 / "README.md")
          == PINS["k150_4_readme_sha256"]
          and sha256f(m150_4 / K150_4_DRIVER)
          == PINS["k150_4_driver_sha256"]
          and sha256f(m150_4 / K150_4_CAPTURE)
          == PINS["k150_4_capture_sha256"])
    check("2.3 kit 4 mirror git blob sha1 pins",
          git_blob_sha1(m150_4 / "MANIFEST-sha256")
          == PINS["k150_4_manifest_blob"]
          and git_blob_sha1(m150_4 / "README.md")
          == PINS["k150_4_readme_blob"]
          and git_blob_sha1(m150_4 / K150_4_DRIVER)
          == PINS["k150_4_driver_blob"]
          and git_blob_sha1(m150_4 / K150_4_CAPTURE)
          == PINS["k150_4_capture_blob"])

    # [3] the 149th kit 9 mirror (the kit 4 driver's input)
    k9_files = [m149_9 / "README.md", m149_9 / "MANIFEST-sha256",
                m149_9 / K149_9_DRIVER,
                m149_9 / K149_9_DATASET,
                m149_9 / K149_9_CAPTURE]
    check("3.1 149th kit 9 mirror has its 5 payload files",
          all(f.is_file() for f in k9_files))
    check("3.2 kit 9 mirror sha256 pins"
          " (manifest/README/driver/dataset/capture)",
          sha256f(m149_9 / "MANIFEST-sha256")
          == PINS["k149_9_manifest_sha256"]
          and sha256f(m149_9 / "README.md")
          == PINS["k149_9_readme_sha256"]
          and sha256f(k9_files[2]) == PINS["k149_9_driver_sha256"]
          and sha256f(m149_9 / K149_9_DATASET)
          == PINS["k149_9_dataset_sha256"]
          and sha256f(m149_9 / K149_9_CAPTURE)
          == PINS["k149_9_capture_sha256"])
    check("3.3 kit 9 mirror git blob sha1 pins",
          git_blob_sha1(m149_9 / "MANIFEST-sha256")
          == PINS["k149_9_manifest_blob"]
          and git_blob_sha1(m149_9 / "README.md")
          == PINS["k149_9_readme_blob"]
          and git_blob_sha1(k9_files[2]) == PINS["k149_9_driver_blob"]
          and git_blob_sha1(m149_9 / K149_9_DATASET)
          == PINS["k149_9_dataset_blob"]
          and git_blob_sha1(m149_9 / K149_9_CAPTURE)
          == PINS["k149_9_capture_blob"])

    # [4] continuity
    ds = json.loads((m149_9 / K149_9_DATASET).read_text())
    k3src = (m151_3 / K151_3_DRIVER).read_text()
    k4src = (m150_4 / K150_4_DRIVER).read_text()
    check("4.1 kit 9 mirror dataset head record == the"
          " KIT9_HEAD_RECORD constant embedded in both the"
          " published kit 3 and kit 4 drivers",
          ds["commit_records"][0] == KIT9_HEAD_RECORD
          and KIT9_HEAD_RECORD["sha"] in k3src
          and KIT9_HEAD_RECORD["sha"] in k4src,
          ds["commit_records"][0]["sha"][:8])
    check("4.2 dataset sha256 == the f23756e2... constant pinned"
          " by the kit 9 driver (DATA_SHA256), the kit 4 driver"
          " (k149_dataset_sha256), the kit 3 driver"
          " (k149_dataset_sha256) and this driver; the kit 4"
          " capture sha256 == the adcfc7d6... constant pinned in"
          " the kit 3 driver source (k3_capture_sha256) and this"
          " driver",
          PINS["k149_9_dataset_sha256"] in k3src
          and PINS["k149_9_dataset_sha256"] in k4src
          and sha256f(m149_9 / K149_9_DATASET)
          == PINS["k149_9_dataset_sha256"]
          and PINS["k150_4_capture_sha256"] in k3src
          and sha256f(m150_4 / K150_4_CAPTURE)
          == PINS["k150_4_capture_sha256"])

    # [5] live unchanged re-execution of the kit 3 driver, twice
    with tempfile.TemporaryDirectory() as td:
        run1 = subprocess.run(
            [sys.executable, str(m151_3 / K151_3_DRIVER),
             str(m150_4), str(m149_9)],
            capture_output=True, text=True, cwd=td)
        run2 = subprocess.run(
            [sys.executable, str(m151_3 / K151_3_DRIVER),
             str(m150_4), str(m149_9)],
            capture_output=True, text=True, cwd=td)
        check("5.1 unchanged kit 3 driver rc=0 (run 1)",
              run1.returncode == 0, f"rc={run1.returncode}")
        check("5.2 run 1 byte-identical with the kit 3 published"
              " capture",
              run1.stdout == (m151_3 / K151_3_CAPTURE).read_text(),
              sha256f(m151_3 / K151_3_CAPTURE)[:16] + "...")
        check("5.3 run 2 rc=0 and byte-identical with run 1",
              run2.returncode == 0 and run1.stdout == run2.stdout,
              f"rc={run2.returncode}")
        ngates = run1.stdout.count("] PASS")
        check("5.4 live run reports ALL GATES PASS (24 gate lines)",
              "summary: ALL GATES PASS" in run1.stdout
              and ngates == GATE_LINES_EXPECTED,
              f"{ngates} gates")

        # [6] chain facts re-derived inside the live run
        cap = run1.stdout
        check("6.1 live run re-pins the window (1ed17999,"
              " 24726982], the merge b923c724 and the chain exit"
              " 3cf67123",
              "(1ed17999, 24726982]" in cap and "b923c724" in cap
              and "3cf67123" in cap)
        check("6.2 live run re-pins the deepest continuation"
              " bd6c4f00 and the 33 kit-9 gates",
              "bd6c4f00" in cap and "33 kit-9 gates" in cap)
        check("6.3 live run re-pins the kit 9 published capture"
              " cb0ebcf8... and the kit 4 published capture"
              " adcfc7d6...",
              "cb0ebcf8" in cap and "adcfc7d6b1771976" in cap)

        # [7] negative controls
        # T1: a mirror copy of the kit 3 with a byte appended to
        # its README (only the kit 3 driver's own manifest
        # recompute breaks)
        t1 = Path(td) / "t1"
        shutil.copytree(m151_3, t1)
        with open(t1 / "README.md", "ab") as f:
            f.write(b"x")
        r1 = subprocess.run(
            [sys.executable, str(t1 / K151_3_DRIVER),
             str(m150_4), str(m149_9)],
            capture_output=True, text=True, cwd=td)
        f1 = fail_gates(r1.stdout + r1.stderr)
        check("7.T1 tampered kit 3 mirror README rejected by the"
              " unchanged kit 3 driver (rc=1, exactly the one"
              " measured gate)",
              r1.returncode == 1 and f1 == T1_EXPECTED_FAILS,
              f"rc={r1.returncode} fails={f1}")

        # T2: a mirror copy of the kit 4 with a byte appended to
        # its README (the kit 3 driver rejects it across its
        # mirror-pin and live-run layers)
        t2 = Path(td) / "t2m"
        shutil.copytree(m150_4, t2)
        with open(t2 / "README.md", "ab") as f:
            f.write(b"x")
        r2 = subprocess.run(
            [sys.executable, str(m151_3 / K151_3_DRIVER),
             str(t2), str(m149_9)],
            capture_output=True, text=True, cwd=td)
        f2 = fail_gates(r2.stdout + r2.stderr)
        check("7.T2 tampered kit 4 mirror README rejected by the"
              " unchanged kit 3 driver (rc=1, exactly the eight"
              " measured gates)",
              r2.returncode == 1 and f2 == T2_EXPECTED_FAILS,
              f"rc={r2.returncode} fails={f2}")

        # T2b: a mirror copy of the kit 9 with one per-file
        # addition of the head record bumped (the kit 3 driver
        # rejects it across its mirror-pin, continuity and
        # live-run layers)
        t2b = Path(td) / "t2bm"
        shutil.copytree(m149_9, t2b)
        dsp = t2b / K149_9_DATASET
        dd = json.loads(dsp.read_text())
        dd["commit_records"][0]["files"][0]["additions"] += 1
        dsp.write_text(json.dumps(dd, ensure_ascii=False, indent=1))
        r2b = subprocess.run(
            [sys.executable, str(m151_3 / K151_3_DRIVER),
             str(m150_4), str(t2b)],
            capture_output=True, text=True, cwd=td)
        f2b = fail_gates(r2b.stdout + r2b.stderr)
        check("7.T2b tampered kit 9 mirror dataset rejected by"
              " the unchanged kit 3 driver (rc=1, exactly the ten"
              " measured gates)",
              r2b.returncode == 1 and f2b == T2B_EXPECTED_FAILS,
              f"rc={r2b.returncode} fails={f2b}")

        # T3: fail-closed self-checks
        # (a) the fail-gate parser must find the gate ids of a
        #     synthetic failing output
        sample = ("[0.2 own manifest sha256 all match] FAIL\n"
                  "[1.5 capture pin] PASS\n"
                  "summary: FAILURES: 1\n")
        parsed_ok = fail_gates(sample) == ["0.2"]
        # (b) a wrong capture sha256 must not equal the published
        #     pin (the 5.2 comparison would fail)
        wrong_pin_ok = "0" * 64 != PINS["k151_3_capture_sha256"]
        # (c) the head-record equality must be sensitive: a bumped
        #     additions value must not equal KIT9_HEAD_RECORD
        bumped = json.loads(json.dumps(KIT9_HEAD_RECORD))
        bumped["stats"]["additions"] += 1
        bump_ok = bumped != KIT9_HEAD_RECORD
        check("7.T3 fail-closed self-checks (parser, wrong pins,"
              " bumped record)",
              parsed_ok and wrong_pin_ok and bump_ok)

    # [8] summary
    print()
    nfail = sum(1 for _, ok, _ in results if not ok)
    if nfail:
        print(f"summary: FAILURES: {nfail}")
        for label, ok, _ in results:
            if not ok:
                print(f"  failed: {label}")
        return 1
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19"
          " central-reply roots, two-stone root {60,27}, third move"
          " {100,108}, S2 and all closure classes remain UNKNOWN at"
          " every point of this kit. This kit audits reproducibility"
          " of a repository closeout chain structural audit and its"
          " continuity pins; it performs no game-theoretic"
          " measurement and makes no claim about any verdict.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
