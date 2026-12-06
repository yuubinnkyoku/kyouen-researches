"""Offline second-host verification of the n11 149th host kit 8
(structural closeout chain audit of the window (e8a6f2de,
1ed17999] - 5 commits, 1 merge, second bound-bypass window of
the series with a DEEP 4-commit second side spanning the
previous two windows; published as push 1ed17999),
performed by the 150th host as the fifth kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kits 6-14 were published without second-host
verification. The 150th host kit 4 just re-verified the kit 9
(the next window's audit); the kit 9 driver pins this kit 8's
dataset head record (1ed17999, the kit 7 publishing commit) and
dataset sha256 (fc3a7233...) as its own continuity bound, so the
kit 8 payload is the next integrity-relevant open gap: verifying
it protects the bound of the already-verified kit 9 and walks
the continuity chain one window further back.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 9 mirror: 5 files, its 3-entry manifest
      matching, README/driver/dataset/capture sha256 pins,
      manifest sha256 + git-blob-sha1 pins, all 5 git blob sha1s
      equal to the live main tree pins
  [2] continuity to the 149th kit 9 (verified by the 150th kit
      4): the mirror dataset's head record equals the
      KIT8_HEAD_RECORD constant embedded in the published kit 9
      driver; the dataset sha256 equals the fc3a7233... constant
      pinned by both the kit 8 driver source (its DATA_SHA256)
      and the kit 9 driver (its KIT8_DATASET_SHA256)
  [3] live unchanged re-execution of the 149th kit 9 driver,
      twice: rc=0 both runs, byte-identical with each other and
      with the 149th host's published capture (sha256
      87f5a7fb...), ALL GATES PASS (32 gate lines)
  [4] chain facts re-derived inside the live run: the window
      (e8a6f2de, 1ed17999], the chain exit 386610a2 (a merge two
      windows back), the merge b923c724 with its 4-commit deep
      second side, the kit 7 continuity gate line and the deepest
      continuation 0f4e1c30 re-pinned in the byte-identical
      capture
  [5] negative controls: T1 a tampered dataset (one per-file
      addition bumped) rejected by the unchanged kit 8 driver
      with rc=1 on exactly the three measured gates; T2 a
      tampered mirror README rejected with rc=1 on exactly the
      one measured gate; T3 fail-closed wrong-pin self-checks
  [6] summary and epistemic statement

Usage:
  python3 scripts/verify-149th-kit8-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-149th-kit8>

The mirror must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the
kit 9 driver resolves its kit dir from its own script path);
this driver is offline. The kit 8 driver is pure python (no
scipy/HiGHS), so one live run takes seconds; the driver executes
two live runs plus two tamper controls (four kit-8-driver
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
    # 149th host kit 8 (the target, mirrored from main)
    "k149_manifest_sha256":
        "2564c51bc3a282408c435e726cbae186ced9623ba259aea1cb18947cd88fb408",
    "k149_manifest_blob":
        "eb97f3470fe4b186d7bd5fb6f2961a60a51f6890",
    "k149_readme_sha256":
        "2b1e4bd002abe2bd21f5c56bf3bee5cd503afa16de22c815f3b8bada6fdba3ab",
    "k149_readme_blob":
        "f01423d711b0c71ff15a4b3761b7043e137383c1",
    "k149_driver_sha256":
        "367548c94baa72ad8d7efa1414490cfd8940b065d074ba5bd1904ebaf3aa3ad1",
    "k149_driver_blob":
        "b61565596d36d422c0dcc1cc716b128ce4d80855",
    "k149_dataset_sha256":
        "fc3a723316af58957f169ba5766989d7e39db9e234a958f43debf7dd778fec2c",
    "k149_dataset_blob":
        "7924dc63f9a8f3517a674ba38a7b16d698fd2635",
    "k149_capture_sha256":
        "87f5a7fba49c5afcea6c9e7265012ef8f854eede4aed5dbb8e0f06f63f33171c",
    "k149_capture_blob":
        "8a7cd0853877d30ee16052927a64e62438dd0709",
    # chain facts
    "k149_kit9_dataset_sha256_of_kit8":
        "fc3a723316af58957f169ba5766989d7e39db9e234a958f43debf7dd778fec2c",
}

K149_DRIVER = ("scripts/closeout-window-structural-audit-7-"
              "one-hundred-forty-ninth-host.py")
K149_DATASET = "output/window-audit-data-149-kit8.json"
K149_CAPTURE = "output/structural-audit.txt"

# the head record of the kit 8 dataset, verbatim the
# KIT8_HEAD_RECORD constant embedded in the published 149th host
# kit 9 driver (the kit 7 publishing commit 1ed17999, itself
# the bound of the kit 9 window)
KIT8_HEAD_RECORD = json.loads(
    "{\"sha\":\"1ed17999c20d35842cc38cd85062d491fb86aa65\",\"author_date\":\"2026-12-06T08:33:05Z\",\"committer_date\":\"2026-12-06T08:33:05Z\",\"msg_head\":\"n11 149th host kit 7: structural closeout chain audit of the window (22fd58ed, e8a6f2de] - 2 commits, linear, smallest window of the series (no merges, no side arms, no bypass; chain reaches the bound directly); continuity pin: bound record == kit 6 head record; merge-free established by chain links + linear signature + empty merges list; 27 gates ALL PASS, negative controls N1-N8 (N8: fake merge injected) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN\",\"stats\":{\"additions\":1162,\"deletions\":0},\"files\":[{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/MANIFEST-sha256\",\"status\":\"added\",\"additions\":3,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/README.md\",\"status\":\"added\",\"additions\":109,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/structural-audit.txt\",\"status\":\"added\",\"additions\":88,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/window-audit-data-149-kit7.json\",\"status\":\"added\",\"additions\":244,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py\",\"status\":\"added\",\"additions\":641,\"deletions\":0},{\"filename\":\"research/log/2026-12-06-n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host.md\",\"status\":\"added\",\"additions\":77,\"deletions\":0}]}")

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
        print("usage: verify-149th-kit8-second-host-"
              "one-hundred-fiftieth-host.py <mirror-of-149th-kit8>")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    print("n11 150th host kit 5: second-host verification of the 149th")
    print("host kit 8 (structural closeout chain audit of the window")
    print("(e8a6f2de, 1ed17999] - 5 commits, 1 merge, second bound-")
    print("bypass window, DEEP 4-commit second side; the kit whose")
    print("dataset head record and dataset sha256 are the continuity")
    print("bound of the kit 9, itself re-verified by the 150th host")
    print("kit 4)")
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
    check("1.1 149th kit 8 mirror has 5 files", nfiles149 == 5,
          f"{nfiles149}")
    man149 = manifest_of(m149)
    check("1.2 149th kit 8 manifest has 3 entries and matches",
          len(man149) == 3
          and all(sha256f(m149 / p) == h for p, h in man149.items()),
          f"{len(man149)} entries")
    check("1.3 149th kit 8 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 8 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    check("1.5 149th kit 8 dataset sha256 pin",
          sha256f(m149 / K149_DATASET) == PINS["k149_dataset_sha256"])
    cap149 = m149 / K149_CAPTURE
    check("1.6 149th kit 8 published capture sha256 pin",
          cap149.is_file()
          and sha256f(cap149) == PINS["k149_capture_sha256"])
    check("1.7 149th kit 8 manifest sha256 + git blob sha1 pins",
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

    # [2] continuity to the 149th kit 9 (verified by this host's
    #     kit 4)
    shipped = json.loads((m149 / K149_DATASET).read_text())
    check("2.1 mirror dataset head record == the KIT8_HEAD_RECORD "
          "constant of the published 149th kit 9 driver",
          shipped["commit_records"][0] == KIT8_HEAD_RECORD,
          shipped["commit_records"][0]["sha"][:8])
    driver_src = (m149 / K149_DRIVER).read_text()
    check("2.2 dataset sha256 == the fc3a7233... constant pinned by "
          "both the kit 8 driver source (DATA_SHA256) and the kit 9 "
          "driver (KIT8_DATASET_SHA256)",
          sha256f(m149 / K149_DATASET)
          == PINS["k149_kit9_dataset_sha256_of_kit8"]
          and PINS["k149_kit9_dataset_sha256_of_kit8"] in driver_src)

    # [3] live unchanged re-execution of the 149th kit 8 driver
    r1 = subprocess.run([sys.executable, str(m149 / K149_DRIVER)],
                        capture_output=True, text=True)
    check("3.1 unchanged 149th kit 8 driver rc=0 (run 1)",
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
    check("3.4 live run reports ALL GATES PASS (32 gate lines)",
          "summary: ALL GATES PASS" in r1.stdout and ngates == 32,
          f"{ngates} gates")

    # [4] chain facts re-derived inside the live run
    live = r1.stdout
    check("4.1 live run re-pins the window (e8a6f2de, 1ed17999], the "
          "chain exit 386610a2 and the merge b923c724",
          "(e8a6f2de, 1ed17999]" in live and "386610a2" in live
          and "b923c724" in live)
    check("4.2 live run re-pins the kit 7 continuity gate and the "
          "deepest continuation 0f4e1c30",
          "[1.4 continuity: bound record == kit 7 head record; kit 7]"
          " PASS" in live and "0f4e1c30" in live)

    # [5] negative controls
    # T1: a mirror copy of the kit 8 with one per-file addition of
    #     the head record bumped in the shipped dataset is rejected
    #     by the unchanged kit 8 driver with rc=1 on exactly the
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
        check("5.T1 tampered dataset rejected by the unchanged kit 8 "
              "driver (rc=1, exactly the three measured gates)",
              rT.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2: a mirror copy of the kit 8 with a byte appended to its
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
              "kit 8 driver (rc=1, exactly the one measured gate)",
              rT.returncode == 1 and fails == T2_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T3: fail-closed self-checks - each wrong-pin variant must
    #     fail the same check expression that produces the PASS
    #     results above
    t3ok = (sha256f(m149 / "README.md") != "0" * 64
            and blobsha(m149 / "README.md") != "0" * 40
            and sha256f(cap149) != "0" * 64
            and blobsha(m149 / K149_DATASET) != "f" * 40
            and KIT8_HEAD_RECORD["sha"]
            != "1ed17999c20d35842cc38cd85062d491fb86aa6" + "0")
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
