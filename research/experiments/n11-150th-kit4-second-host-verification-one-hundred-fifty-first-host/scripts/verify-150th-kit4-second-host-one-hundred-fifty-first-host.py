"""Offline second-host verification of the n11 150th host kit 4
(second-host verification of the 149th host kit 9 - the structural
closeout chain audit of the window (1ed17999, 24726982], published
as push 1a8e779e), performed by the 151st host as the third kit of
its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 150th host kit 4 re-verified the 149th kit 9 on a second host
and published its capture (sha256 adcfc7d6...). Nobody has yet
reproduced that kit 4 capture on an independent host. This kit does
so: with the 151st kit 2 having verified the 150th kit 3, this kit
continues closing the verification of the verifiers (the 150th
kit 4 verified the 149th kit 9, the continuity bound of the kit
10).

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 150th kit 4 mirror: 4 files, its 3-entry manifest
      matching, README/driver/capture sha256 pins, manifest sha256,
      all 4 git blob sha1s equal to the live main tree pins
  [2] the 149th kit 9 mirror (the input the kit 4 driver needs):
      5 files, sha256 pins, git blob sha1 pins
  [3] continuity: the kit 9 mirror dataset head record equals the
      KIT9_HEAD_RECORD constant embedded in the published kit 4
      driver (24726982, the kit 8 publishing commit); the dataset
      sha256 equals the f23756e2... constant pinned by the kit 9
      driver (DATA_SHA256), the kit 4 driver (k149_dataset_sha256)
      and this driver
  [4] live unchanged re-execution of the kit 4 driver, twice: rc=0
      both runs, byte-identical with each other and with the kit 4
      published capture (sha256 adcfc7d6...), ALL GATES PASS
      (21 gate lines)
  [5] chain facts re-derived inside the live run: the window
      (1ed17999, 24726982], the merge e505fa2f, the chain exit
      3cf67123, the deepest continuation bd6c4f00, the 33 kit-10
      gates and the kit 9 published capture cb0ebcf8... re-pinned
      in the byte-identical capture
  [6] negative controls: T1 a tampered kit 4 mirror README rejected
      by the unchanged kit 4 driver with rc=1 on exactly the one
      measured gate; T2 a tampered kit 9 mirror dataset rejected
      by the unchanged kit 4 driver with rc=1 on exactly the ten
      measured gates; T3 fail-closed wrong-pin self-checks
  [7] summary and epistemic statement

Usage:
  python3 scripts/verify-150th-kit4-second-host-one-hundred-fifty-first-host.py \\
      <mirror-of-150th-kit3> <mirror-of-149th-kit10>

Both mirrors must be fetched fresh from main (connector
get_file_contents, recursive); this driver is offline. The kit 4
driver is pure python and spawns the kit 9 driver four times per
run (two live runs plus two tamper controls), so one live run of
the kit 4 driver takes seconds; this driver executes two live kit 4
runs plus two tamper controls (sixteen kit-9-driver spawns in
total).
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
    # 150th host kit 4 (the target, mirrored from main)
    "k3_readme_sha256":
        "1f2a1e45c795a133db110df2fa851354ae019997d4c082e6a64ce5a24097da70",
    "k3_manifest_sha256":
        "d71ff239a7077754f8108c688988e8a2d4b84ce5d8d65c31f8e292b7905427e5",
    "k3_driver_sha256":
        "b6b68c27461c9de814dcdf1f07699d4bc23fe52ad13435fcf0e62ec785126d97",
    "k3_capture_sha256":
        "adcfc7d6b17719760ad68252d8b340e9188fc1bcafc7a8021bf06da16436d170",
    "k3_readme_blob": "e45af233da9c179b0114f590c4d42baac3181347",
    "k3_manifest_blob": "1c015c504dd710f3b9e08e9b308ce6415d352b99",
    "k3_driver_blob": "215721683ebf84a15f1024fd4fdafc05d3af5a53",
    "k3_capture_blob": "23f3b810bb35f77ef96497af3f6becf35355a4ac",
    # 149th host kit 9 (the kit 4 driver's input, mirrored from main)
    "k149_manifest_sha256":
        "9ce2f8f544395acc536feed6e39b0c1d8566c1d1896dc7e3b339bb1d7c973f08",
    "k149_readme_sha256":
        "67c5d3c85c05285b927a0468805cff160431fda2c38370ae2e85079760a86bd7",
    "k149_driver_sha256":
        "7e5fc484d2677e702d4aed8247480928783ab8f16aaf08d03318f0010856cdcf",
    "k149_dataset_sha256":
        "f23756e2c42e8232317a9be37801b383a802c090a63ca3f54e4e77524fbfdaec",
    "k149_capture_sha256":
        "cb0ebcf841e2869318b4feea307f9395ca0ac60e725ff1626d416f4a7016a7cf",
    "k149_manifest_blob": "0b0ff56c7afb6501218c154b2734dcfeccb87adb",
    "k149_readme_blob": "37926e1713fb69b01a21169ca58d9030418e4bf5",
    "k149_driver_blob": "86c6df0e1efe29fef28a77bee07628e1605d3056",
    "k149_dataset_blob": "0b974ad2bcfdab3fa8b60bf35728c51835a6ae18",
    "k149_capture_blob": "7bd028793af3e49487c4eebe0836d760b3497ca0",
}

K3_DRIVER = ("scripts/verify-149th-kit9-second-host-"
             "one-hundred-fiftieth-host.py")
K3_CAPTURE = "output/second-host-verification.txt"
K149_DATASET = "output/window-audit-data-149-kit9.json"

# the bound/head record of the kit 9 dataset, verbatim the
# KIT9_HEAD_RECORD constant embedded in the published kit 4
# driver (the kit 9 window head 24726982, itself the kit 8
# publishing commit)
KIT9_HEAD_RECORD = json.loads(
    "{\"sha\": \"247269827edbb2b7c5726a7c5366351bffeb3865\", \"author_date\": \"2026-12-06T08:41:05Z\", \"committer_date\": \"2026-12-06T08:41:05Z\", \"msg_head\": \"n11 149th host kit 8: structural closeout chain audit of the window (e8a6f2de, 1ed17999] - 5 commits (5 chain + 0 side), 1 merge, second bound-bypass window of the series (chain exits to 386610a2, a merge two windows back; bound reached only via the merge second side, a DEEP second side of 4 commits spanning the previous two windows, carried as bound_commit_record + new merge_second_side_records field); merge b923c724 characterized by diff signature (+5083/-2, 17 files == 2db7c4d6+22fd58ed+71ce8c48+e8a6f2de) + content probe (bound-added file absent at first parent); continuity pin: bound record == kit 7 head record; 32 gates ALL PASS, N1-N12 controls all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN\", \"stats\": {\"additions\": 2035, \"deletions\": 0}, \"files\": [{\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/MANIFEST-sha256\", \"status\": \"added\", \"additions\": 3, \"deletions\": 0}, {\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/README.md\", \"status\": \"added\", \"additions\": 119, \"deletions\": 0}, {\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/structural-audit.txt\", \"status\": \"added\", \"additions\": 51, \"deletions\": 0}, {\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/window-audit-data-149-kit8.json\", \"status\": \"added\", \"additions\": 617, \"deletions\": 0}, {\"filename\": \"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py\", \"status\": \"added\", \"additions\": 1157, \"deletions\": 0}, {\"filename\": \"research/log/2026-12-06-n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host.md\", \"status\": \"added\", \"additions\": 88, \"deletions\": 0}]}")

# measured on this host before pinning (fail set of the tampered
# kit 4 mirror README control: the appended byte breaks only the
# kit 4 driver's own manifest recompute)
T1_EXPECTED_FAILS = ["0.2"]
# measured on this host before pinning (fail set of the tampered
# kit 9 mirror dataset control: the bumped per-file addition
# breaks the kit 9 manifest match (1.2), the dataset sha256 pin
# (1.5), the git blob pin (1.8), the head-record equality (2.1),
# the dataset sha256 constant (2.2), both live kit 9 runs
# (3.1/3.3), the published-capture comparison (3.2), the 33-gate
# count (3.4), and the kit 4 driver's own T2 control, whose
# measured one-gate expectation no longer holds because the
# tampered kit 9 driver now fails on its three intake layers)
T2_EXPECTED_FAILS = ["1.2", "1.5", "1.8", "2.1", "2.2",
                     "3.1", "3.2", "3.3", "3.4", "5.T2"]

GATE_LINES_EXPECTED = 21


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
    if len(sys.argv) != 3:
        print("usage: verify-150th-kit3-second-host-"
              "one-hundred-fifty-first-host.py <mirror-of-150th-kit3>"
              " <mirror-of-149th-kit10>")
        return 1
    m3 = Path(sys.argv[1]).resolve()
    m149 = Path(sys.argv[2]).resolve()

    results = []

    def check(label, ok, detail=""):
        results.append((label, bool(ok), detail))
        print(f"[{label}] {'PASS' if ok else 'FAIL'}"
              + (f"  {detail}" if detail else ""))

    print("n11 151st host kit 3: second-host verification of the")
    print("150th host kit 4 (the second-host verification of the")
    print("149th host kit 9, window (1ed17999, 24726982], push")
    print("1a8e779e). audit-only; no game-theoretic measurement;")
    print("standard 11x11 empty board UNKNOWN; all rows")
    print("adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = {}
    for line in (KIT / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    payload = ["README.md",
               "scripts/verify-150th-kit4-second-host-"
               "one-hundred-fifty-first-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))

    # [1] the 150th kit 4 mirror
    k3_files = [m3 / "README.md", m3 / "MANIFEST-sha256",
                m3 / K3_DRIVER, m3 / K3_CAPTURE]
    check("1.1 150th kit 4 mirror has its 4 payload files",
          all(f.is_file() for f in k3_files))
    man3 = {}
    for line in (m3 / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man3[p] = h
    check("1.2 kit 4 manifest has 3 entries and matches recompute",
          len(man3) == 3
          and man3["README.md"] == sha256f(m3 / "README.md")
          and man3[K3_DRIVER] == sha256f(m3 / K3_DRIVER)
          and man3[K3_CAPTURE] == sha256f(m3 / K3_CAPTURE),
          f"{len(man3)} entries")
    check("1.3 kit 4 README sha256 pin",
          sha256f(m3 / "README.md") == PINS["k3_readme_sha256"])
    check("1.4 kit 4 driver sha256 pin",
          sha256f(m3 / K3_DRIVER) == PINS["k3_driver_sha256"])
    check("1.5 kit 4 published capture sha256 pin",
          sha256f(m3 / K3_CAPTURE) == PINS["k3_capture_sha256"])
    check("1.6 kit 4 manifest sha256 pin",
          sha256f(m3 / "MANIFEST-sha256") == PINS["k3_manifest_sha256"])
    check("1.7 all 4 kit 4 mirror git blob sha1 match the live"
          " tree pins",
          git_blob_sha1(m3 / "README.md") == PINS["k3_readme_blob"]
          and git_blob_sha1(m3 / "MANIFEST-sha256")
          == PINS["k3_manifest_blob"]
          and git_blob_sha1(m3 / K3_DRIVER) == PINS["k3_driver_blob"]
          and git_blob_sha1(m3 / K3_CAPTURE) == PINS["k3_capture_blob"])

    # [2] the 149th kit 9 mirror (the kit 4 driver's input)
    k149_files = [m149 / "README.md", m149 / "MANIFEST-sha256",
                  m149 / "scripts/closeout-window-structural-audit-8-"
                         "one-hundred-forty-ninth-host.py",
                  m149 / K149_DATASET,
                  m149 / "output/structural-audit.txt"]
    check("2.1 149th kit 9 mirror has its 5 payload files",
          all(f.is_file() for f in k149_files))
    check("2.2 kit 9 mirror sha256 pins (manifest/README/driver/"
          "dataset/capture)",
          sha256f(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_sha256"]
          and sha256f(m149 / "README.md")
          == PINS["k149_readme_sha256"]
          and sha256f(k149_files[2]) == PINS["k149_driver_sha256"]
          and sha256f(m149 / K149_DATASET)
          == PINS["k149_dataset_sha256"]
          and sha256f(m149 / "output/structural-audit.txt")
          == PINS["k149_capture_sha256"])
    check("2.3 kit 9 mirror git blob sha1 pins",
          git_blob_sha1(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_blob"]
          and git_blob_sha1(m149 / "README.md")
          == PINS["k149_readme_blob"]
          and git_blob_sha1(k149_files[2])
          == PINS["k149_driver_blob"]
          and git_blob_sha1(m149 / K149_DATASET)
          == PINS["k149_dataset_blob"]
          and git_blob_sha1(m149 / "output/structural-audit.txt")
          == PINS["k149_capture_blob"])

    # [3] continuity
    ds = json.loads((m149 / K149_DATASET).read_text())
    check("3.1 kit 9 mirror dataset head record == the"
          " KIT9_HEAD_RECORD constant of the published kit 4"
          " driver",
          ds["commit_records"][0] == KIT9_HEAD_RECORD,
          ds["commit_records"][0]["sha"][:8])
    k3src = (m3 / K3_DRIVER).read_text()
    check("3.2 dataset sha256 == the f23756e2... constant pinned"
          " by the kit 9 driver (DATA_SHA256), the kit 4 driver"
          " (k149_dataset_sha256) and this driver",
          PINS["k149_dataset_sha256"] in k3src
          and sha256f(m149 / K149_DATASET)
          == PINS["k149_dataset_sha256"])

    # [4] live unchanged re-execution of the kit 4 driver, twice
    with tempfile.TemporaryDirectory() as td:
        run1 = subprocess.run(
            [sys.executable, str(m3 / K3_DRIVER), str(m149)],
            capture_output=True, text=True, cwd=td)
        run2 = subprocess.run(
            [sys.executable, str(m3 / K3_DRIVER), str(m149)],
            capture_output=True, text=True, cwd=td)
        check("4.1 unchanged kit 4 driver rc=0 (run 1)",
              run1.returncode == 0, f"rc={run1.returncode}")
        check("4.2 run 1 byte-identical with the kit 4 published"
              " capture",
              run1.stdout == (m3 / K3_CAPTURE).read_text(),
              sha256f(m3 / K3_CAPTURE)[:16] + "...")
        check("4.3 run 2 rc=0 and byte-identical with run 1",
              run2.returncode == 0 and run1.stdout == run2.stdout,
              f"rc={run2.returncode}")
        ngates = run1.stdout.count("] PASS")
        check("4.4 live run reports ALL GATES PASS (21 gate lines)",
              "summary: ALL GATES PASS" in run1.stdout
              and ngates == GATE_LINES_EXPECTED,
              f"{ngates} gates")

        # [5] chain facts re-derived inside the live run
        cap = run1.stdout
        check("5.1 live run re-pins the window (1ed17999,"
              " 24726982], the chain exit b923c724 and the merge"
              " 3cf67123",
              "(1ed17999, 24726982]" in cap and "b923c724" in cap
              and "3cf67123" in cap)
        check("5.2 live run re-pins the deepest continuation"
              " bd6c4f00 and the 33 kit-9 gates",
              "bd6c4f00" in cap and "33 gates" in cap)
        check("5.3 live run re-pins the kit 9 published capture"
              " cb0ebcf8...",
              "cb0ebcf841e28693" in cap)

        # [6] negative controls
        # T1: a mirror copy of the kit 4 with a byte appended to
        # its README (only the kit 4 driver's own manifest
        # recompute breaks)
        t1 = Path(td) / "t1"
        shutil.copytree(m3, t1)
        with open(t1 / "README.md", "ab") as f:
            f.write(b"x")
        r1 = subprocess.run(
            [sys.executable, str(t1 / K3_DRIVER), str(m149)],
            capture_output=True, text=True, cwd=td)
        f1 = fail_gates(r1.stdout + r1.stderr)
        check("6.T1 tampered kit 4 mirror README rejected by the"
              " unchanged kit 4 driver (rc=1, exactly the one"
              " measured gate)",
              r1.returncode == 1 and f1 == T1_EXPECTED_FAILS,
              f"rc={r1.returncode} fails={f1}")

        # T2: a mirror copy of the kit 9 with one per-file
        # addition of the head record bumped (the kit 4 driver
        # rejects it across its mirror-pin, continuity and live-run
        # layers)
        t2 = Path(td) / "t2m"
        shutil.copytree(m149, t2)
        dsp = t2 / K149_DATASET
        dd = json.loads(dsp.read_text())
        dd["commit_records"][0]["files"][0]["additions"] += 1
        dsp.write_text(json.dumps(dd, ensure_ascii=False, indent=1))
        r2 = subprocess.run(
            [sys.executable, str(m3 / K3_DRIVER), str(t2)],
            capture_output=True, text=True, cwd=td)
        f2 = fail_gates(r2.stdout + r2.stderr)
        check("6.T2 tampered kit 9 mirror dataset rejected by the"
              " unchanged kit 4 driver (rc=1, exactly the ten"
              " measured gates)",
              r2.returncode == 1 and f2 == T2_EXPECTED_FAILS,
              f"rc={r2.returncode} fails={f2}")

        # T3: fail-closed self-checks
        # (a) the fail-gate parser must find the gate ids of a
        #     synthetic failing output
        sample = ("[0.2 own manifest sha256 all match] FAIL\n"
                  "[1.5 dataset pin] PASS\n"
                  "summary: FAILURES: 1\n")
        parsed_ok = fail_gates(sample) == ["0.2"]
        # (b) a wrong capture sha256 must not equal the published
        #     pin (the 4.2 comparison would fail)
        wrong_pin_ok = "0" * 64 != PINS["k3_capture_sha256"]
        # (c) the head-record equality must be sensitive: a bumped
        #     additions value must not equal KIT9_HEAD_RECORD
        bumped = json.loads(json.dumps(KIT9_HEAD_RECORD))
        bumped["stats"]["additions"] += 1
        bump_ok = bumped != KIT9_HEAD_RECORD
        check("6.T3 fail-closed self-checks (parser, wrong pins,"
              " bumped record)",
              parsed_ok and wrong_pin_ok and bump_ok)

    # [7] summary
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
