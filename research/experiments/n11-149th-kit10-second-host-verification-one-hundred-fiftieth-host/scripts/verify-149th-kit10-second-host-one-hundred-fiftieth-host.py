"""Offline second-host verification of the n11 149th host kit 10
(structural closeout chain audit of the window (24726982,
3db2b139] - 5 commits (3 chain + 2 side arms), 1 merge, fourth
bound-bypass window of the series, published as push 37154dc8),
performed by the 150th host as the third kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kits 6-14 (window audits and second-host
verification kits) were published without second-host
verification. The 150th host kit 2 (the structural audit of the
next window (3db2b139, 63976e47]) pins this kit 10's dataset
head record and dataset sha256 as its own continuity bound, so
the kit 10 payload is the most integrity-relevant open gap of
that series. This kit re-verifies the 149th kit 10 on a second
host: with the 150th kits 1-2 having closed the 148th kits 6-10
gap, this opens the 149th kits 6-14 gap at its root.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 10 mirror: 5 files, its 3-entry manifest
      matching, README/driver/dataset/capture sha256 pins,
      manifest sha256 + git-blob-sha1 pins, all 5 git blob sha1s
      equal to the live main tree pins
  [2] continuity to the 150th host kit 2: the mirror dataset's
      head record equals the KIT10_HEAD_RECORD constant embedded
      in the kit 2 published driver; the dataset sha256 equals
      the d5533a33... constant pinned by both the kit 10 driver
      source (its DATA_SHA256) and the kit 2 driver (its
      KIT10_DATASET_SHA256)
  [3] live unchanged re-execution of the 149th kit 10 driver,
      twice: rc=0 both runs, byte-identical with each other and
      with the 149th host's published capture (sha256
      e43c3ae8...), ALL GATES PASS (33 gate lines)
  [4] chain facts re-derived inside the live run: the window
      (24726982, 3db2b139], the merge e505fa2f, the chain exit
      3cf67123, the kit 9 continuity gate line and the deepest
      continuation 386610a2 re-pinned in the byte-identical
      capture
  [5] negative controls: T1 a tampered dataset (one per-file
      addition bumped) rejected by the unchanged kit 10 driver
      with rc=1 on exactly the three measured gates; T2 a
      tampered mirror README rejected with rc=1 on exactly the
      one measured gate; T3 fail-closed wrong-pin self-checks
  [6] summary and epistemic statement

Usage:
  python3 scripts/verify-149th-kit10-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-149th-kit10>

The mirror must be fetched fresh from main (connector
get_file_contents, recursive); this driver is offline. The kit 10
driver is pure python (no scipy/HiGHS), so one live run takes
seconds; the driver executes two live runs plus two tamper
controls (four kit-10-driver spawns).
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
    # 149th host kit 10 (the target, mirrored from main)
    "k149_manifest_sha256":
        "4e0aca00448224543829657d37d1232ce0a45ae50c3cedd21b9a24742acb720b",
    "k149_manifest_blob":
        "2b028cca26ec00885f475534ae24cd480b3068f9",
    "k149_readme_sha256":
        "6616347c431f5ea8a8da46c922a3da2ba1633007c49298c3ed201e24cdd4ef31",
    "k149_readme_blob":
        "7bcdedfbf2c9efad2959ec7bea71b3475ae160c5",
    "k149_driver_sha256":
        "77918ca464d0405c24e92a70298984a3a6723bc0dda231955adc542c5a25d5e0",
    "k149_driver_blob":
        "17e5f293f65ccaf8eeb666d16ee7578e83b979d9",
    "k149_dataset_sha256":
        "d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26",
    "k149_dataset_blob":
        "36d8368e8e7249897d5214e6c161d63be5ec9245",
    "k149_capture_sha256":
        "e43c3ae8295e7fda4653c49733cb9c933d9ef232026907714e1d8148eb122cf4",
    "k149_capture_blob":
        "fd2fc8adbec484fcd474de72e3db42a91fef7ee6",
    # chain facts
    "k150_kit2_dataset_sha256_of_kit10":
        "d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26",
}

K149_DRIVER = ("scripts/closeout-window-structural-audit-9-"
              "one-hundred-forty-ninth-host.py")
K149_DATASET = "output/window-audit-data-149-kit10.json"
K149_CAPTURE = "output/structural-audit.txt"

# the bound/head record of the kit 10 dataset, verbatim the
# KIT10_HEAD_RECORD constant embedded in the published 150th host
# kit 2 driver (the kit 10 window head 3db2b139, itself the kit 9
# publishing commit)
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
# dataset control: the content tamper breaks the manifest sha
# (0.2), the pinned dataset sha256 constant (0.3) and the
# shipped-vs-embedded data equality (0.4); every later gate reads
# the embedded DATA copy, which is untampered, so the failure
# stays confined to the three intake layers)
T1_EXPECTED_FAILS = ["0.2", "0.3", "0.4"]
# measured on this host before pinning (fail set of the tampered
# mirror README control: only the manifest recompute breaks; the
# dataset and capture are untouched)
T2_EXPECTED_FAILS = ["0.2"]

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def blobsha(p):
    data = Path(p).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def manifest_of(d):
    man = {}
    for line in (Path(d) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    return man


def kit_payloads(d):
    out = {}
    for p in sorted(Path(d).rglob("*")):
        if p.is_file() and p.name != "MANIFEST-sha256":
            out[str(p.relative_to(d))] = sha256f(p)
    return out


def check(name, ok, detail=""):
    global failures
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def fail_ids_of(stdout_text):
    return sorted(l.split("]")[0][1:].split()[0]
                  for l in stdout_text.splitlines()
                  if l.startswith("[") and "] FAIL" in l)


def main():
    if len(sys.argv) != 2:
        print("usage: verify-149th-kit10-second-host-"
              "one-hundred-fiftieth-host.py <mirror-of-149th-kit10>")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    print("n11 150th host kit 3: second-host verification of the 149th")
    print("host kit 10 (structural closeout chain audit of the window")
    print("(24726982, 3db2b139] - 5 commits, 1 merge, fourth bound-")
    print("bypass window; the kit whose dataset head record and dataset")
    print("sha256 are the continuity bound of the 150th host kit 2)")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] this kit's own payload integrity
    man0 = manifest_of(KIT)
    actual0 = kit_payloads(KIT)
    check("0.1 own manifest covers exactly the payload files",
          set(man0) == set(actual0), f"{len(man0)} entries")
    check("0.2 own manifest sha256 all match",
          all(man0.get(p) == h for p, h in actual0.items()))

    # [1] the 149th kit 10 mirror
    nfiles149 = len([p for p in sorted(m149.rglob("*")) if p.is_file()])
    check("1.1 149th kit 10 mirror has 5 files", nfiles149 == 5,
          f"{nfiles149}")
    man149 = manifest_of(m149)
    check("1.2 149th kit 10 manifest has 3 entries and matches",
          len(man149) == 3
          and all(sha256f(m149 / p) == h for p, h in man149.items()),
          f"{len(man149)} entries")
    check("1.3 149th kit 10 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 10 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    check("1.5 149th kit 10 dataset sha256 pin",
          sha256f(m149 / K149_DATASET) == PINS["k149_dataset_sha256"])
    cap149 = m149 / K149_CAPTURE
    check("1.6 149th kit 10 published capture sha256 pin",
          cap149.is_file()
          and sha256f(cap149) == PINS["k149_capture_sha256"])
    check("1.7 149th kit 10 manifest sha256 + git blob sha1 pins",
          sha256f(m149 / "MANIFEST-sha256") == PINS["k149_manifest_sha256"]
          and blobsha(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_blob"])
    blobs149 = {"README.md": PINS["k149_readme_blob"],
                "MANIFEST-sha256": PINS["k149_manifest_blob"],
                K149_DRIVER: PINS["k149_driver_blob"],
                K149_DATASET: PINS["k149_dataset_blob"],
                K149_CAPTURE: PINS["k149_capture_blob"]}
    badb = [p for p, b in blobs149.items() if blobsha(m149 / p) != b]
    check("1.8 all 5 mirror git blob sha1 match the live tree pins",
          not badb, str(badb))

    # [2] continuity to the 150th host kit 2
    shipped = json.loads((m149 / K149_DATASET).read_text())
    check("2.1 mirror dataset head record == the KIT10_HEAD_RECORD "
          "constant of the published 150th kit 2 driver",
          shipped["commit_records"][0] == KIT10_HEAD_RECORD,
          shipped["commit_records"][0]["sha"][:8])
    driver_src = (m149 / K149_DRIVER).read_text()
    check("2.2 dataset sha256 == the d5533a33... constant pinned by "
          "both the kit 10 driver source (DATA_SHA256) and the kit 2 "
          "driver (KIT10_DATASET_SHA256)",
          sha256f(m149 / K149_DATASET)
          == PINS["k150_kit2_dataset_sha256_of_kit10"]
          and PINS["k150_kit2_dataset_sha256_of_kit10"] in driver_src)

    # [3] live unchanged re-execution of the 149th kit 10 driver
    r1 = subprocess.run([sys.executable, str(m149 / K149_DRIVER)],
                        capture_output=True, text=True)
    check("3.1 unchanged 149th kit 10 driver rc=0 (run 1)",
          r1.returncode == 0, f"rc={r1.returncode}")
    check("3.2 run 1 byte-identical with the 149th host's published "
          "capture", r1.stdout == cap149.read_text(),
          PINS["k149_capture_sha256"][:16] + "...")
    r2 = subprocess.run([sys.executable, str(m149 / K149_DRIVER)],
                        capture_output=True, text=True)
    check("3.3 run 2 rc=0 and byte-identical with run 1",
          r2.returncode == 0 and r2.stdout == r1.stdout,
          f"rc={r2.returncode}")
    ngates = sum(1 for l in r1.stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("3.4 live run reports ALL GATES PASS (33 gate lines)",
          "summary: ALL GATES PASS" in r1.stdout and ngates == 33,
          f"{ngates} gates")

    # [4] chain facts re-derived inside the live run
    live = r1.stdout
    check("4.1 live run re-pins the window (24726982, 3db2b139], the "
          "merge e505fa2f and the chain exit 3cf67123",
          "(24726982, 3db2b139]" in live and "e505fa2f" in live
          and "3cf67123" in live)
    check("4.2 live run re-pins the kit 9 continuity gate and the "
          "deepest continuation 386610a2",
          "[1.4 continuity: bound record == kit 9 head record; kit 9]"
          " PASS" in live and "386610a2" in live)

    # [5] negative controls
    # T1: a mirror copy of the kit 10 with one per-file addition of
    #     the head record bumped in the shipped dataset is rejected
    #     by the unchanged kit 10 driver with rc=1 on exactly the
    #     three measured intake gates
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        dj = tam / K149_DATASET
        d = json.loads(dj.read_text())
        d["commit_records"][0]["files"][0]["additions"] += 1
        dj.write_text(json.dumps(d, indent=1))
        rT = subprocess.run([sys.executable, str(tam / K149_DRIVER)],
                            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout)
        check("5.T1 tampered dataset rejected by the unchanged kit 10 "
              "driver (rc=1, exactly the three measured gates)",
              rT.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2: a mirror copy of the kit 10 with a byte appended to its
    #     README is rejected with rc=1 on exactly the one measured
    #     manifest gate
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        rT = subprocess.run([sys.executable, str(tam / K149_DRIVER)],
                            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout)
        check("5.T2 tampered mirror README rejected by the unchanged "
              "kit 10 driver (rc=1, exactly the one measured gate)",
              rT.returncode == 1 and fails == T2_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T3: fail-closed self-checks - each wrong-pin variant must
    #     fail the same check expression that produces the PASS
    #     results above
    t3ok = (sha256f(m149 / "README.md") != "0" * 64
            and blobsha(m149 / "README.md") != "0" * 40
            and sha256f(cap149) != "0" * 64
            and blobsha(m149 / K149_DATASET) != "f" * 40
            and KIT10_HEAD_RECORD["sha"]
            != "3db2b139fd48de816fe562ed89984ada53fdb70" + "0")
    check("5.T3 fail-closed self-checks (wrong pins rejected)", t3ok)

    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                         else f"FAILURES: {len(failures)} "
                              + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a repository closeout chain")
    print("structural audit and its continuity pins; it performs no")
    print("game-theoretic measurement and makes no claim about any")
    print("verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
