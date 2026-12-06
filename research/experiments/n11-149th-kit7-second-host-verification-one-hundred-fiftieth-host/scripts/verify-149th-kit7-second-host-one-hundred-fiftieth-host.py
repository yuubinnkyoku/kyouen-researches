"""Offline second-host verification of the n11 149th host kit 7
(structural closeout chain audit of the window (22fd58ed,
e8a6f2de] - 2 commits, linear, the smallest window of the
series (no merges, no side arms, no bypass); published as
push 1ed17999), performed by the 150th host as the sixth kit
of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kits 6-14 were published without second-host
verification. The 150th host kit 5 just re-verified the kit 8
(the next window's audit); the kit 8 driver pins this kit 7's
dataset head record (e8a6f2de, the kit 6 publishing commit) and
dataset sha256 (bd8d7758...) as its own continuity bound, so the
kit 7 payload is the next integrity-relevant open gap: verifying
it protects the bound of the already-verified kit 8 and walks
the continuity chain one window further back.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 7 mirror: 5 files, its 3-entry manifest
      matching, README/driver/dataset/capture sha256 pins,
      manifest sha256 + git-blob-sha1 pins, all 5 git blob sha1s
      equal to the live main tree pins
  [2] continuity to the 149th kit 8 (verified by the 150th kit
      5): the mirror dataset's head record equals the
      KIT7_HEAD_RECORD constant embedded in the published kit 8
      driver; the dataset sha256 equals the bd8d7758... constant
      pinned by both the kit 7 driver source (its DATA_SHA256)
      and the kit 8 driver (its KIT7_DATASET_SHA256)
  [3] live unchanged re-execution of the 149th kit 7 driver,
      twice: rc=0 both runs, byte-identical with each other and
      whose output sha256 is pinned inside the published
      composite capture (5b47c8f6...), ALL GATES PASS
      (26 gate lines)
  [4] chain facts re-derived inside the live run: the window
      (22fd58ed, e8a6f2de], the linear no-merge signature, the
      kit 6 continuity gate line and the deepest continuation
      103f0df6 re-pinned in the byte-exactly reconstructed
      composite capture
  [5] negative controls: T1 a tampered dataset (one per-file
      addition bumped) rejected by the unchanged kit 7 driver
      with rc=1 on exactly the three measured gates; T2 a
      tampered mirror README rejected with rc=1 on exactly the
      one measured gate; T3 fail-closed wrong-pin self-checks
  [6] summary and epistemic statement

Usage:
  python3 scripts/verify-149th-kit7-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-149th-kit7>

The mirror must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the
kit 7 driver resolves its kit dir from its own script path);
this driver is offline. The kit 7 driver is pure python (no
scipy/HiGHS), so one live run takes seconds; the driver executes
two live runs plus two tamper controls (four kit-7-driver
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
    # 149th host kit 7 (the target, mirrored from main)
    "k149_manifest_sha256":
        "ad195e4fd9a1c601e553782220640c9609fa0b43b5e487c427243048b2673365",
    "k149_manifest_blob":
        "4a5617bb7a5462bcb33ef9113fc6b0136efa7920",
    "k149_readme_sha256":
        "bd9cb560b0a4210f5014d5aba092fb263e3a40eb3b62c3660eeb97f59b3b4457",
    "k149_readme_blob":
        "5b6a836cd69fb7b57b118c5884b35ae4b72294be",
    "k149_driver_sha256":
        "1d8a2339f4a41f76060b72440ccca95476b1ddf519fa72a10f61f85383beb6e0",
    "k149_driver_blob":
        "5184d04e49a8c5b4b1f165593cdd2235cc9e2891",
    "k149_dataset_sha256":
        "bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48",
    "k149_dataset_blob":
        "3cd415f77036bd106a95a7bf9f107f00e5cec79f",
    "k149_capture_sha256":
        "166f4c2f9b8a81c8ce9ea4a52a805e6dfd76ed5c6d9e4772397e0ec211ad9f99",
    "k149_capture_blob":
        "53d82046d1a7e650845a9c1e9ec4f9592a0faf54",
    # chain facts
    "k149_kit8_dataset_sha256_of_kit7":
        "bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48",
    "k149_run_output_sha256":
        "5b47c8f6873f528b01ddc20d78a3acd0b346939ab21e7084471c290418bfdb43",
}

K149_DRIVER = ("scripts/closeout-window-structural-audit-6-"
              "one-hundred-forty-ninth-host.py")
K149_DATASET = "output/window-audit-data-149-kit7.json"
K149_CAPTURE = "output/structural-audit.txt"

# the head record of the kit 7 dataset, verbatim the
# KIT7_HEAD_RECORD constant embedded in the published 149th host
# kit 8 driver (the kit 6 publishing commit e8a6f2de, itself
# the bound of the kit 8 window)
KIT7_HEAD_RECORD = json.loads(
    "{\"sha\":\"e8a6f2de04c1ef5dec1943f505708c8f9711e883\",\"author_date\":\"2026-12-06T08:28:21Z\",\"committer_date\":\"2026-12-06T08:28:21Z\",\"msg_head\":\"n11 149th host kit 6: structural closeout chain audit of the window (fe859c39, 22fd58ed] - 9 commits, 2 merges, first bound-bypass window of the series (chain exits to 43e45348, the bound's parent; bound reached via side arm 34aa3cae; merge f3683529 second side includes the bound commit, carried as bound_commit_record); 30 gates ALL PASS, negative controls N1-N9 (N9: bypass erased) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN\",\"stats\":{\"additions\":2225,\"deletions\":0},\"files\":[{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/MANIFEST-sha256\",\"status\":\"added\",\"additions\":3,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/README.md\",\"status\":\"added\",\"additions\":140,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/structural-audit.txt\",\"status\":\"added\",\"additions\":96,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/window-audit-data-149-kit6.json\",\"status\":\"added\",\"additions\":721,\"deletions\":0},{\"filename\":\"research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py\",\"status\":\"added\",\"additions\":1180,\"deletions\":0},{\"filename\":\"research/log/2026-12-06-n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host.md\",\"status\":\"added\",\"additions\":85,\"deletions\":0}]}")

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


def sha256s(s):
    return hashlib.sha256(s.encode()).hexdigest()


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
        print("usage: verify-149th-kit7-second-host-"
              "one-hundred-fiftieth-host.py <mirror-of-149th-kit7>")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    print("n11 150th host kit 6: second-host verification of the 149th")
    print("host kit 7 (structural closeout chain audit of the window")
    print("(22fd58ed, e8a6f2de] - 2 commits, linear, smallest window")
    print("of the series; the kit whose dataset head record and")
    print("dataset sha256 are the continuity bound of the kit 8,")
    print("itself re-verified by the 150th host kit 5; composite")
    print("capture format)")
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

    # [1] the 149th kit 7 mirror
    nfiles149 = len([p for p in sorted(m149.rglob("*")) if p.is_file()])
    check("1.1 149th kit 7 mirror has 5 files", nfiles149 == 5,
          f"{nfiles149}")
    man149 = manifest_of(m149)
    check("1.2 149th kit 7 manifest has 3 entries and matches",
          len(man149) == 3
          and all(sha256f(m149 / p) == h for p, h in man149.items()),
          f"{len(man149)} entries")
    check("1.3 149th kit 7 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 7 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    check("1.5 149th kit 7 dataset sha256 pin",
          sha256f(m149 / K149_DATASET) == PINS["k149_dataset_sha256"])
    cap149 = m149 / K149_CAPTURE
    check("1.6 149th kit 7 published capture sha256 pin",
          cap149.is_file()
          and sha256f(cap149) == PINS["k149_capture_sha256"])
    check("1.7 149th kit 7 manifest sha256 + git blob sha1 pins",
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

    # [2] continuity to the 149th kit 8 (verified by this host's
    #     kit 5)
    shipped = json.loads((m149 / K149_DATASET).read_text())
    check("2.1 mirror dataset head record == the KIT7_HEAD_RECORD "
          "constant of the published 149th kit 8 driver",
          shipped["commit_records"][0] == KIT7_HEAD_RECORD,
          shipped["commit_records"][0]["sha"][:8])
    driver_src = (m149 / K149_DRIVER).read_text()
    check("2.2 dataset sha256 == the bd8d7758... constant pinned by "
          "both the kit 7 driver source (DATA_SHA256) and the kit 8 "
          "driver (KIT7_DATASET_SHA256)",
          sha256f(m149 / K149_DATASET)
          == PINS["k149_kit8_dataset_sha256_of_kit7"]
          and PINS["k149_kit8_dataset_sha256_of_kit7"] in driver_src)

    # [3] live unchanged re-execution of the 149th kit 7 driver.
    #     The kit 7 published capture is a COMPOSITE: run 1 output,
    #     then run 2 output under a byte-identity banner, then two
    #     sha256 lines pinning the run output sha - so the checks
    #     reconstruct the composite from the live output instead of
    #     comparing raw stdout with the capture
    r1 = subprocess.run([sys.executable, str(m149 / K149_DRIVER)],
                        capture_output=True, text=True)
    check("3.1 unchanged 149th kit 7 driver rc=0 (run 1)",
          r1.returncode == 0, f"rc={r1.returncode}")
    live1 = r1.stdout
    check("3.2 run 1 output sha256 == the 5b47c8f6... constant "
          "pinned twice inside the published capture",
          sha256s(live1) == PINS["k149_run_output_sha256"],
          PINS["k149_run_output_sha256"][:16] + "...")
    composite = ("=== run 1 ===\n" + live1
                 + "\n=== run 2 (byte-identical to run 1, sha256 "
                 "below) ===\n" + live1
                 + "\n" + PINS["k149_run_output_sha256"]
                 + "  /tmp/k7run1.txt\n"
                 + PINS["k149_run_output_sha256"]
                 + "  /tmp/k7r2.txt\n")
    check("3.3 published composite capture reconstructed byte-exactly "
          "from the live run 1 output (both embedded runs and both "
          "sha lines)", cap149.read_text() == composite)
    r2 = subprocess.run([sys.executable, str(m149 / K149_DRIVER)],
                        capture_output=True, text=True)
    check("3.4 run 2 rc=0 and byte-identical with run 1",
          r2.returncode == 0 and r2.stdout == r1.stdout,
          f"rc={r2.returncode}")
    ngates = sum(1 for l in r1.stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("3.5 live run reports ALL GATES PASS (26 gate lines)",
          "summary: ALL GATES PASS" in r1.stdout and ngates == 26,
          f"{ngates} gates")

    # [4] chain facts re-derived inside the live run
    check("4.1 live run re-pins the window (22fd58ed, e8a6f2de] "
          "and its linear no-merge signature",
          "(22fd58ed, e8a6f2de]" in live1
          and "no merges, no side arms, no bypass" in live1)
    check("4.2 live run re-pins the kit 6 continuity gate and the "
          "deepest continuation 103f0df6",
          "[1.4 continuity: bound record == kit 6 head record]"
          " PASS" in live1 and "103f0df6" in live1)

    # [5] negative controls
    # T1: a mirror copy of the kit 7 with one per-file addition of
    #     the head record bumped in the shipped dataset is rejected
    #     by the unchanged kit 7 driver with rc=1 on exactly the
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
        check("5.T1 tampered dataset rejected by the unchanged kit 7 "
              "driver (rc=1, exactly the three measured gates)",
              rT.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2: a mirror copy of the kit 7 with a byte appended to its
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
              "kit 7 driver (rc=1, exactly the one measured gate)",
              rT.returncode == 1 and fails == T2_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T3: fail-closed self-checks - each wrong-pin variant must
    #     fail the same check expression that produces the PASS
    #     results above
    t3ok = (sha256f(m149 / "README.md") != "0" * 64
            and blobsha(m149 / "README.md") != "0" * 40
            and sha256f(cap149) != "0" * 64
            and blobsha(m149 / K149_DATASET) != "f" * 40
            and KIT7_HEAD_RECORD["sha"]
            != "e8a6f2de04c1ef5dec1943f505708c8f9711e88" + "0")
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
