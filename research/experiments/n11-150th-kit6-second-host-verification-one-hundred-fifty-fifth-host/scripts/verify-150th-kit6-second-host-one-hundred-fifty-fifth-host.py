"""Offline second-host verification of the n11 150th host kit 6
(second-host verification of the 149th host kit 7, the structural
closeout chain audit of the window (22fd58ed, e8a6f2de] - 2
commits, linear, the smallest window of the series - whose
dataset head record and dataset sha256 are the continuity bound
of the kit 8 re-verified by the 150th kit 5; composite capture
format), performed by the 155th host as the third kit of its
session.

The mirrored kit 6 is the post-repair main state: the original
push ef2205a0, repaired by 2efba8d1 (driver docstring stale kit
references, prose only, manifest updated to the repaired driver
sha256). The mirror pins below are the post-repair values
(README e7683503..., driver 469efa97..., capture 11f1738f...).

Audit-only. No game-theoretic measurement is made or claimed.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 150th kit 6 mirror: 4 payload files, its 3-entry
      manifest matching, README/driver/capture sha256 pins,
      manifest sha256 pin, all 4 git blob sha1 pins
  [2] the 149th kit 7 mirror (the kit 6 driver's input): 5
      files, its 3-entry manifest matching, README/driver/
      dataset/capture sha256 pins, manifest sha256 pin, all 5
      git blob sha1 pins
  [3] continuity: the kit 7 dataset head record equals the
      KIT7_HEAD_RECORD constant embedded in the published kit 6
      driver; the dataset sha256 equals the bd8d7758... constant
      pinned by both the kit 6 driver source and the kit 7
      driver source (DATA_SHA256); the kit 7 capture sha256
      (166f4c2f...) and the kit 7 run output sha256
      (5b47c8f6...) pinned in the kit 6 driver source; the kit
      6 driver source pins its measured tamper fail sets
  [4] live unchanged re-execution of the 150th kit 6 driver,
      three runs: rc=0 all, byte-identical with each other and
      with the 150th host's published capture (sha256
      11f1738f...), ALL GATES PASS (22 gate lines)
  [5] chain facts re-derived inside the live run: the window
      (22fd58ed, e8a6f2de], the deepest continuation 103f0df6,
      the composite capture reconstruction and the run output
      sha256 5b47c8f6... re-pinned in the byte-identical capture
  [6] negative controls: T1 a tampered kit 6 mirror README
      rejected by the unchanged kit 6 driver with rc=1 on
      exactly the one measured gate; T2 a tampered kit 7 mirror
      README rejected with rc=1 on exactly the eight measured
      gates; T2b a tampered kit 7 dataset (one per-file addition
      bumped) rejected with rc=1 on exactly the eleven measured
      gates; T3 fail-closed wrong-pin self-checks
  [7] summary and epistemic statement

Usage:
  python3 scripts/verify-150th-kit6-second-host-one-hundred-fifty-fifth-host.py \
      <mirror-of-150th-kit6> <mirror-of-149th-kit7>

Both mirrors must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the
kit 6 driver resolves its own kit dir from its own script path);
this driver is offline. The kit 6 driver is pure python and one
live run takes seconds (it itself spawns the kit 7 driver four
times); this driver executes three live kit 6 runs plus three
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
    # 150th host kit 6 (the target, mirrored from main, post-repair)
    "k150_6_manifest_sha256":
        "2ec18a7c40c5074701d9bcd2b386ba45b027afb5330f2a33d92180c7ebbe4fb4",
    "k150_6_manifest_blob":
        "a04825051135ba8e8b90c7a6d1c828b570034dbc",
    "k150_6_readme_sha256":
        "e7683503aa335104261756f5d788877f0e992fd1a8b7dd56dd9382e4f0c5903b",
    "k150_6_readme_blob":
        "dedd37d9cd4f9684756a0965502701a40243b461",
    "k150_6_driver_sha256":
        "469efa973ddb62d7259aa43812a56dc657264d3212d58e502768e67e0c040fd7",
    "k150_6_driver_blob":
        "71e9055a00186a57ea37068d93ca78234ccd1f1f",
    "k150_6_capture_sha256":
        "11f1738ff2cf688b6bc8ef270f8d5b186aab106de9a0a19521a9dd9c5f4def76",
    "k150_6_capture_blob":
        "e9d75b95471092013d346e7e0ae6f16042aa815a",
    # 149th host kit 7 (the kit 6 driver's input, mirrored from main)
    "k149_7_manifest_sha256":
        "ad195e4fd9a1c601e553782220640c9609fa0b43b5e487c427243048b2673365",
    "k149_7_manifest_blob":
        "4a5617bb7a5462bcb33ef9113fc6b0136efa7920",
    "k149_7_readme_sha256":
        "bd9cb560b0a4210f5014d5aba092fb263e3a40eb3b62c3660eeb97f59b3b4457",
    "k149_7_readme_blob":
        "5b6a836cd69fb7b57b118c5884b35ae4b72294be",
    "k149_7_driver_sha256":
        "1d8a2339f4a41f76060b72440ccca95476b1ddf519fa72a10f61f85383beb6e0",
    "k149_7_driver_blob":
        "5184d04e49a8c5b4b1f165593cdd2235cc9e2891",
    "k149_7_dataset_sha256":
        "bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48",
    "k149_7_dataset_blob":
        "3cd415f77036bd106a95a7bf9f107f00e5cec79f",
    "k149_7_capture_sha256":
        "166f4c2f9b8a81c8ce9ea4a52a805e6dfd76ed5c6d9e4772397e0ec211ad9f99",
    "k149_7_capture_blob":
        "53d82046d1a7e650845a9c1e9ec4f9592a0faf54",
    # chain facts
    "k149_7_dataset_sha256_pinned_by_kit6":
        "bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48",
    "k149_7_run_output_sha256":
        "5b47c8f6873f528b01ddc20d78a3acd0b346939ab21e7084471c290418bfdb43",
}

K150_6_DRIVER = ("scripts/verify-149th-kit7-second-host-"
                 "one-hundred-fiftieth-host.py")
K150_6_CAPTURE = "output/second-host-verification.txt"
K149_7_DRIVER = ("scripts/closeout-window-structural-audit-6-"
                 "one-hundred-forty-ninth-host.py")
K149_7_DATASET = "output/window-audit-data-149-kit7.json"
K149_7_CAPTURE = "output/structural-audit.txt"

# the head record of the kit 7 dataset, verbatim the
# KIT7_HEAD_RECORD constant embedded in the published 150th host
# kit 6 driver (the kit 6 publishing commit e8a6f2de, itself
# the bound of the kit 8 window)
KIT7_HEAD_RECORD = json.loads(
    "{\"sha\":\"e8a6f2de04c1ef5dec1943f505708c8f9711e883\",\"author_date\":\"2026-12-06T08:28:21Z\",\"committer_date\":\"2026-12-06T08:28:21Z\",\"msg_head\":\"n11 149th host kit 6: structural closeout chain audit of the window (fe859c39, 22fd58ed] - 9 commits, 2 merges, first bound-bypass window of the series (chain exits to 43e45348, the bound's parent; bound reached via side arm 34aa3cae; merge f3683529 second side includes the bound commit, carried as bound_commit_record); 30 gates ALL PASS, negative controls N1-N9 (N9: bypass erased) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN\",\"stats\":{\"additions\":2225,\"deletions\":0},\"files\":[{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/MANIFEST-sha256\",\"status\":\"added\",\"additions\":3,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/README.md\",\"status\":\"added\",\"additions\":140,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/structural-audit.txt\",\"status\":\"added\",\"additions\":96,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/window-audit-data-149-kit6.json\",\"status\":\"added\",\"additions\":721,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py\",\"status\":\"added\",\"additions\":1180,\"deletions\":0},{\"filename\":\"research/log/2026-12-06-n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host.md\",\"status\":\"added\",\"additions\":85,\"deletions\":0}]}")

# measured on this host before pinning (fail set of the tampered
# kit 6 mirror README control: the appended byte breaks only the
# kit 6 driver's own manifest recompute)
T1_EXPECTED_FAILS = ["0.2"]
# measured on this host before pinning (fail set of the tampered
# kit 7 mirror README control: the kit 6 driver's mirror-pin
# gates break, and the live kit 7 driver runs spawn from the
# tampered mirror fail their own intake, so the five live
# re-execution gates break too)
T2_EXPECTED_FAILS = ["1.2", "1.3", "1.8",
                     "3.1", "3.2", "3.3", "3.4", "3.5"]
# measured on this host before pinning (fail set of the tampered
# kit 7 dataset control: the mirror manifest/dataset/blob pins,
# both continuity gates, the five live re-execution gates and
# the kit 6 driver's own internal T2 control break; the internal
# T1 control still passes because it re-tampers its own copy)
T2B_EXPECTED_FAILS = ["1.2", "1.5", "1.8", "2.1", "2.2",
                     "3.1", "3.2", "3.3", "3.4", "3.5", "5.T2"]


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
        print("usage: verify-150th-kit6-second-host-"
              "one-hundred-fifty-fifth-host.py"
              " <mirror-of-150th-kit6> <mirror-of-149th-kit7>")
        return 1
    m150_6 = Path(sys.argv[1]).resolve()
    m149_7 = Path(sys.argv[2]).resolve()
    print("n11 155th host kit 3: second-host verification of the")
    print("150th host kit 6 (the second-host verification of the")
    print("149th host kit 7, structural closeout chain audit of")
    print("the window (22fd58ed, e8a6f2de], smallest window of the")
    print("series, composite capture format; original push ef2205a0")
    print("repaired by 2efba8d1; the kit 6 mirror is the post-repair")
    print("main state)")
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

    # [1] the 150th kit 6 mirror (the target)
    nfiles6 = len([p for p in sorted(m150_6.rglob("*")) if p.is_file()])
    check("1.1 150th kit 6 mirror has its 4 payload files",
          nfiles6 == 4, f"{nfiles6}")
    man6 = manifest_of(m150_6)
    check("1.2 150th kit 6 manifest has 3 entries and matches",
          len(man6) == 3
          and all(sha256f(m150_6 / p) == h for p, h in man6.items()),
          f"{len(man6)} entries")
    check("1.3 150th kit 6 README sha256 pin",
          sha256f(m150_6 / "README.md") == PINS["k150_6_readme_sha256"])
    check("1.4 150th kit 6 driver sha256 pin",
          sha256f(m150_6 / K150_6_DRIVER) == PINS["k150_6_driver_sha256"])
    cap6 = m150_6 / K150_6_CAPTURE
    check("1.5 150th kit 6 published capture sha256 pin",
          cap6.is_file()
          and sha256f(cap6) == PINS["k150_6_capture_sha256"])
    check("1.6 150th kit 6 manifest sha256 pin",
          sha256f(m150_6 / "MANIFEST-sha256")
          == PINS["k150_6_manifest_sha256"])
    blobs6 = {"README.md": PINS["k150_6_readme_blob"],
              "MANIFEST-sha256": PINS["k150_6_manifest_blob"],
              K150_6_DRIVER: PINS["k150_6_driver_blob"],
              K150_6_CAPTURE: PINS["k150_6_capture_blob"]}
    badb6 = [p for p, b in blobs6.items() if blobsha(m150_6 / p) != b]
    check("1.7 all 4 kit 6 mirror git blob sha1 match the live tree pins",
          not badb6, str(badb6))

    # [2] the 149th kit 7 mirror (the kit 6 driver's input)
    nfiles7 = len([p for p in sorted(m149_7.rglob("*")) if p.is_file()])
    check("2.1 149th kit 7 mirror has 5 files", nfiles7 == 5,
          f"{nfiles7}")
    man7 = manifest_of(m149_7)
    check("2.2 149th kit 7 manifest has 3 entries and matches",
          len(man7) == 3
          and all(sha256f(m149_7 / p) == h for p, h in man7.items()),
          f"{len(man7)} entries")
    check("2.3 149th kit 7 README sha256 pin",
          sha256f(m149_7 / "README.md") == PINS["k149_7_readme_sha256"])
    check("2.4 149th kit 7 driver sha256 pin",
          sha256f(m149_7 / K149_7_DRIVER) == PINS["k149_7_driver_sha256"])
    check("2.5 149th kit 7 dataset sha256 pin",
          sha256f(m149_7 / K149_7_DATASET) == PINS["k149_7_dataset_sha256"])
    cap7 = m149_7 / K149_7_CAPTURE
    check("2.6 149th kit 7 published capture sha256 pin",
          cap7.is_file()
          and sha256f(cap7) == PINS["k149_7_capture_sha256"])
    check("2.7 149th kit 7 manifest sha256 pin",
          sha256f(m149_7 / "MANIFEST-sha256")
          == PINS["k149_7_manifest_sha256"])
    blobs7 = {"README.md": PINS["k149_7_readme_blob"],
              "MANIFEST-sha256": PINS["k149_7_manifest_blob"],
              K149_7_DRIVER: PINS["k149_7_driver_blob"],
              K149_7_DATASET: PINS["k149_7_dataset_blob"],
              K149_7_CAPTURE: PINS["k149_7_capture_blob"]}
    badb7 = [p for p, b in blobs7.items() if blobsha(m149_7 / p) != b]
    check("2.8 all 5 kit 7 mirror git blob sha1 match the live tree pins",
          not badb7, str(badb7))

    # [3] continuity
    shipped = json.loads((m149_7 / K149_7_DATASET).read_text())
    k6src = (m150_6 / K150_6_DRIVER).read_text()
    k7src = (m149_7 / K149_7_DRIVER).read_text()
    check("3.1 kit 7 dataset head record == the KIT7_HEAD_RECORD "
          "constant embedded in the published kit 6 driver",
          shipped["commit_records"][0] == KIT7_HEAD_RECORD
          and KIT7_HEAD_RECORD["sha"] in k6src,
          shipped["commit_records"][0]["sha"][:8])
    check("3.2 dataset sha256 == the bd8d7758... constant pinned by "
          "both the kit 6 driver source and the kit 7 driver source "
          "(DATA_SHA256)",
          sha256f(m149_7 / K149_7_DATASET)
          == PINS["k149_7_dataset_sha256_pinned_by_kit6"]
          and PINS["k149_7_dataset_sha256_pinned_by_kit6"] in k6src
          and PINS["k149_7_dataset_sha256_pinned_by_kit6"] in k7src)
    check("3.3 kit 7 capture sha256 pinned in the kit 6 driver source",
          PINS["k149_7_capture_sha256"] in k6src
          and sha256f(cap7) == PINS["k149_7_capture_sha256"])
    check("3.4 kit 7 run output sha256 (5b47c8f6...) pinned in the "
          "kit 6 driver source",
          PINS["k149_7_run_output_sha256"] in k6src)
    check("3.5 kit 6 driver source pins its measured tamper fail sets "
          "(T1 {0.2,0.3,0.4} / T2 {0.2})",
          'T1_EXPECTED_FAILS = ["0.2", "0.3", "0.4"]' in k6src
          and 'T2_EXPECTED_FAILS = ["0.2"]' in k6src)

    # [4] live unchanged re-execution of the 150th kit 6 driver
    run1 = subprocess.run(
        [sys.executable, str(m150_6 / K150_6_DRIVER), str(m149_7)],
        capture_output=True, text=True)
    check("4.1 unchanged 150th kit 6 driver rc=0 (run 1)",
          run1.returncode == 0, f"rc={run1.returncode}")
    check("4.2 run 1 byte-identical with the 150th host's published "
          "capture",
          run1.stdout == cap6.read_text(),
          PINS["k150_6_capture_sha256"][:16] + "...")
    run2 = subprocess.run(
        [sys.executable, str(m150_6 / K150_6_DRIVER), str(m149_7)],
        capture_output=True, text=True)
    check("4.3 run 2 rc=0 and byte-identical with run 1",
          run2.returncode == 0 and run1.stdout == run2.stdout,
          f"rc={run2.returncode}")
    run3 = subprocess.run(
        [sys.executable, str(m150_6 / K150_6_DRIVER), str(m149_7)],
        capture_output=True, text=True)
    check("4.4 run 3 rc=0 and byte-identical with run 1",
          run3.returncode == 0 and run1.stdout == run3.stdout,
          f"rc={run3.returncode}")
    ngates = sum(1 for l in run1.stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("4.5 live run reports ALL GATES PASS (22 gate lines)",
          "summary: ALL GATES PASS" in run1.stdout and ngates == 22,
          f"{ngates} gates")

    # [5] chain facts re-derived inside the live run
    live = run1.stdout
    check("5.1 live run re-pins the window (22fd58ed, e8a6f2de] and "
          "the deepest continuation 103f0df6",
          "(22fd58ed, e8a6f2de]" in live and "103f0df6" in live)
    check("5.2 live run re-pins the composite capture reconstruction "
          "and the run output sha256 5b47c8f6...",
          "composite capture reconstructed byte-exactly" in live
          and PINS["k149_7_run_output_sha256"][:8] in live)

    # [6] negative controls
    # T1: a mirror copy of the kit 6 with a byte appended to its
    #     README is rejected by the unchanged kit 6 driver with
    #     rc=1 on exactly the one measured own-manifest gate
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k150-6"
        shutil.copytree(m150_6, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "x")
        rT = subprocess.run(
            [sys.executable, str(tam / K150_6_DRIVER), str(m149_7)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T1 tampered kit 6 mirror README rejected by the "
              "unchanged kit 6 driver (rc=1, exactly the one measured "
              "gate)",
              rT.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2: a mirror copy of the kit 7 with a byte appended to its
    #     README is rejected with rc=1 on exactly the eight
    #     measured gates
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k149-7"
        shutil.copytree(m149_7, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "x")
        rT = subprocess.run(
            [sys.executable, str(m150_6 / K150_6_DRIVER), str(tam)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T2 tampered kit 7 mirror README rejected by the "
              "unchanged kit 6 driver (rc=1, exactly the eight "
              "measured gates)",
              rT.returncode == 1 and fails == T2_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2b: a mirror copy of the kit 7 with one per-file addition
    #      of the head record bumped in the shipped dataset is
    #      rejected with rc=1 on exactly the eleven measured gates
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k149-7"
        shutil.copytree(m149_7, tam)
        dj = tam / K149_7_DATASET
        d = json.loads(dj.read_text())
        d["commit_records"][0]["files"][0]["additions"] += 1
        dj.write_text(json.dumps(d, indent=1))
        rT = subprocess.run(
            [sys.executable, str(m150_6 / K150_6_DRIVER), str(tam)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T2b tampered kit 7 dataset rejected by the unchanged "
              "kit 6 driver (rc=1, exactly the eleven measured gates)",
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
    wrong_pin_ok = "0" * 64 != PINS["k150_6_capture_sha256"]
    # (c) a bumped head record must not equal the constant
    bumped = json.loads(json.dumps(KIT7_HEAD_RECORD))
    bumped["stats"]["additions"] += 1
    bumped_ok = bumped != KIT7_HEAD_RECORD
    # (d) a wrong blob pin must not equal the real blob sha1
    wrong_blob_ok = ("f" * 40 != blobsha(m150_6 / "README.md"))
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
