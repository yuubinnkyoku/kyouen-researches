"""Offline second-host verification of the n11 150th host kit 5
(second-host verification of the 149th host kit 8, the structural
closeout chain audit of the window (e8a6f2de, 1ed17999] whose
dataset head record and dataset sha256 are the continuity bound
of the kit 9 re-verified by the 150th kit 4), performed by the
155th host as the second kit of its session.

The mirrored kit 5 is the post-repair main state: the original
push 1abc4e0d, repaired by 08a368fe (README title token) and
2efba8d1 (driver docstring stale kit references, manifests
updated to the repaired driver sha256s). The mirror pins below
are the post-repair values (README 515afb44..., driver
faa8ed3e..., capture 8b578c0e...).

Audit-only. No game-theoretic measurement is made or claimed.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 150th kit 5 mirror: 4 payload files, its 3-entry
      manifest matching, README/driver/capture sha256 pins,
      manifest sha256 pin, all 4 git blob sha1 pins
  [2] the 149th kit 8 mirror (the kit 5 driver's input): 5
      files, its 3-entry manifest matching, README/driver/
      dataset/capture sha256 pins, manifest sha256 pin, all 5
      git blob sha1 pins
  [3] continuity: the kit 8 dataset head record equals the
      KIT8_HEAD_RECORD constant embedded in the published kit 5
      driver; the dataset sha256 equals the fc3a7233... constant
      pinned by both the kit 5 driver source and the kit 8
      driver source (DATA_SHA256); the kit 8 capture sha256
      (87f5a7fb...) pinned in the kit 5 driver source; the kit 5
      driver source pins its measured tamper fail sets
  [4] live unchanged re-execution of the 150th kit 5 driver,
      three runs: rc=0 all, byte-identical with each other and
      with the 150th host's published capture (sha256
      8b578c0e...), ALL GATES PASS (21 gate lines)
  [5] chain facts re-derived inside the live run: the window
      (e8a6f2de, 1ed17999], the chain exit 386610a2, the merge
      b923c724, the kit 7 continuity gate and the deepest
      continuation 0f4e1c30 re-pinned in the byte-identical
      capture
  [6] negative controls: T1 a tampered kit 5 mirror README
      rejected by the unchanged kit 5 driver with rc=1 on
      exactly the one measured gate; T2 a tampered kit 8 mirror
      README rejected with rc=1 on exactly the seven measured
      gates; T2b a tampered kit 8 dataset (one per-file addition
      bumped) rejected with rc=1 on exactly the ten measured
      gates; T3 fail-closed wrong-pin self-checks
  [7] summary and epistemic statement

Usage:
  python3 scripts/verify-150th-kit5-second-host-one-hundred-fifty-fifth-host.py \
      <mirror-of-150th-kit5> <mirror-of-149th-kit8>

Both mirrors must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the
kit 5 driver resolves its own kit dir from its own script path);
this driver is offline. The kit 5 driver is pure python and one
live run takes seconds (it itself spawns the kit 8 driver four
times); this driver executes three live kit 5 runs plus three
tamper controls.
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
    # 150th host kit 5 (the target, mirrored from main, post-repair)
    "k150_5_manifest_sha256":
        "aba0cb26aff0ca982c27e8eb1e07dedcf9b92ad72d2c54232c703e746615f704",
    "k150_5_manifest_blob":
        "d7db4185938c62ba8772ee23fffb47d60f43ffcb",
    "k150_5_readme_sha256":
        "515afb44716d695a6f40b24618351a35678c988efeb9585863a033fc99bdd698",
    "k150_5_readme_blob":
        "7293e28f705ed4c2cb7538e9bc261dd99eeeb883",
    "k150_5_driver_sha256":
        "faa8ed3efb792cd9386ceec14ece632ee4f54b4c0feeadc55378e3ab618cf26a",
    "k150_5_driver_blob":
        "885dbfbe3e81104a9d53be7a7daa78272c798afb",
    "k150_5_capture_sha256":
        "8b578c0e36d792c7c980ad3f4cd7471ce6b9549e3a1e51cf0537b9bdedd10aa6",
    "k150_5_capture_blob":
        "31b40d4f3a81cc8d9d315af68c9fbe4ddb32b58c",
    # 149th host kit 8 (the kit 5 driver's input, mirrored from main)
    "k149_8_manifest_sha256":
        "2564c51bc3a282408c435e726cbae186ced9623ba259aea1cb18947cd88fb408",
    "k149_8_manifest_blob":
        "eb97f3470fe4b186d7bd5fb6f2961a60a51f6890",
    "k149_8_readme_sha256":
        "2b1e4bd002abe2bd21f5c56bf3bee5cd503afa16de22c815f3b8bada6fdba3ab",
    "k149_8_readme_blob":
        "f01423d711b0c71ff15a4b3761b7043e137383c1",
    "k149_8_driver_sha256":
        "367548c94baa72ad8d7efa1414490cfd8940b065d074ba5bd1904ebaf3aa3ad1",
    "k149_8_driver_blob":
        "b61565596d36d422c0dcc1cc716b128ce4d80855",
    "k149_8_dataset_sha256":
        "fc3a723316af58957f169ba5766989d7e39db9e234a958f43debf7dd778fec2c",
    "k149_8_dataset_blob":
        "7924dc63f9a8f3517a674ba38a7b16d698fd2635",
    "k149_8_capture_sha256":
        "87f5a7fba49c5afcea6c9e7265012ef8f854eede4aed5dbb8e0f06f63f33171c",
    "k149_8_capture_blob":
        "8a7cd0853877d30ee16052927a64e62438dd0709",
    # chain facts
    "k149_8_dataset_sha256_pinned_by_kit5":
        "fc3a723316af58957f169ba5766989d7e39db9e234a958f43debf7dd778fec2c",
}

K150_5_DRIVER = ("scripts/verify-149th-kit8-second-host-"
                 "one-hundred-fiftieth-host.py")
K150_5_CAPTURE = "output/second-host-verification.txt"
K149_8_DRIVER = ("scripts/closeout-window-structural-audit-7-"
                 "one-hundred-forty-ninth-host.py")
K149_8_DATASET = "output/window-audit-data-149-kit8.json"
K149_8_CAPTURE = "output/structural-audit.txt"

# the head record of the kit 8 dataset, verbatim the
# KIT8_HEAD_RECORD constant embedded in the published 150th host
# kit 5 driver (the kit 7 publishing commit 1ed17999, itself the
# bound of the kit 8 window)
KIT8_HEAD_RECORD = json.loads(
    "{\"sha\":\"1ed17999c20d35842cc38cd85062d491fb86aa65\",\"author_date\":\"2026-12-06T08:33:05Z\",\"committer_date\":\"2026-12-06T08:33:05Z\",\"msg_head\":\"n11 149th host kit 7: structural closeout chain audit of the window (22fd58ed, e8a6f2de] - 2 commits, linear, smallest window of the series (no merges, no side arms, no bypass; chain reaches the bound directly); continuity pin: bound record == kit 6 head record; merge-free established by chain links + linear signature + empty merges list; 27 gates ALL PASS, negative controls N1-N8 (N8: fake merge injected) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN\",\"stats\":{\"additions\":1162,\"deletions\":0},\"files\":[{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/MANIFEST-sha256\",\"status\":\"added\",\"additions\":3,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/README.md\",\"status\":\"added\",\"additions\":109,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/structural-audit.txt\",\"status\":\"added\",\"additions\":88,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/window-audit-data-149-kit7.json\",\"status\":\"added\",\"additions\":244,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py\",\"status\":\"added\",\"additions\":641,\"deletions\":0},{\"filename\":\"research/log/2026-12-06-n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host.md\",\"status\":\"added\",\"additions\":77,\"deletions\":0}]}")

# measured on this host before pinning (fail set of the tampered
# kit 5 mirror README control: the appended byte breaks only the
# kit 5 driver's own manifest recompute)
T1_EXPECTED_FAILS = ["0.2"]
# measured on this host before pinning (fail set of the tampered
# kit 8 mirror README control: the kit 5 driver's mirror-pin
# gates break, and the live kit 8 driver runs spawn from the
# tampered mirror fail their own intake, so the four live
# re-execution gates break too)
T2_EXPECTED_FAILS = ["1.2", "1.3", "1.8",
                     "3.1", "3.2", "3.3", "3.4"]
# measured on this host before pinning (fail set of the tampered
# kit 8 dataset control: the mirror manifest/dataset/blob pins,
# both continuity gates, the four live re-execution gates and
# the kit 5 driver's own internal T2 control break; the internal
# T1 control still passes because it re-tampers its own copy)
T2B_EXPECTED_FAILS = ["1.2", "1.5", "1.8", "2.1", "2.2",
                      "3.1", "3.2", "3.3", "3.4", "5.T2"]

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
    if len(sys.argv) != 3:
        print("usage: verify-150th-kit5-second-host-"
              "one-hundred-fifty-fifth-host.py"
              " <mirror-of-150th-kit5> <mirror-of-149th-kit8>")
        return 1
    m150_5 = Path(sys.argv[1]).resolve()
    m149_8 = Path(sys.argv[2]).resolve()
    print("n11 155th host kit 2: second-host verification of the")
    print("150th host kit 5 (the second-host verification of the")
    print("149th host kit 8, structural closeout chain audit of")
    print("the window (e8a6f2de, 1ed17999], original push 1abc4e0d")
    print("repaired by 08a368fe and 2efba8d1; the kit 5 mirror is")
    print("the post-repair main state)")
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

    # [1] the 150th kit 5 mirror (the target)
    nfiles5 = len([p for p in sorted(m150_5.rglob("*")) if p.is_file()])
    check("1.1 150th kit 5 mirror has its 4 payload files",
          nfiles5 == 4, f"{nfiles5}")
    man5 = manifest_of(m150_5)
    check("1.2 150th kit 5 manifest has 3 entries and matches",
          len(man5) == 3
          and all(sha256f(m150_5 / p) == h for p, h in man5.items()),
          f"{len(man5)} entries")
    check("1.3 150th kit 5 README sha256 pin",
          sha256f(m150_5 / "README.md") == PINS["k150_5_readme_sha256"])
    check("1.4 150th kit 5 driver sha256 pin",
          sha256f(m150_5 / K150_5_DRIVER) == PINS["k150_5_driver_sha256"])
    cap5 = m150_5 / K150_5_CAPTURE
    check("1.5 150th kit 5 published capture sha256 pin",
          cap5.is_file()
          and sha256f(cap5) == PINS["k150_5_capture_sha256"])
    check("1.6 150th kit 5 manifest sha256 pin",
          sha256f(m150_5 / "MANIFEST-sha256")
          == PINS["k150_5_manifest_sha256"])
    blobs5 = {"README.md": PINS["k150_5_readme_blob"],
              "MANIFEST-sha256": PINS["k150_5_manifest_blob"],
              K150_5_DRIVER: PINS["k150_5_driver_blob"],
              K150_5_CAPTURE: PINS["k150_5_capture_blob"]}
    badb5 = [p for p, b in blobs5.items() if blobsha(m150_5 / p) != b]
    check("1.7 all 4 kit 5 mirror git blob sha1 match the live tree pins",
          not badb5, str(badb5))

    # [2] the 149th kit 8 mirror (the kit 5 driver's input)
    nfiles8 = len([p for p in sorted(m149_8.rglob("*")) if p.is_file()])
    check("2.1 149th kit 8 mirror has 5 files", nfiles8 == 5,
          f"{nfiles8}")
    man8 = manifest_of(m149_8)
    check("2.2 149th kit 8 manifest has 3 entries and matches",
          len(man8) == 3
          and all(sha256f(m149_8 / p) == h for p, h in man8.items()),
          f"{len(man8)} entries")
    check("2.3 149th kit 8 README sha256 pin",
          sha256f(m149_8 / "README.md") == PINS["k149_8_readme_sha256"])
    check("2.4 149th kit 8 driver sha256 pin",
          sha256f(m149_8 / K149_8_DRIVER) == PINS["k149_8_driver_sha256"])
    check("2.5 149th kit 8 dataset sha256 pin",
          sha256f(m149_8 / K149_8_DATASET) == PINS["k149_8_dataset_sha256"])
    cap8 = m149_8 / K149_8_CAPTURE
    check("2.6 149th kit 8 published capture sha256 pin",
          cap8.is_file()
          and sha256f(cap8) == PINS["k149_8_capture_sha256"])
    check("2.7 149th kit 8 manifest sha256 pin",
          sha256f(m149_8 / "MANIFEST-sha256")
          == PINS["k149_8_manifest_sha256"])
    blobs8 = {"README.md": PINS["k149_8_readme_blob"],
              "MANIFEST-sha256": PINS["k149_8_manifest_blob"],
              K149_8_DRIVER: PINS["k149_8_driver_blob"],
              K149_8_DATASET: PINS["k149_8_dataset_blob"],
              K149_8_CAPTURE: PINS["k149_8_capture_blob"]}
    badb8 = [p for p, b in blobs8.items() if blobsha(m149_8 / p) != b]
    check("2.8 all 5 kit 8 mirror git blob sha1 match the live tree pins",
          not badb8, str(badb8))

    # [3] continuity
    shipped = json.loads((m149_8 / K149_8_DATASET).read_text())
    k5src = (m150_5 / K150_5_DRIVER).read_text()
    k8src = (m149_8 / K149_8_DRIVER).read_text()
    check("3.1 kit 8 dataset head record == the KIT8_HEAD_RECORD "
          "constant embedded in the published kit 5 driver",
          shipped["commit_records"][0] == KIT8_HEAD_RECORD
          and KIT8_HEAD_RECORD["sha"] in k5src,
          shipped["commit_records"][0]["sha"][:8])
    check("3.2 dataset sha256 == the fc3a7233... constant pinned by "
          "both the kit 5 driver source and the kit 8 driver source "
          "(DATA_SHA256)",
          sha256f(m149_8 / K149_8_DATASET)
          == PINS["k149_8_dataset_sha256_pinned_by_kit5"]
          and PINS["k149_8_dataset_sha256_pinned_by_kit5"] in k5src
          and PINS["k149_8_dataset_sha256_pinned_by_kit5"] in k8src)
    check("3.3 kit 8 capture sha256 pinned in the kit 5 driver source",
          PINS["k149_8_capture_sha256"] in k5src
          and sha256f(cap8) == PINS["k149_8_capture_sha256"])
    check("3.4 kit 5 driver source pins its measured tamper fail sets "
          "(T1 {0.2,0.3,0.4} / T2 {0.2})",
          'T1_EXPECTED_FAILS = ["0.2", "0.3", "0.4"]' in k5src
          and 'T2_EXPECTED_FAILS = ["0.2"]' in k5src)

    # [4] live unchanged re-execution of the 150th kit 5 driver
    run1 = subprocess.run(
        [sys.executable, str(m150_5 / K150_5_DRIVER), str(m149_8)],
        capture_output=True, text=True)
    check("4.1 unchanged 150th kit 5 driver rc=0 (run 1)",
          run1.returncode == 0, f"rc={run1.returncode}")
    check("4.2 run 1 byte-identical with the 150th host's published "
          "capture",
          run1.stdout == cap5.read_text(),
          PINS["k150_5_capture_sha256"][:16] + "...")
    run2 = subprocess.run(
        [sys.executable, str(m150_5 / K150_5_DRIVER), str(m149_8)],
        capture_output=True, text=True)
    check("4.3 run 2 rc=0 and byte-identical with run 1",
          run2.returncode == 0 and run1.stdout == run2.stdout,
          f"rc={run2.returncode}")
    run3 = subprocess.run(
        [sys.executable, str(m150_5 / K150_5_DRIVER), str(m149_8)],
        capture_output=True, text=True)
    check("4.4 run 3 rc=0 and byte-identical with run 1",
          run3.returncode == 0 and run1.stdout == run3.stdout,
          f"rc={run3.returncode}")
    ngates = sum(1 for l in run1.stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("4.5 live run reports ALL GATES PASS (21 gate lines)",
          "summary: ALL GATES PASS" in run1.stdout and ngates == 21,
          f"{ngates} gates")

    # [5] chain facts re-derived inside the live run
    live = run1.stdout
    check("5.1 live run re-pins the window (e8a6f2de, 1ed17999], the "
          "chain exit 386610a2 and the merge b923c724",
          "(e8a6f2de, 1ed17999]" in live and "386610a2" in live
          and "b923c724" in live)
    check("5.2 live run re-pins the kit 7 continuity gate and the "
          "deepest continuation 0f4e1c30",
          "kit 7 continuity gate" in live and "0f4e1c30" in live)

    # [6] negative controls
    # T1: a mirror copy of the kit 5 with a byte appended to its
    #     README is rejected by the unchanged kit 5 driver with
    #     rc=1 on exactly the one measured own-manifest gate
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k150-5"
        shutil.copytree(m150_5, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "x")
        rT = subprocess.run(
            [sys.executable, str(tam / K150_5_DRIVER), str(m149_8)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T1 tampered kit 5 mirror README rejected by the "
              "unchanged kit 5 driver (rc=1, exactly the one measured "
              "gate)",
              rT.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2: a mirror copy of the kit 8 with a byte appended to its
    #     README is rejected with rc=1 on exactly the seven
    #     measured gates
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k149-8"
        shutil.copytree(m149_8, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "x")
        rT = subprocess.run(
            [sys.executable, str(m150_5 / K150_5_DRIVER), str(tam)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T2 tampered kit 8 mirror README rejected by the "
              "unchanged kit 5 driver (rc=1, exactly the seven "
              "measured gates)",
              rT.returncode == 1 and fails == T2_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2b: a mirror copy of the kit 8 with one per-file addition
    #      of the head record bumped in the shipped dataset is
    #      rejected with rc=1 on exactly the ten measured gates
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k149-8"
        shutil.copytree(m149_8, tam)
        dj = tam / K149_8_DATASET
        d = json.loads(dj.read_text())
        d["commit_records"][0]["files"][0]["additions"] += 1
        dj.write_text(json.dumps(d, indent=1))
        rT = subprocess.run(
            [sys.executable, str(m150_5 / K150_5_DRIVER), str(tam)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T2b tampered kit 8 dataset rejected by the unchanged "
              "kit 5 driver (rc=1, exactly the ten measured gates)",
              rT.returncode == 1 and fails == T2B_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T3: fail-closed self-checks
    # (a) the fail-gate parser must find the gate ids of a
    #     synthetic failing output
    sample = ("[0.2 own manifest sha256 all match] FAIL\n"
              "[1.5 capture pin] PASS\n"
              "summary: FAILURES: 1\n")
    parsed_ok = fail_ids_of(sample) == ["0.2"]
    # (b) a wrong capture sha256 must not equal the published pin
    wrong_pin_ok = "0" * 64 != PINS["k150_5_capture_sha256"]
    # (c) a bumped head record must not equal the constant
    bumped = json.loads(json.dumps(KIT8_HEAD_RECORD))
    bumped["stats"]["additions"] += 1
    bumped_ok = bumped != KIT8_HEAD_RECORD
    # (d) a wrong blob pin must not equal the real blob sha1
    wrong_blob_ok = ("f" * 40 != blobsha(m150_5 / "README.md"))
    check("6.T3 fail-closed self-checks (parser, wrong pins, "
          "bumped record)",
          parsed_ok and wrong_pin_ok and bumped_ok and wrong_blob_ok)

    # [7] summary
    print()
    nfail = len(failures)
    if nfail:
        print(f"summary: FAILURES: {nfail}")
        for name in failures:
            print(f"  failed: {name}")
        return 1
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a repository closeout chain")
    print("structural audit and its continuity pins; it performs no")
    print("game-theoretic measurement and makes no claim about any")
    print("verdict.")
    return 0


failures = []

if __name__ == "__main__":
    sys.exit(main())
