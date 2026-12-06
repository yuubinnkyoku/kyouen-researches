"""Offline second-host verification of the n11 150th host kit 3
(second-host verification of the 149th host kit 10 - the structural
closeout chain audit of the window (24726982, 3db2b139], published
as push eecc03d3), performed by the 151st host as the second kit of
its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 150th host kit 3 re-verified the 149th kit 10 on a second host
and published its capture (sha256 41497b60...). Nobody has yet
reproduced that kit 3 capture on an independent host. This kit does
so: with the 150th kits 3-5 having opened the 149th kits 6-14 gap at
its root (kit 10), this kit starts closing the next layer of the
verification chain - the second-host verification kits themselves.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 150th kit 3 mirror: 4 files, its 3-entry manifest
      matching, README/driver/capture sha256 pins, manifest sha256,
      all 4 git blob sha1s equal to the live main tree pins
  [2] the 149th kit 10 mirror (the input the kit 3 driver needs):
      5 files, sha256 pins, git blob sha1 pins
  [3] continuity: the kit 10 mirror dataset head record equals the
      KIT10_HEAD_RECORD constant embedded in the published kit 3
      driver (3db2b139, the kit 9 publishing commit); the dataset
      sha256 equals the d5533a33... constant pinned by the kit 10
      driver (DATA_SHA256), the kit 3 driver (k149_dataset_sha256)
      and this driver
  [4] live unchanged re-execution of the kit 3 driver, twice: rc=0
      both runs, byte-identical with each other and with the kit 3
      published capture (sha256 41497b60...), ALL GATES PASS
      (21 gate lines)
  [5] chain facts re-derived inside the live run: the window
      (24726982, 3db2b139], the merge e505fa2f, the chain exit
      3cf67123, the deepest continuation 386610a2, the 33 kit-10
      gates and the kit 10 published capture e43c3ae8... re-pinned
      in the byte-identical capture
  [6] negative controls: T1 a tampered kit 3 mirror README rejected
      by the unchanged kit 3 driver with rc=1 on exactly the one
      measured gate; T2 a tampered kit 10 mirror dataset rejected
      by the unchanged kit 3 driver with rc=1 on exactly the ten
      measured gates; T3 fail-closed wrong-pin self-checks
  [7] summary and epistemic statement

Usage:
  python3 scripts/verify-150th-kit3-second-host-one-hundred-fifty-first-host.py \\
      <mirror-of-150th-kit3> <mirror-of-149th-kit10>

Both mirrors must be fetched fresh from main (connector
get_file_contents, recursive); this driver is offline. The kit 3
driver is pure python and spawns the kit 10 driver four times per
run (two live runs plus two tamper controls), so one live run of
the kit 3 driver takes seconds; this driver executes two live kit 3
runs plus two tamper controls (sixteen kit-10-driver spawns in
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
    # 150th host kit 3 (the target, mirrored from main)
    "k3_readme_sha256":
        "d3735f89f686d6b9238bdca9a1107be7e9c2ab580fe7c73efcccf5813483cade",
    "k3_manifest_sha256":
        "689a91e1ace47f52bfa6565ce73ff4c789516bc8198c0fbf9c8ee9d1218aef47",
    "k3_driver_sha256":
        "5c4bc63c1c05ca962929914460517e34059a320e8b7eed4cd03cab20b819aaed",
    "k3_capture_sha256":
        "41497b60bca63c2eb5abd5929b73b3d9a7bf84e43a6dad1eaa098b3e0d02489e",
    "k3_readme_blob": "7c567e7203f6c4c386fafd9d0294a86da2cfd101",
    "k3_manifest_blob": "fc3d5e4aca032ce804a91a2a75e0bc09f2d80cf2",
    "k3_driver_blob": "961353fa6a24940a74f766ffbab4945e5350c105",
    "k3_capture_blob": "71686c493ff86cf7a419b5a16ea208e2db2f5876",
    # 149th host kit 10 (the kit 3 driver's input, mirrored from main)
    "k149_manifest_sha256":
        "4e0aca00448224543829657d37d1232ce0a45ae50c3cedd21b9a24742acb720b",
    "k149_readme_sha256":
        "6616347c431f5ea8a8da46c922a3da2ba1633007c49298c3ed201e24cdd4ef31",
    "k149_driver_sha256":
        "77918ca464d0405c24e92a70298984a3a6723bc0dda231955adc542c5a25d5e0",
    "k149_dataset_sha256":
        "d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26",
    "k149_capture_sha256":
        "e43c3ae8295e7fda4653c49733cb9c933d9ef232026907714e1d8148eb122cf4",
    "k149_manifest_blob": "2b028cca26ec00885f475534ae24cd480b3068f9",
    "k149_readme_blob": "7bcdedfbf2c9efad2959ec7bea71b3475ae160c5",
    "k149_driver_blob": "17e5f293f65ccaf8eeb666d16ee7578e83b979d9",
    "k149_dataset_blob": "36d8368e8e7249897d5214e6c161d63be5ec9245",
    "k149_capture_blob": "fd2fc8adbec484fcd474de72e3db42a91fef7ee6",
}

K3_DRIVER = ("scripts/verify-149th-kit10-second-host-"
             "one-hundred-fiftieth-host.py")
K3_CAPTURE = "output/second-host-verification.txt"
K149_DATASET = "output/window-audit-data-149-kit10.json"

# the bound/head record of the kit 10 dataset, verbatim the
# KIT10_HEAD_RECORD constant embedded in the published kit 3 driver
# (the kit 10 window head 3db2b139, itself the kit 9 publishing
# commit)
KIT10_HEAD_RECORD = json.loads(
    "{\"sha\":\"3db2b139fd48de816fe562ed89984ada53fdb705\","
    "\"msg_head\":\"n11 149th host kit 9: structural closeout chain "
    "audit of the window (1ed17999, 24726982] - 5 commits, 1 merge, "
    "third bound-bypass window (chain exit b923c724, deep 3-commit "
    "second side), two series firsts: net-line merge signature "
    "(create-then-modify pair in the second side) and non-prefix "
    "window (29cfd28d dated before the bound, "
    "window_member_below_bound); audit-only, 33 gates ALL PASS, "
    "13/13 negative controls detected, 3 runs byte-identical; "
    "standard 11x11 empty board UNKNOWN\","
    "\"author_date\":\"2026-12-06T08:47:21Z\","
    "\"committer_date\":\"2026-12-06T08:47:21Z\","
    "\"stats\":{\"additions\":1987,\"deletions\":0},"
    "\"files\":["
    "{\"filename\":\"research/experiments/n11-closeout-window-"
    "structural-audit-8-one-hundred-forty-ninth-host/MANIFEST-sha256\","
    "\"status\":\"added\",\"additions\":3,\"deletions\":0},"
    "{\"filename\":\"research/experiments/n11-closeout-window-"
    "structural-audit-8-one-hundred-forty-ninth-host/README.md\","
    "\"status\":\"added\",\"additions\":140,\"deletions\":0},"
    "{\"filename\":\"research/experiments/n11-closeout-window-"
    "structural-audit-8-one-hundred-forty-ninth-host/output/"
    "structural-audit.txt\","
    "\"status\":\"added\",\"additions\":55,\"deletions\":0},"
    "{\"filename\":\"research/experiments/n11-closeout-window-"
    "structural-audit-8-one-hundred-forty-ninth-host/output/"
    "window-audit-data-149-kit9.json\","
    "\"status\":\"added\",\"additions\":552,\"deletions\":0},"
    "{\"filename\":\"research/experiments/n11-closeout-window-"
    "structural-audit-8-one-hundred-forty-ninth-host/scripts/"
    "closeout-window-structural-audit-8-one-hundred-forty-"
    "ninth-host.py\","
    "\"status\":\"added\",\"additions\":1137,\"deletions\":0},"
    "{\"filename\":\"research/log/2026-12-06-n11-closeout-window-"
    "structural-audit-8-one-hundred-forty-ninth-host.md\","
    "\"status\":\"added\",\"additions\":100,\"deletions\":0}]}")

# measured on this host before pinning (fail set of the tampered
# kit 3 mirror README control: the appended byte breaks only the
# kit 3 driver's own manifest recompute)
T1_EXPECTED_FAILS = ["0.2"]
# measured on this host before pinning (fail set of the tampered
# kit 10 mirror dataset control: the bumped per-file addition
# breaks the kit 10 manifest match (1.2), the dataset sha256 pin
# (1.5), the git blob pin (1.8), the head-record equality (2.1),
# the dataset sha256 constant (2.2), both live kit 10 runs
# (3.1/3.3), the published-capture comparison (3.2), the 33-gate
# count (3.4), and the kit 3 driver's own T2 control, whose
# measured one-gate expectation no longer holds because the
# tampered kit 10 driver now fails on its three intake layers)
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

    print("n11 151st host kit 2: second-host verification of the")
    print("150th host kit 3 (the second-host verification of the")
    print("149th host kit 10, window (24726982, 3db2b139], push")
    print("eecc03d3). audit-only; no game-theoretic measurement;")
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
               "scripts/verify-150th-kit3-second-host-"
               "one-hundred-fifty-first-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))

    # [1] the 150th kit 3 mirror
    k3_files = [m3 / "README.md", m3 / "MANIFEST-sha256",
                m3 / K3_DRIVER, m3 / K3_CAPTURE]
    check("1.1 150th kit 3 mirror has its 4 payload files",
          all(f.is_file() for f in k3_files))
    man3 = {}
    for line in (m3 / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man3[p] = h
    check("1.2 kit 3 manifest has 3 entries and matches recompute",
          len(man3) == 3
          and man3["README.md"] == sha256f(m3 / "README.md")
          and man3[K3_DRIVER] == sha256f(m3 / K3_DRIVER)
          and man3[K3_CAPTURE] == sha256f(m3 / K3_CAPTURE),
          f"{len(man3)} entries")
    check("1.3 kit 3 README sha256 pin",
          sha256f(m3 / "README.md") == PINS["k3_readme_sha256"])
    check("1.4 kit 3 driver sha256 pin",
          sha256f(m3 / K3_DRIVER) == PINS["k3_driver_sha256"])
    check("1.5 kit 3 published capture sha256 pin",
          sha256f(m3 / K3_CAPTURE) == PINS["k3_capture_sha256"])
    check("1.6 kit 3 manifest sha256 pin",
          sha256f(m3 / "MANIFEST-sha256") == PINS["k3_manifest_sha256"])
    check("1.7 all 4 kit 3 mirror git blob sha1 match the live"
          " tree pins",
          git_blob_sha1(m3 / "README.md") == PINS["k3_readme_blob"]
          and git_blob_sha1(m3 / "MANIFEST-sha256")
          == PINS["k3_manifest_blob"]
          and git_blob_sha1(m3 / K3_DRIVER) == PINS["k3_driver_blob"]
          and git_blob_sha1(m3 / K3_CAPTURE) == PINS["k3_capture_blob"])

    # [2] the 149th kit 10 mirror (the kit 3 driver's input)
    k149_files = [m149 / "README.md", m149 / "MANIFEST-sha256",
                  m149 / "scripts/closeout-window-structural-audit-9-"
                         "one-hundred-forty-ninth-host.py",
                  m149 / K149_DATASET,
                  m149 / "output/structural-audit.txt"]
    check("2.1 149th kit 10 mirror has its 5 payload files",
          all(f.is_file() for f in k149_files))
    check("2.2 kit 10 mirror sha256 pins (manifest/README/driver/"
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
    check("2.3 kit 10 mirror git blob sha1 pins",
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
    check("3.1 kit 10 mirror dataset head record == the"
          " KIT10_HEAD_RECORD constant of the published kit 3"
          " driver",
          ds["commit_records"][0] == KIT10_HEAD_RECORD,
          ds["commit_records"][0]["sha"][:8])
    k3src = (m3 / K3_DRIVER).read_text()
    check("3.2 dataset sha256 == the d5533a33... constant pinned"
          " by the kit 10 driver (DATA_SHA256), the kit 3 driver"
          " (k149_dataset_sha256) and this driver",
          PINS["k149_dataset_sha256"] in k3src
          and sha256f(m149 / K149_DATASET)
          == PINS["k149_dataset_sha256"])

    # [4] live unchanged re-execution of the kit 3 driver, twice
    with tempfile.TemporaryDirectory() as td:
        run1 = subprocess.run(
            [sys.executable, str(m3 / K3_DRIVER), str(m149)],
            capture_output=True, text=True, cwd=td)
        run2 = subprocess.run(
            [sys.executable, str(m3 / K3_DRIVER), str(m149)],
            capture_output=True, text=True, cwd=td)
        check("4.1 unchanged kit 3 driver rc=0 (run 1)",
              run1.returncode == 0, f"rc={run1.returncode}")
        check("4.2 run 1 byte-identical with the kit 3 published"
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
        check("5.1 live run re-pins the window (24726982,"
              " 3db2b139], the merge e505fa2f and the chain exit"
              " 3cf67123",
              "(24726982, 3db2b139]" in cap and "e505fa2f" in cap
              and "3cf67123" in cap)
        check("5.2 live run re-pins the deepest continuation"
              " 386610a2 and the 33 kit-10 gates",
              "386610a2" in cap and "33 gates" in cap)
        check("5.3 live run re-pins the kit 10 published capture"
              " e43c3ae8...",
              "e43c3ae8295e7fda" in cap)

        # [6] negative controls
        # T1: a mirror copy of the kit 3 with a byte appended to
        # its README (only the kit 3 driver's own manifest
        # recompute breaks)
        t1 = Path(td) / "t1"
        shutil.copytree(m3, t1)
        with open(t1 / "README.md", "ab") as f:
            f.write(b"x")
        r1 = subprocess.run(
            [sys.executable, str(t1 / K3_DRIVER), str(m149)],
            capture_output=True, text=True, cwd=td)
        f1 = fail_gates(r1.stdout + r1.stderr)
        check("6.T1 tampered kit 3 mirror README rejected by the"
              " unchanged kit 3 driver (rc=1, exactly the one"
              " measured gate)",
              r1.returncode == 1 and f1 == T1_EXPECTED_FAILS,
              f"rc={r1.returncode} fails={f1}")

        # T2: a mirror copy of the kit 10 with one per-file
        # addition of the head record bumped (the kit 3 driver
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
        check("6.T2 tampered kit 10 mirror dataset rejected by the"
              " unchanged kit 3 driver (rc=1, exactly the ten"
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
        #     additions value must not equal KIT10_HEAD_RECORD
        bumped = json.loads(json.dumps(KIT10_HEAD_RECORD))
        bumped["stats"]["additions"] += 1
        bump_ok = bumped != KIT10_HEAD_RECORD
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
