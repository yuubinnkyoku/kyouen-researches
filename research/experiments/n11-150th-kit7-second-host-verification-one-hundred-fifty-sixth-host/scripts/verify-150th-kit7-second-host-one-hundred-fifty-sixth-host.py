"""Offline second-host verification of the n11 150th host kit 7
(second-host verification of the 149th host kit 6, the structural
closeout chain audit of the window (fe859c39, 22fd58ed] - 9
commits, 2 merges, first bound-bypass window of the series (chain
exits to 43e45348, the bound's parent; bound reached via side arm
34aa3cae) - whose dataset head record and dataset sha256 are the
continuity bound of the kit 7 re-verified by the 150th kit 6;
composite capture format), performed by the 156th host as the
first kit of its session.

With this kit the last open gap of the 150th host series closes:
the 150th host kits 2, 3, 4 were re-verified by the 151st host
kits 2, 3 and the 155th host kit 1, the kits 5, 6 by the 155th
host kits 2, 3, the kits 8, 9, 10 by the 154th host kits 2, 3, 4,
and kit 1 is the chain root already covered by the 151st host
window audit; the kit 7 was the remaining kit whose own capture
had been reproduced on a single host only.

Audit-only. No game-theoretic measurement is made or claimed.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 150th kit 7 mirror: 4 payload files, its 3-entry
      manifest matching, README/driver/capture sha256 pins,
      manifest sha256 pin, all 4 git blob sha1 pins
  [2] the 149th kit 6 mirror (the kit 7 driver's input): 5
      files, its 3-entry manifest matching, README/driver/
      dataset/capture sha256 pins, manifest sha256 pin, all 5
      git blob sha1 pins
  [3] continuity: the kit 6 dataset head record equals the
      KIT6_HEAD_RECORD constant embedded in the published kit 7
      driver; the dataset sha256 equals the 8730baf2... constant
      pinned by both the kit 6 driver source (DATA_SHA256) and
      the kit 7 driver source; the kit 6 capture sha256
      (2922c9e9...) and the kit 6 run output sha256 (4f793eff...)
      pinned in the kit 7 driver source; the kit 7 driver source
      pins its measured tamper fail sets
  [4] live unchanged re-execution of the 150th kit 7 driver,
      three runs: rc=0 all, byte-identical with each other and
      with the 150th host's published capture (sha256
      b4b0baf7...), ALL GATES PASS (22 gate lines)
  [5] chain facts re-derived inside the live run: the window
      (fe859c39, 22fd58ed], its bound-bypass signature (chain
      exit 43e45348, side arm 34aa3cae), the merge diff gate
      line, the deepest continuation 80e5564e, the composite
      capture reconstruction and the run output sha256
      4f793eff... re-pinned in the byte-identical capture
  [6] negative controls: T1 a tampered kit 7 mirror README
      rejected by the unchanged kit 7 driver with rc=1 on
      exactly the one measured gate; T2 a tampered kit 6 mirror
      README rejected with rc=1 on exactly the eight measured
      gates; T2b a tampered kit 6 dataset (one per-file addition
      bumped) rejected with rc=1 on exactly the eleven measured
      gates; T3 fail-closed wrong-pin self-checks
  [7] summary and epistemic statement

Usage:
  python3 scripts/verify-150th-kit7-second-host-one-hundred-fifty-sixth-host.py \
      <mirror-of-150th-kit7> <mirror-of-149th-kit6>

Both mirrors must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the
kit 7 driver resolves its own kit dir from its own script path);
this driver is offline. The kit 7 driver is pure python and one
live run takes well under a second (it itself spawns the kit 6
driver four times); this driver executes three live kit 7 runs
plus three tamper controls.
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
    # 150th host kit 7 (the target, mirrored from main)
    "k150_7_manifest_sha256":
        "b5346f3ee796b0e3216527b55fac5c2845b2a6800d6e3a95c07d00227d17878d",
    "k150_7_manifest_blob":
        "fd298752e2f16cfc6ec746d1d3d5a7c545515799",
    "k150_7_readme_sha256":
        "b9c8451ab47d8826f396a3473cc273c635e986f75b7806248e23f0bfcae69146",
    "k150_7_readme_blob":
        "aa7cd3c596d4028cb04f9cb9031598d5eb0f93ce",
    "k150_7_driver_sha256":
        "0be168a102733da6be52be5f5c2e897edbcb1ba8a9c3ec24bfb2182536475a9b",
    "k150_7_driver_blob":
        "6bed0bada5036ae82fcfd3ddefe3a0510d737573",
    "k150_7_capture_sha256":
        "b4b0baf789a51d51438a2975bc58c938c124d768bf5cffd877649ae1a8e3d28c",
    "k150_7_capture_blob":
        "db7dcffcf06544d8d69ac798d83b52d2274dffaf",
    # 149th host kit 6 (the kit 7 driver's input, mirrored from main)
    "k149_6_manifest_sha256":
        "4a42297bfbe0b4881a35570339acca5e2760d19f8899592b502da7e89d1c8dc5",
    "k149_6_manifest_blob":
        "a41e77049b8778414221d886f74bab1a62f4e683",
    "k149_6_readme_sha256":
        "51547f8644af83c87f99c8fe764ed45b9fd3cee0283094605f8960b0ddb63d7c",
    "k149_6_readme_blob":
        "cae2b409d15a3b00edc302419c7cd54c3136feb1",
    "k149_6_driver_sha256":
        "e07adf39aee7e9e09f12fa067d789e8057f82fce0493e8e357bec48aa631991d",
    "k149_6_driver_blob":
        "69219543804c9273ef253ffd4ed3911568019b4d",
    "k149_6_dataset_sha256":
        "8730baf206981bf655f8fdbed1c2aa0a93a0848eaf2c1e25c372cd999abc53b3",
    "k149_6_dataset_blob":
        "ab7146af871c6d02009be41dc7aff2889a8a288b",
    "k149_6_capture_sha256":
        "2922c9e9aaa756ed295bd9723e69da48e9cd3624d8412537c3c650cb69132e5d",
    "k149_6_capture_blob":
        "f253db273a70459c1c5d11d74379d034071d1b9a",
    # chain facts
    "k149_6_dataset_sha256_pinned_by_kit7":
        "8730baf206981bf655f8fdbed1c2aa0a93a0848eaf2c1e25c372cd999abc53b3",
    "k149_6_run_output_sha256":
        "4f793eff975f6eb9711a199c17e1d3570e94c1d7cd424d45e179cd352ae33451",
}

K150_7_DRIVER = ("scripts/verify-149th-kit6-second-host-"
                 "one-hundred-fiftieth-host.py")
K150_7_CAPTURE = "output/second-host-verification.txt"
K149_6_DRIVER = ("scripts/closeout-window-structural-audit-5-"
                 "one-hundred-forty-ninth-host.py")
K149_6_DATASET = "output/window-audit-data-149-kit6.json"
K149_6_CAPTURE = "output/structural-audit.txt"

# the head record of the kit 6 dataset, verbatim the
# KIT6_HEAD_RECORD constant embedded in the published 150th host
# kit 7 driver (the kit 5 publishing commit 22fd58ed, itself
# the bound of the kit 7 window)
KIT6_HEAD_RECORD = json.loads(
    "{\"author_date\":\"2026-12-06T08:16:31Z\",\"committer_date\":\"2026-12-06T08:16:31Z\",\"files\":[{\"additions\":5,\"deletions\":0,\"filename\":\"research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256\",\"status\":\"added\"},{\"additions\":100,\"deletions\":0,\"filename\":\"research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/README.md\",\"status\":\"added\"},{\"additions\":1168,\"deletions\":0,\"filename\":\"research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit5.json\",\"status\":\"added\"},{\"additions\":65,\"deletions\":0,\"filename\":\"research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt\",\"status\":\"added\"},{\"additions\":579,\"deletions\":0,\"filename\":\"research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py\",\"status\":\"added\"},{\"additions\":83,\"deletions\":0,\"filename\":\"research/log/2026-12-06-n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host.md\",\"status\":\"added\"}],\"msg_head\":\"n11 149th host kit 5: second-host verification of the 148th kit 5 (merge-bearing closeout audit (23801146, fe859c39]): triple agreement on window shape/15 records/106 paths/walks/4 merge signatures/4 probes/11 blob pins, window frozen at current-HEAD offset 5, driver x2 byte-identical to published capture, FAILURES: 0. 11x11 empty board UNKNOWN.\",\"sha\":\"22fd58edd7bd588efab3b941863654d28d2eef8a\",\"stats\":{\"additions\":2000,\"deletions\":0}}")

# measured on this host before pinning (fail set of the tampered
# kit 7 mirror README control: the appended byte breaks only the
# kit 7 driver's own manifest recompute)
T1_EXPECTED_FAILS = ["0.2"]
# measured on this host before pinning (fail set of the tampered
# kit 6 mirror README control: the kit 7 driver's mirror-pin
# gates break, and the live kit 6 driver runs spawn from the
# tampered mirror fail their own intake, so the five live
# re-execution gates break too)
T2_EXPECTED_FAILS = ["1.2", "1.3", "1.8",
                     "3.1", "3.2", "3.3", "3.4", "3.5"]
# measured on this host before pinning (fail set of the tampered
# kit 6 dataset control: the mirror manifest/dataset/blob pins,
# both continuity gates, the five live re-execution gates and
# the kit 7 driver's own internal T2 control break; the internal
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
        print("usage: verify-150th-kit7-second-host-"
              "one-hundred-fifty-sixth-host.py"
              " <mirror-of-150th-kit7> <mirror-of-149th-kit6>")
        return 1
    m150_7 = Path(sys.argv[1]).resolve()
    m149_6 = Path(sys.argv[2]).resolve()
    print("n11 156th host kit 1: second-host verification of the")
    print("150th host kit 7 (the second-host verification of the")
    print("149th host kit 6, structural closeout chain audit of")
    print("the window (fe859c39, 22fd58ed], first bound-bypass")
    print("window of the series, composite capture format; the")
    print("kit 7 was the last 150th host kit whose own capture had")
    print("been reproduced on a single host only)")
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

    # [1] the 150th kit 7 mirror (the target)
    nfiles7 = len([p for p in sorted(m150_7.rglob("*")) if p.is_file()])
    check("1.1 150th kit 7 mirror has its 4 payload files",
          nfiles7 == 4, f"{nfiles7}")
    man7 = manifest_of(m150_7)
    check("1.2 150th kit 7 manifest has 3 entries and matches",
          len(man7) == 3
          and all(sha256f(m150_7 / p) == h for p, h in man7.items()),
          f"{len(man7)} entries")
    check("1.3 150th kit 7 README sha256 pin",
          sha256f(m150_7 / "README.md") == PINS["k150_7_readme_sha256"])
    check("1.4 150th kit 7 driver sha256 pin",
          sha256f(m150_7 / K150_7_DRIVER) == PINS["k150_7_driver_sha256"])
    cap7 = m150_7 / K150_7_CAPTURE
    check("1.5 150th kit 7 published capture sha256 pin",
          cap7.is_file()
          and sha256f(cap7) == PINS["k150_7_capture_sha256"])
    check("1.6 150th kit 7 manifest sha256 pin",
          sha256f(m150_7 / "MANIFEST-sha256")
          == PINS["k150_7_manifest_sha256"])
    blobs7 = {"README.md": PINS["k150_7_readme_blob"],
              "MANIFEST-sha256": PINS["k150_7_manifest_blob"],
              K150_7_DRIVER: PINS["k150_7_driver_blob"],
              K150_7_CAPTURE: PINS["k150_7_capture_blob"]}
    badb7 = [p for p, b in blobs7.items() if blobsha(m150_7 / p) != b]
    check("1.7 all 4 kit 7 mirror git blob sha1 match the live tree pins",
          not badb7, str(badb7))

    # [2] the 149th kit 6 mirror (the kit 7 driver's input)
    nfiles6 = len([p for p in sorted(m149_6.rglob("*")) if p.is_file()])
    check("2.1 149th kit 6 mirror has 5 files", nfiles6 == 5,
          f"{nfiles6}")
    man6 = manifest_of(m149_6)
    check("2.2 149th kit 6 manifest has 3 entries and matches",
          len(man6) == 3
          and all(sha256f(m149_6 / p) == h for p, h in man6.items()),
          f"{len(man6)} entries")
    check("2.3 149th kit 6 README sha256 pin",
          sha256f(m149_6 / "README.md") == PINS["k149_6_readme_sha256"])
    check("2.4 149th kit 6 driver sha256 pin",
          sha256f(m149_6 / K149_6_DRIVER) == PINS["k149_6_driver_sha256"])
    check("2.5 149th kit 6 dataset sha256 pin",
          sha256f(m149_6 / K149_6_DATASET) == PINS["k149_6_dataset_sha256"])
    cap6 = m149_6 / K149_6_CAPTURE
    check("2.6 149th kit 6 published capture sha256 pin",
          cap6.is_file()
          and sha256f(cap6) == PINS["k149_6_capture_sha256"])
    check("2.7 149th kit 6 manifest sha256 pin",
          sha256f(m149_6 / "MANIFEST-sha256")
          == PINS["k149_6_manifest_sha256"])
    blobs6 = {"README.md": PINS["k149_6_readme_blob"],
              "MANIFEST-sha256": PINS["k149_6_manifest_blob"],
              K149_6_DRIVER: PINS["k149_6_driver_blob"],
              K149_6_DATASET: PINS["k149_6_dataset_blob"],
              K149_6_CAPTURE: PINS["k149_6_capture_blob"]}
    badb6 = [p for p, b in blobs6.items() if blobsha(m149_6 / p) != b]
    check("2.8 all 5 kit 6 mirror git blob sha1 match the live tree pins",
          not badb6, str(badb6))

    # [3] continuity
    shipped = json.loads((m149_6 / K149_6_DATASET).read_text())
    k7src = (m150_7 / K150_7_DRIVER).read_text()
    k6src = (m149_6 / K149_6_DRIVER).read_text()
    check("3.1 kit 6 dataset head record == the KIT6_HEAD_RECORD "
          "constant embedded in the published kit 7 driver",
          shipped["commit_records"][0] == KIT6_HEAD_RECORD
          and KIT6_HEAD_RECORD["sha"] in k7src,
          shipped["commit_records"][0]["sha"][:8])
    check("3.2 dataset sha256 == the 8730baf2... constant pinned by "
          "both the kit 7 driver source and the kit 6 driver source "
          "(DATA_SHA256)",
          sha256f(m149_6 / K149_6_DATASET)
          == PINS["k149_6_dataset_sha256_pinned_by_kit7"]
          and PINS["k149_6_dataset_sha256_pinned_by_kit7"] in k7src
          and PINS["k149_6_dataset_sha256_pinned_by_kit7"] in k6src)
    check("3.3 kit 6 capture sha256 pinned in the kit 7 driver source",
          PINS["k149_6_capture_sha256"] in k7src
          and sha256f(cap6) == PINS["k149_6_capture_sha256"])
    check("3.4 kit 6 run output sha256 (4f793eff...) pinned in the "
          "kit 7 driver source",
          PINS["k149_6_run_output_sha256"] in k7src)
    check("3.5 kit 7 driver source pins its measured tamper fail sets "
          "(T1 {0.2,0.3,0.4} / T2 {0.2})",
          'T1_EXPECTED_FAILS = ["0.2", "0.3", "0.4"]' in k7src
          and 'T2_EXPECTED_FAILS = ["0.2"]' in k7src)

    # [4] live unchanged re-execution of the 150th kit 7 driver
    run1 = subprocess.run(
        [sys.executable, str(m150_7 / K150_7_DRIVER), str(m149_6)],
        capture_output=True, text=True)
    check("4.1 unchanged 150th kit 7 driver rc=0 (run 1)",
          run1.returncode == 0, f"rc={run1.returncode}")
    check("4.2 run 1 byte-identical with the 150th host's published "
          "capture",
          run1.stdout == cap7.read_text(),
          PINS["k150_7_capture_sha256"][:16] + "...")
    run2 = subprocess.run(
        [sys.executable, str(m150_7 / K150_7_DRIVER), str(m149_6)],
        capture_output=True, text=True)
    check("4.3 run 2 rc=0 and byte-identical with run 1",
          run2.returncode == 0 and run1.stdout == run2.stdout,
          f"rc={run2.returncode}")
    run3 = subprocess.run(
        [sys.executable, str(m150_7 / K150_7_DRIVER), str(m149_6)],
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
    check("5.1 live run re-pins the window (fe859c39, 22fd58ed] and "
          "its bound-bypass signature (chain exit 43e45348, side arm "
          "34aa3cae)",
          "(fe859c39, 22fd58ed]" in live and "43e45348" in live
          and "34aa3cae" in live)
    check("5.2 live run re-pins the merge diff gate lines and the "
          "deepest continuation 80e5564e (the kit 7 driver's own "
          "gate 4.2 line)",
          "[4.2 live run re-pins the merge diff gate lines and the "
          "deepest continuation 80e5564e] PASS" in live
          and "80e5564e" in live)
    check("5.3 live run re-pins the composite capture reconstruction "
          "and the run output sha256 4f793eff...",
          "composite capture reconstructed byte-exactly" in live
          and PINS["k149_6_run_output_sha256"][:8] in live)

    # [6] negative controls
    # T1: a mirror copy of the kit 7 with a byte appended to its
    #     README is rejected by the unchanged kit 7 driver with
    #     rc=1 on exactly the one measured own-manifest gate
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k150-7"
        shutil.copytree(m150_7, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "x")
        rT = subprocess.run(
            [sys.executable, str(tam / K150_7_DRIVER), str(m149_6)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T1 tampered kit 7 mirror README rejected by the "
              "unchanged kit 7 driver (rc=1, exactly the one measured "
              "gate)",
              rT.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2: a mirror copy of the kit 6 with a byte appended to its
    #     README is rejected with rc=1 on exactly the eight
    #     measured gates
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k149-6"
        shutil.copytree(m149_6, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "x")
        rT = subprocess.run(
            [sys.executable, str(m150_7 / K150_7_DRIVER), str(tam)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T2 tampered kit 6 mirror README rejected by the "
              "unchanged kit 7 driver (rc=1, exactly the eight "
              "measured gates)",
              rT.returncode == 1 and fails == T2_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2b: a mirror copy of the kit 6 with one per-file addition
    #      of the head record bumped in the shipped dataset is
    #      rejected with rc=1 on exactly the eleven measured gates
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k149-6"
        shutil.copytree(m149_6, tam)
        dj = tam / K149_6_DATASET
        d = json.loads(dj.read_text())
        d["commit_records"][0]["files"][0]["additions"] += 1
        dj.write_text(json.dumps(d, indent=1))
        rT = subprocess.run(
            [sys.executable, str(m150_7 / K150_7_DRIVER), str(tam)],
            capture_output=True, text=True)
        fails = fail_ids_of(rT.stdout + rT.stderr)
        check("6.T2b tampered kit 6 dataset rejected by the unchanged "
              "kit 7 driver (rc=1, exactly the eleven measured gates)",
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
    wrong_pin_ok = "0" * 64 != PINS["k150_7_capture_sha256"]
    # (c) a bumped head record must not equal the constant
    bumped = json.loads(json.dumps(KIT6_HEAD_RECORD))
    bumped["stats"]["additions"] += 1
    bumped_ok = bumped != KIT6_HEAD_RECORD
    # (d) a wrong blob pin must not equal the real blob sha1
    wrong_blob_ok = ("f" * 40 != blobsha(m150_7 / "README.md"))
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
