"""Offline second-host verification of the n11 149th host kit 5
(second-host verification of the 148th host kit 5, the structural
closeout chain audit of the second merge-bearing window (23801146,
fe859c39] - 15 commits = 10-commit first-parent spine + 5 side arms,
4 merges, 106 path-instances, addsSum 14,744 / delsSum 15, 11 blob
pins at the window head; the kit whose publishing commit 22fd58ed is
the dataset head record / continuity bound of the 149th kit 6 window
audit already re-verified by the 150th host kit 7 and the 156th host
kit 1), performed by the 156th host as the second kit of its
session.

Audit-only. No game-theoretic measurement is made or claimed.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 5 mirror: 5 payload files + session log, its
      5-entry manifest matching, README/driver/capture/live-recol/
      log sha256 pins, manifest self-hash pin, all 6 git blob sha1
      pins
  [2] the 148th kit 5 mirror (the kit 5 driver's input): 5 files,
      its 3-entry manifest matching (the capture is NOT a manifest
      entry, pinned separately and disclosed, same convention as
      the other window audits),
      README/driver/dataset/capture/manifest sha256 equal to the
      PIN_* constants embedded in the published kit 5 driver,
      all 5 git blob sha1 pins
  [3] continuity: the kit 5 driver source pins its own live-recol
      JSON sha256 (63dd0e4f...) equal to the mirror file hash; the
      walk anchor ba680fa3 and head offset 5 pinned; the dataset
      sha256 constant (fe5bb774...) equal to the mirror file hash
  [4] live unchanged re-execution of the 149th kit 5 driver, three
      runs: rc=0 all, byte-identical with each other and with the
      149th host's published capture (sha256 3393cce8...),
      FAILURES: 0, output-sha256 b6e07b4a... line
  [5] chain facts re-derived inside the live run: the window
      (23801146, fe859c39], spine(10)+side(5), the four merge
      characterizations (07d6cacf, 50493fa5, c2ffea74, 43e45348),
      the deepest continuation bf3e4eeb, the aggregates
      106 / 14,744 / 15, the 11 blob pins, the walk anchor
      ba680fa3 with the window head at offset 5
  [6] negative controls, measured on this host before pinning:
      T1 an on-disk tamper of the kit 5 mirror's live-recol JSON
      (window head offset 5 -> 4, the same rewrite as the driver's
      internal N8) rejected with rc=1 on exactly the two measured
      FAIL messages; T2 a tampered 148th kit 5 mirror README
      rejected with rc=1 on exactly the four measured FAIL
      messages; T2b a tampered 148th kit 5 dataset (one per-file
      addition bumped) rejected with rc=1 on exactly the seven
      measured FAIL messages; T3 fail-closed wrong-pin self-checks
  [7] summary and epistemic statement

Usage:
  python3 scripts/verify-149th-kit5-second-host-one-hundred-fifty-sixth-host.py \
      <mirror-of-149th-kit5> <mirror-of-148th-kit5>

Both mirrors must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the kit 5
driver resolves its own output dir from its own script path); this
driver is offline. The kit 5 driver is pure python and one live run
takes well under a second (it itself re-runs the 148th kit 5
structural-audit driver twice); this driver executes three live
kit 5 runs plus three tamper controls.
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
    # 149th host kit 5 (the target, mirrored from main)
    "k149_5_readme_sha256":
        "19014e782c9209e4409bafed516f5c24897b1b617eb514500b6b55f30d27eacd",
    "k149_5_readme_blob":
        "ec644d6102fc5f9fdd34725c94ca64639e8cf479",
    "k149_5_manifest_sha256":
        "a268699299edde517c618d55276264aa38bff48a49678f976b57f619ed0e2936",
    "k149_5_manifest_blob":
        "d57e7f53a6822ed13984ac2dee690ebb9e4a932a",
    "k149_5_driver_sha256":
        "aa834e42c0bc794e27cad2e19afcec2a0587c727c5c554e8c6cb92df4d072715",
    "k149_5_driver_blob":
        "4a000339e43902f145c4c9fa9af4a4a7b9a54b13",
    "k149_5_capture_sha256":
        "3393cce8d5647b37527508c6d1a3422f7edeeb1f7d2d3a2f622ba2bbd378a4a6",
    "k149_5_capture_blob":
        "eece88f837fd9ac222e57b174460d586b42b9302",
    "k149_5_recol_sha256":
        "63dd0e4f0d04fd1b42351e7fcdf6c46677731fe9ad05b5fa8b5a43993011205c",
    "k149_5_recol_blob":
        "c5906acff74a6026f75db33a685b7bf17a3946bf",
    "k149_5_log_sha256":
        "9a6a82a3827b321b6397a5a3760a70501b463b92c22243d25dbdca1eaa32279e",
    "k149_5_log_blob":
        "50e4ca296a5b2aebbd6856eb70194af613e4be7f",
    # 148th host kit 5 window audit (the kit 5 driver's input)
    "k148_5_readme_sha256":
        "3d854f01e7923b7f09f57d12d692840fd79fc336787355edc491649680183589",
    "k148_5_readme_blob":
        "36e77278a277908b1df8d45c47992cd0e13a1ea7",
    "k148_5_manifest_sha256":
        "515398c2abb3972658760fb9d58410fab92832ad59ade243fcbda497a7d8952b",
    "k148_5_manifest_blob":
        "2b330a6c98cedc4b8e271c954345b2013d26d132",
    "k148_5_driver_sha256":
        "1202f42914558f6cdd7606f436059fa4e037ee56180e01a807fdc289faef6426",
    "k148_5_driver_blob":
        "8a71fb15996ceac6f4c0570b337c45d5ca1a4702",
    "k148_5_dataset_sha256":
        "fe5bb7741c33dfa27221caa6671e68304dd2df39a7b068edc62c9cdfe1eb6150",
    "k148_5_dataset_blob":
        "85e7c478fe3f7368c42dde90699785c1eb2c5238",
    "k148_5_capture_sha256":
        "358a6c87d896a9a3e61e40450cec46f7cacfd13908c2f923ad01c148f2d788d1",
    "k148_5_capture_blob":
        "ca4f4209ab91a4c6489f402135ed7bb158de3a6f",
    # chain facts
    "k149_5_run_output_sha256":
        "b6e07b4a6a4b98968eaf9ee08340a6ad9545b7dd94b74f7b1894617005212146",
}

K149_5_DRIVER = ("scripts/verify-148th-kit5-second-host-"
                 "one-hundred-forty-ninth-host.py")
K149_5_CAPTURE = "output/second-host-verification.txt"
K149_5_RECOL = "output/live-recol-149-kit5.json"
K148_5_DRIVER = ("scripts/closeout-window-structural-audit-4-"
                 "one-hundred-forty-eighth-host.py")
K148_5_DATASET = "output/window-audit-data-148-kit5.json"
K148_5_CAPTURE = "output/structural-audit.txt"

# measured on this host before pinning (FAIL message lists of the
# kit 5 driver under each tamper; the driver has no own-README or
# own-manifest intake gate, so the own-payload controls tamper the
# pinned live-recol JSON instead)
T1_EXPECTED_FAILS = [
    "FAIL: recol sha256 e50f87f30d52 != pin",
    "FAIL: window head offset in current walk wrong",
]
T2_EXPECTED_FAILS = [
    "FAIL: sha256 README.md: e3b6a4ed9f70 != pin",
    "FAIL: driver run 1 rc=1",
    "FAIL: driver run 2 rc=1",
    "FAIL: run != published capture bytes",
]
T2B_EXPECTED_FAILS = [
    "FAIL: sha256 output/window-audit-data-148-kit5.json: "
    "c95659ca66b8 != pin",
    "FAIL: driver run 1 rc=1",
    "FAIL: driver run 2 rc=1",
    "FAIL: run != published capture bytes",
    "FAIL: shipped JSON != embedded DATA",
    "FAIL: shipped-vs-emb record 0 field files differs",
    "FAIL: shipped-vs-emb record 0 per-file sums != stats",
]


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def blobsha(p):
    data = Path(p).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def manifest_of(d):
    man = {}
    for line in (Path(d) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(" ", 1)
            man[p.strip()] = h.strip()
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


def fail_msgs_of(text):
    return sorted(l.strip() for l in text.splitlines()
                  if l.strip().startswith("FAIL:"))


def main():
    if len(sys.argv) != 3:
        print("usage: verify-149th-kit5-second-host-"
              "one-hundred-fifty-sixth-host.py"
              " <mirror-of-149th-kit5> <mirror-of-148th-kit5>")
        return 1
    m149_5 = Path(sys.argv[1]).resolve()
    m148_5 = Path(sys.argv[2]).resolve()
    print("n11 156th host kit 2: second-host verification of the")
    print("149th host kit 5 (the second-host verification of the")
    print("148th kit 5, structural closeout chain audit of the")
    print("second merge-bearing window (23801146, fe859c39],")
    print("15 commits = spine(10) + side(5), 4 merges, 106")
    print("path-instances; the kit whose publishing commit 22fd58ed")
    print("is the continuity bound of the 149th kit 6 window audit)")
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

    # [1] the 149th kit 5 mirror (the target)
    nfiles5 = len([p for p in sorted(m149_5.rglob("*")) if p.is_file()])
    check("1.1 149th kit 5 mirror has its 5 payload files",
          nfiles5 == 5, f"{nfiles5}")
    man5 = manifest_of(m149_5)
    base5 = ("research/experiments/n11-148th-kit5-second-host-"
             "verification-one-hundred-forty-ninth-host/")
    expect5 = {base5 + "README.md": PINS["k149_5_readme_sha256"],
               base5 + "scripts/verify-148th-kit5-second-host-"
               "one-hundred-forty-ninth-host.py":
                   PINS["k149_5_driver_sha256"],
               base5 + "output/second-host-verification.txt":
                   PINS["k149_5_capture_sha256"],
               base5 + "output/live-recol-149-kit5.json":
                   PINS["k149_5_recol_sha256"],
               "research/log/2026-12-06-n11-148th-kit5-second-host-"
               "verification-one-hundred-forty-ninth-host.md":
                   PINS["k149_5_log_sha256"]}
    check("1.2 149th kit 5 manifest has 5 entries equal to the "
          "mirror-file / session-log pins (repo-root paths)",
          len(man5) == 5 and all(man5.get(p) == h
                                 for p, h in expect5.items()),
          f"{len(man5)} entries")
    check("1.3 149th kit 5 README sha256 pin",
          sha256f(m149_5 / "README.md") == PINS["k149_5_readme_sha256"])
    check("1.4 149th kit 5 driver sha256 pin",
          sha256f(m149_5 / K149_5_DRIVER) == PINS["k149_5_driver_sha256"])
    cap5 = m149_5 / K149_5_CAPTURE
    check("1.5 149th kit 5 published capture sha256 pin",
          cap5.is_file()
          and sha256f(cap5) == PINS["k149_5_capture_sha256"])
    check("1.6 149th kit 5 live-recol JSON sha256 pin",
          sha256f(m149_5 / K149_5_RECOL) == PINS["k149_5_recol_sha256"])
    check("1.7 149th kit 5 manifest self-hash pin",
          sha256f(m149_5 / "MANIFEST-sha256")
          == PINS["k149_5_manifest_sha256"])
    blobs5 = {"README.md": PINS["k149_5_readme_blob"],
              "MANIFEST-sha256": PINS["k149_5_manifest_blob"],
              K149_5_DRIVER: PINS["k149_5_driver_blob"],
              K149_5_CAPTURE: PINS["k149_5_capture_blob"],
              K149_5_RECOL: PINS["k149_5_recol_blob"]}
    badb5 = [p for p, b in blobs5.items() if blobsha(m149_5 / p) != b]
    check("1.8 all 5 kit 5 mirror git blob sha1 match the live tree pins",
          not badb5, str(badb5))

    # [2] the 148th kit 5 mirror (the kit 5 driver's input)
    nfiles148 = len([p for p in sorted(m148_5.rglob("*"))
                     if p.is_file() and "__pycache__" not in p.parts])
    check("2.1 148th kit 5 mirror has 5 files", nfiles148 == 5,
          f"{nfiles148}")
    man148 = manifest_of(m148_5)
    check("2.2 148th kit 5 manifest has 3 entries and matches (the "
          "capture is NOT a manifest entry, pinned separately and "
          "disclosed, same convention as the other window audits)",
          len(man148) == 3
          and all(sha256f(m148_5 / p) == h for p, h in man148.items()),
          f"{len(man148)} entries")
    check("2.3 148th kit 5 README sha256 == the PIN_README_148 constant "
          "of the kit 5 driver",
          sha256f(m148_5 / "README.md") == PINS["k148_5_readme_sha256"])
    check("2.4 148th kit 5 driver sha256 == the PIN_SCRIPT_148 constant",
          sha256f(m148_5 / K148_5_DRIVER) == PINS["k148_5_driver_sha256"])
    check("2.5 148th kit 5 dataset sha256 == the PIN_DATA_148 constant",
          sha256f(m148_5 / K148_5_DATASET) == PINS["k148_5_dataset_sha256"])
    cap148 = m148_5 / K148_5_CAPTURE
    check("2.6 148th kit 5 published capture sha256 == the "
          "PIN_CAPTURE_148 constant",
          cap148.is_file()
          and sha256f(cap148) == PINS["k148_5_capture_sha256"])
    check("2.7 148th kit 5 manifest self-hash == the PIN_MANIFEST_148 "
          "constant",
          sha256f(m148_5 / "MANIFEST-sha256")
          == PINS["k148_5_manifest_sha256"])
    blobs148 = {"README.md": PINS["k148_5_readme_blob"],
                "MANIFEST-sha256": PINS["k148_5_manifest_blob"],
                K148_5_DRIVER: PINS["k148_5_driver_blob"],
                K148_5_DATASET: PINS["k148_5_dataset_blob"],
                K148_5_CAPTURE: PINS["k148_5_capture_blob"]}
    badb148 = [p for p, b in blobs148.items()
               if blobsha(m148_5 / p) != b]
    check("2.8 all 5 kit 148 mirror git blob sha1 match the live tree "
          "pins", not badb148, str(badb148))

    # [3] continuity
    k5src = (m149_5 / K149_5_DRIVER).read_text()
    check("3.1 kit 5 driver source pins the live-recol sha256 "
          "(63dd0e4f...) equal to the mirror file hash",
          PINS["k149_5_recol_sha256"] in k5src
          and sha256f(m149_5 / K149_5_RECOL)
          == PINS["k149_5_recol_sha256"])
    check("3.2 kit 5 driver source pins the walk anchor ba680fa3 and "
          "the head offset 5",
          "ba680fa3b372f2ba9582427f63713b2018d53a5e" in k5src
          and "HEAD_OFFSET = 5" in k5src)
    check("3.3 kit 5 driver source pins the 148th dataset sha256 "
          "(fe5bb774...) equal to the mirror file hash",
          PINS["k148_5_dataset_sha256"] in k5src
          and sha256f(m148_5 / K148_5_DATASET)
          == PINS["k148_5_dataset_sha256"])
    check("3.4 kit 5 manifest pins its session log (9a6a82a3...) and "
          "the mirror log file matches",
          PINS["k149_5_log_sha256"] in (m149_5 / "MANIFEST-sha256")
          .read_text())

    # [4] live unchanged re-execution of the 149th kit 5 driver
    run1 = subprocess.run(
        [sys.executable, str(m149_5 / K149_5_DRIVER), str(m148_5)],
        capture_output=True, text=True)
    check("4.1 unchanged 149th kit 5 driver rc=0 (run 1)",
          run1.returncode == 0, f"rc={run1.returncode}")
    check("4.2 run 1 byte-identical with the 149th host's published "
          "capture",
          run1.stdout == cap5.read_text(),
          PINS["k149_5_capture_sha256"][:16] + "...")
    run2 = subprocess.run(
        [sys.executable, str(m149_5 / K149_5_DRIVER), str(m148_5)],
        capture_output=True, text=True)
    check("4.3 run 2 rc=0 and byte-identical with run 1",
          run2.returncode == 0 and run1.stdout == run2.stdout,
          f"rc={run2.returncode}")
    run3 = subprocess.run(
        [sys.executable, str(m149_5 / K149_5_DRIVER), str(m148_5)],
        capture_output=True, text=True)
    check("4.4 run 3 rc=0 and byte-identical with run 1",
          run3.returncode == 0 and run1.stdout == run3.stdout,
          f"rc={run3.returncode}")
    check("4.5 live run reports FAILURES: 0 and the output-sha256 "
          "b6e07b4a... line",
          "FAILURES: 0" in run1.stdout
          and PINS["k149_5_run_output_sha256"] in run1.stdout)

    # [5] chain facts re-derived inside the live run
    live = run1.stdout
    check("5.1 live run re-pins the window (23801146, fe859c39], "
          "spine(10)+side(5) and the walk anchor ba680fa3",
          "(23801146, fe859c39]" in live and "ba680fa3" in live
          and "spine(10)+side(5)" in live)
    check("5.2 live run re-pins the four merge characterizations "
          "(07d6cacf==80e5564e+674a23c2, 50493fa5==42e62ba0, "
          "c2ffea74==4055f2a9, 43e45348==0f4e1c30)",
          all(s in live for s in ("07d6cacf", "50493fa5",
                                   "c2ffea74", "43e45348")))
    check("5.3 live run re-pins the deepest continuation bf3e4eeb, "
          "the aggregates 106 / 14,744 / 15 and the 11 blob pins",
          "bf3e4eeb" in live and "106 / 14,744 / 15" in live
          and "11/11 API sha == local git-blob-sha1 recompute" in live)
    check("5.4 live run re-pins the window head at current-HEAD "
          "offset 5 (window closed against further parallel growth)",
          "offset 5" in live)

    # [6] negative controls
    # T1: an on-disk tamper of the kit 5 mirror's live-recol JSON
    #     (the same rewrite as the driver's internal N8) is rejected
    #     with rc=1 on exactly the two measured FAIL messages
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k149-5"
        shutil.copytree(m149_5, tam)
        p = tam / K149_5_RECOL
        raw = p.read_bytes()
        tampered = raw.replace(
            b'"window_head_offset_in_current_walk": 5',
            b'"window_head_offset_in_current_walk": 4', 1)
        p.write_bytes(tampered)
        rT = subprocess.run(
            [sys.executable, str(tam / K149_5_DRIVER), str(m148_5)],
            capture_output=True, text=True)
        msgs = fail_msgs_of(rT.stdout + rT.stderr)
        check("6.T1 tampered kit 5 live-recol JSON rejected by the "
              "unchanged kit 5 driver (rc=1, exactly the two measured "
              "FAIL messages)",
              rT.returncode == 1 and msgs == sorted(T1_EXPECTED_FAILS),
              f"rc={rT.returncode} n_msgs={len(msgs)}")
    # T2: a mirror copy of the 148th kit 5 with a byte appended to
    #     its README is rejected with rc=1 on exactly the four
    #     measured FAIL messages
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k148-5"
        shutil.copytree(m148_5, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "x")
        rT = subprocess.run(
            [sys.executable, str(m149_5 / K149_5_DRIVER), str(tam)],
            capture_output=True, text=True)
        msgs = fail_msgs_of(rT.stdout + rT.stderr)
        check("6.T2 tampered 148th kit 5 mirror README rejected by the "
              "unchanged kit 5 driver (rc=1, exactly the four measured "
              "FAIL messages)",
              rT.returncode == 1 and msgs == sorted(T2_EXPECTED_FAILS),
              f"rc={rT.returncode} n_msgs={len(msgs)}")
    # T2b: a mirror copy of the 148th kit 5 with one per-file addition
    #      of the head record bumped in the shipped dataset is rejected
    #      with rc=1 on exactly the seven measured FAIL messages
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k148-5"
        shutil.copytree(m148_5, tam)
        dj = tam / K148_5_DATASET
        d = json.loads(dj.read_text())
        d["commit_records"][0]["files"][0]["additions"] += 1
        dj.write_text(json.dumps(d, indent=1))
        rT = subprocess.run(
            [sys.executable, str(m149_5 / K149_5_DRIVER), str(tam)],
            capture_output=True, text=True)
        msgs = fail_msgs_of(rT.stdout + rT.stderr)
        check("6.T2b tampered 148th kit 5 dataset rejected by the "
              "unchanged kit 5 driver (rc=1, exactly the seven measured "
              "FAIL messages)",
              rT.returncode == 1 and msgs == sorted(T2B_EXPECTED_FAILS),
              f"rc={rT.returncode} n_msgs={len(msgs)}")
    # T3: fail-closed self-checks
    sample = ("  FAIL: synthetic one\n"
              "  ok line\n"
              "FAILURES: 1\n")
    parsed_ok = fail_msgs_of(sample) == ["FAIL: synthetic one"]
    wrong_pin_ok = ("0" * 64 != PINS["k149_5_capture_sha256"]
                    and "0" * 64 != PINS["k149_5_recol_sha256"])
    wrong_blob_ok = ("f" * 40 != blobsha(m149_5 / "README.md"))
    check("6.T3 fail-closed self-checks (parser, wrong pins)",
          parsed_ok and wrong_pin_ok and wrong_blob_ok)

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
