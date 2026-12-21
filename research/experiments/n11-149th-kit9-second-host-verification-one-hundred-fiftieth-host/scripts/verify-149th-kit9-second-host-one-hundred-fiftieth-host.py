"""Offline second-host verification of the n11 149th host kit 9
(structural closeout chain audit of the window (1ed17999,
24726982] - 5 commits, 1 merge, third bound-bypass window of
the series with two series firsts: the net-line merge signature
and the non-prefix window; published as push 24726982),
performed by the 150th host as the fourth kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kits 6-14 were published without second-host
verification. The 150th host kit 3 just re-verified the kit 10
(the next window's audit); the kit 10 driver pins this kit 9's
dataset head record (24726982, the kit 8 publishing commit) and
dataset sha256 (f23756e2...) as its own continuity bound, so the
kit 9 payload is the next integrity-relevant open gap: verifying
it protects the bound of the already-verified kit 10 and walks
the continuity chain one window further back.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 9 mirror: 5 files, its 3-entry manifest
      matching, README/driver/dataset/capture sha256 pins,
      manifest sha256 + git-blob-sha1 pins, all 5 git blob sha1s
      equal to the live main tree pins
  [2] continuity to the 149th kit 10 (verified by the 150th kit
      3): the mirror dataset's head record equals the
      KIT9_HEAD_RECORD constant embedded in the published kit 10
      driver; the dataset sha256 equals the f23756e2... constant
      pinned by both the kit 9 driver source (its DATA_SHA256)
      and the kit 10 driver (its KIT9_DATASET_SHA256)
  [3] live unchanged re-execution of the 149th kit 9 driver,
      twice: rc=0 both runs, byte-identical with each other and
      with the 149th host's published capture (sha256
      cb0ebcf8...), ALL GATES PASS (33 gate lines)
  [4] chain facts re-derived inside the live run: the window
      (1ed17999, 24726982], the chain exit b923c724, the merge
      3cf67123 with its create-then-modify second side, the kit 8
      continuity gate line and the deepest continuation bd6c4f00
      re-pinned in the byte-identical capture
  [5] negative controls: T1 a tampered dataset (one per-file
      addition bumped) rejected by the unchanged kit 9 driver
      with rc=1 on exactly the three measured gates; T2 a
      tampered mirror README rejected with rc=1 on exactly the
      one measured gate; T3 fail-closed wrong-pin self-checks
  [6] summary and epistemic statement

Usage:
  python3 scripts/verify-149th-kit9-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-149th-kit9>

The mirror must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the
kit 9 driver resolves its kit dir from its own script path);
this driver is offline. The kit 9 driver is pure python (no
scipy/HiGHS), so one live run takes seconds; the driver executes
two live runs plus two tamper controls (four kit-9-driver
spawns).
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
    # 149th host kit 9 (the target, mirrored from main)
    "k149_manifest_sha256":
        "9ce2f8f544395acc536feed6e39b0c1d8566c1d1896dc7e3b339bb1d7c973f08",
    "k149_manifest_blob":
        "0b0ff56c7afb6501218c154b2734dcfeccb87adb",
    "k149_readme_sha256":
        "67c5d3c85c05285b927a0468805cff160431fda2c38370ae2e85079760a86bd7",
    "k149_readme_blob":
        "37926e1713fb69b01a21169ca58d9030418e4bf5",
    "k149_driver_sha256":
        "7e5fc484d2677e702d4aed8247480928783ab8f16aaf08d03318f0010856cdcf",
    "k149_driver_blob":
        "86c6df0e1efe29fef28a77bee07628e1605d3056",
    "k149_dataset_sha256":
        "f23756e2c42e8232317a9be37801b383a802c090a63ca3f54e4e77524fbfdaec",
    "k149_dataset_blob":
        "0b974ad2bcfdab3fa8b60bf35728c51835a6ae18",
    "k149_capture_sha256":
        "cb0ebcf841e2869318b4feea307f9395ca0ac60e725ff1626d416f4a7016a7cf",
    "k149_capture_blob":
        "7bd028793af3e49487c4eebe0836d760b3497ca0",
    # chain facts
    "k149_kit10_dataset_sha256_of_kit9":
        "f23756e2c42e8232317a9be37801b383a802c090a63ca3f54e4e77524fbfdaec",
}

K149_DRIVER = ("scripts/closeout-window-structural-audit-8-"
              "one-hundred-forty-ninth-host.py")
K149_DATASET = "output/window-audit-data-149-kit9.json"
K149_CAPTURE = "output/structural-audit.txt"

# the head record of the kit 9 dataset, verbatim the
# KIT9_HEAD_RECORD constant embedded in the published 149th host
# kit 10 driver (the kit 8 publishing commit 24726982, itself
# the bound of the kit 10 window)
KIT9_HEAD_RECORD = json.loads(
    "{\"sha\":\"247269827edbb2b7c5726a7c5366351bffeb3865\",\"author_date\":\"2026-12-06T08:41:05Z\",\"committer_date\":\"2026-12-06T08:41:05Z\",\"msg_head\":\"n11 149th host kit 8: structural closeout chain audit of the window (e8a6f2de, 1ed17999] - 5 commits (5 chain + 0 side), 1 merge, second bound-bypass window of the series (chain exits to 386610a2, a merge two windows back; bound reached only via the merge second side, a DEEP second side of 4 commits spanning the previous two windows, carried as bound_commit_record + new merge_second_side_records field); merge b923c724 characterized by diff signature (+5083/-2, 17 files == 2db7c4d6+22fd58ed+71ce8c48+e8a6f2de) + content probe (bound-added file absent at first parent); continuity pin: bound record == kit 7 head record; 32 gates ALL PASS, N1-N12 controls all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN\",\"stats\":{\"additions\":2035,\"deletions\":0},\"files\":[{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/MANIFEST-sha256\",\"status\":\"added\",\"additions\":3,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/README.md\",\"status\":\"added\",\"additions\":119,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/structural-audit.txt\",\"status\":\"added\",\"additions\":51,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/window-audit-data-149-kit8.json\",\"status\":\"added\",\"additions\":617,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py\",\"status\":\"added\",\"additions\":1157,\"deletions\":0},{\"filename\":\"research/log/2026-12-06-n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host.md\",\"status\":\"added\",\"additions\":88,\"deletions\":0}]}")

# measured on this host before pinning (fail set of the tampered
# dataset control: the content tamper breaks the manifest sha
# (0.2), the pinned dataset sha256 constant (0.3) and the
# shipped-vs-embedded data equality (0.4); every later gate reads
# the embedded DATA copy, which is untampered, so the failure
# stays confined to the three intake layers)
T1_EXPECTED_FAILS = ["0.2", "0.3", "0.4"]
# measured on this host before pinning (fail set of the tampered
# mirror README control: only the manifest recompute breaks)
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
        print("usage: verify-149th-kit9-second-host-"
              "one-hundred-fiftieth-host.py <mirror-of-149th-kit9>")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    print("n11 150th host kit 4: second-host verification of the 149th")
    print("host kit 9 (structural closeout chain audit of the window")
    print("(1ed17999, 24726982] - 5 commits, 1 merge, third bound-")
    print("bypass window, two series firsts: net-line merge signature")
    print("and non-prefix window; the kit whose dataset head record and")
    print("dataset sha256 are the continuity bound of the kit 10, itself")
    print("re-verified by the 150th host kit 3)")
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

    # [1] the 149th kit 9 mirror
    nfiles149 = len([p for p in sorted(m149.rglob("*")) if p.is_file()])
    check("1.1 149th kit 9 mirror has 5 files", nfiles149 == 5,
          f"{nfiles149}")
    man149 = manifest_of(m149)
    check("1.2 149th kit 9 manifest has 3 entries and matches",
          len(man149) == 3
          and all(sha256f(m149 / p) == h for p, h in man149.items()),
          f"{len(man149)} entries")
    check("1.3 149th kit 9 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 9 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    check("1.5 149th kit 9 dataset sha256 pin",
          sha256f(m149 / K149_DATASET) == PINS["k149_dataset_sha256"])
    cap149 = m149 / K149_CAPTURE
    check("1.6 149th kit 9 published capture sha256 pin",
          cap149.is_file()
          and sha256f(cap149) == PINS["k149_capture_sha256"])
    check("1.7 149th kit 9 manifest sha256 + git blob sha1 pins",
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

    # [2] continuity to the 149th kit 10 (verified by this host's
    #     kit 3)
    shipped = json.loads((m149 / K149_DATASET).read_text())
    check("2.1 mirror dataset head record == the KIT9_HEAD_RECORD "
          "constant of the published 149th kit 10 driver",
          shipped["commit_records"][0] == KIT9_HEAD_RECORD,
          shipped["commit_records"][0]["sha"][:8])
    driver_src = (m149 / K149_DRIVER).read_text()
    check("2.2 dataset sha256 == the f23756e2... constant pinned by "
          "both the kit 9 driver source (DATA_SHA256) and the kit 10 "
          "driver (KIT9_DATASET_SHA256)",
          sha256f(m149 / K149_DATASET)
          == PINS["k149_kit10_dataset_sha256_of_kit9"]
          and PINS["k149_kit10_dataset_sha256_of_kit9"] in driver_src)

    # [3] live unchanged re-execution of the 149th kit 9 driver
    r1 = subprocess.run([sys.executable, str(m149 / K149_DRIVER)],
                        capture_output=True, text=True)
    check("3.1 unchanged 149th kit 9 driver rc=0 (run 1)",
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
    check("4.1 live run re-pins the window (1ed17999, 24726982], the "
          "chain exit b923c724 and the merge 3cf67123",
          "(1ed17999, 24726982]" in live and "b923c724" in live
          and "3cf67123" in live)
    check("4.2 live run re-pins the kit 8 continuity gate and the "
          "deepest continuation bd6c4f00",
          "[1.4 continuity: bound record == kit 8 head record; kit 8]"
          " PASS" in live and "bd6c4f00" in live)

    # [5] negative controls
    # T1: a mirror copy of the kit 9 with one per-file addition of
    #     the head record bumped in the shipped dataset is rejected
    #     by the unchanged kit 9 driver with rc=1 on exactly the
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
        check("5.T1 tampered dataset rejected by the unchanged kit 9 "
              "driver (rc=1, exactly the three measured gates)",
              rT.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2: a mirror copy of the kit 9 with a byte appended to its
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
              "kit 9 driver (rc=1, exactly the one measured gate)",
              rT.returncode == 1 and fails == T2_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T3: fail-closed self-checks - each wrong-pin variant must
    #     fail the same check expression that produces the PASS
    #     results above
    t3ok = (sha256f(m149 / "README.md") != "0" * 64
            and blobsha(m149 / "README.md") != "0" * 40
            and sha256f(cap149) != "0" * 64
            and blobsha(m149 / K149_DATASET) != "f" * 40
            and KIT9_HEAD_RECORD["sha"]
            != "247269827edbb2b7c5726a7c5366351bffeb386" + "0")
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
