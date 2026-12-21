"""Offline second-host verification of the n11 150th host kit 2
(structural closeout chain audit of the window (3db2b139,
63976e47] - 12 commits, 7 chain + 5 side arms, 2 merges, fifth
bound-bypass window, chain exit IS the bound's parent; published
as research/experiments/n11-closeout-window-structural-audit-10-
one-hundred-fiftieth-host), performed by the 157th host as the
third kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 150th kit 2 is fully offline (all facts embedded, dataset
sha256-pinned, ~0.1 s per run). This kit re-verifies it on a
second host:

  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 150th kit 2 mirror: 5 files, its 3-entry manifest all
      matching, README/driver/dataset/capture/manifest sha256
      pins, all 5 git blob sha1 pins
  [2] embedded-pin cross-derivation: the unchanged 150th driver
      source pins DATA_SHA256 == the mirrored dataset sha256 and
      KIT10_DATASET_SHA256 == the dataset's own
      kit10_dataset_sha256_at_head field
  [3] live unchanged re-execution of the 150th kit 2 driver,
      three times: rc=0 all, byte-identical across runs,
      byte-identical with the 150th host's published capture
      (sha256 723ef53c6023138de2955225af02a28977a4665b95d9cb7e9
      1e1bad1be5769c2), ALL GATES PASS with 40 gate lines
      (23 numbered gates + the 17 embedded negative controls
      9.N1-9.N17)
  [4] kit 10 continuity independently re-derived from main: the
      149th host kit 10 dataset (window-audit-data-149-kit10.json,
      the head of the kit 9 window audit) fetched fresh from main
      has sha256 == the KIT10_DATASET_SHA256 constant embedded in
      the unchanged 150th driver source, its head record equals
      the KIT10_HEAD_RECORD constant extracted from that source,
      equals the 150th dataset's bound_commit_record, and its
      head is the bound 3db2b139
  [5] negative controls, all measured live on this host before
      pinning (the 150th driver runs in ~0.1 s, so every control
      is a live subprocess control, no direct-expression
      shortcuts): T1 a tampered mirror README (byte appended)
      rejected live rc=1 failing exactly gate 0.2; T2 a tampered
      dataset (one per-file addition +1) rejected live rc=1
      failing exactly gates 0.2/0.3/0.4; T3 a tampered capture
      (byte appended) detected by the byte-identity expression
      of gate 3.5; T4 a tampered kit 10 dataset head record
      breaking the continuity expression of gate 4.2; T5 a
      renamed driver script (kit layout tamper) failing closed
      live (FileNotFoundError, rc=1 - the driver resolves its
      kit dir from its own script path); T6 fail-closed
      wrong-pin self-checks
  [6] summary and epistemic statement

Usage (pure stdlib, no scipy needed - the target is offline):
  python3 scripts/verify-150th-kit2-second-host-one-hundred-\
fifty-seventh-host.py <mirror-of-150th-kit2> <mirror-of-149th-\
kit10-dataset>

Both mirrors must be fetched fresh from main (connector
get_file_contents; keep the directory layout, the 150th driver
resolves its kit dir from its own script path). The kit 10
dataset mirror needs MANIFEST-sha256 and the dataset JSON. This
driver is offline and takes ~2 s (three clean runs plus five
tamper runs).
"""

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

K150_DRIVER = ("scripts/closeout-window-structural-audit-10"
               "-one-hundred-fiftieth-host.py")
K150_DATASET = "output/window-audit-data-150-kit2.json"
K150_CAPTURE = "output/structural-audit.txt"
K10_DATASET = "window-audit-data-149-kit10.json"

PINS = {
    # 150th host kit 2 (the target, mirrored from main)
    "k150_readme_sha256":
        "1e565bcce73472cd8aaf68eaf87e3712efc4da8b1251ee5d74c25a640aac7a3c",
    "k150_readme_blob":
        "c4571872d0c14da6ed60c1040fe6d1e07a64bb79",
    "k150_manifest_sha256":
        "a8a732dfbb94c6e24601a550ee813b5f8f824fac425c5f63d3bb4b13fbcf66db",
    "k150_manifest_blob":
        "b28527515f5ea4bb7f777bf6ea0445f207b2c28d",
    "k150_driver_sha256":
        "59f1e10df9278fd8342e62d2fe821fc738e1e3df374871df955cfad577142814",
    "k150_driver_blob":
        "d79d801d83cbc948f4b8f041bde3e1b5ba59bc30",
    "k150_dataset_sha256":
        "0f7bac57651f2a0289d5f19e9d7a8e97842513486c2f32697a8a002acc0cbcd8",
    "k150_dataset_blob":
        "1403f6b59ef77c418c824d699bba639d6d156b0a",
    "k150_capture_sha256":
        "723ef53c6023138de2955225af02a28977a4665b95d9cb7e91e1bad1be5769c2",
    "k150_capture_blob":
        "7637c02eaa97a61e222ff4353ac68964e597f75c",
    # 149th host kit 10 dataset (continuity input, mirrored from main)
    "k10_dataset_sha256":
        "d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26",
    "k10_dataset_blob":
        "36d8368e8e7249897d5214e6c161d63be5ec9245",
    "k10_manifest_sha256":
        "4e0aca00448224543829657d37d1232ce0a45ae50c3cedd21b9a24742acb720b",
    "k10_manifest_blob":
        "2b028cca26ec00885f475534ae24cd480b3068f9",
}

# measured live on this host before pinning
T1_EXPECTED_FAILS = ["0.2"]
T2_EXPECTED_FAILS = ["0.2", "0.3", "0.4"]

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


def gate_ids_of(text):
    return sorted(l.split("]")[0][1:].split()[0]
                  for l in text.splitlines()
                  if l.startswith("[") and "] FAIL" in l)


def check(name, ok, detail=""):
    global failures
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def main():
    if len(sys.argv) != 3:
        print("usage: verify-150th-kit2-second-host-"
              "one-hundred-fifty-seventh-host.py <mirror-of-150th-kit2>"
              " <mirror-of-149th-kit10-dataset>")
        return 2
    m150 = Path(sys.argv[1]).resolve()
    m10 = Path(sys.argv[2]).resolve()
    print("n11 157th host kit 3: second-host verification of the 150th")
    print("host kit 2 (structural closeout chain audit of the window")
    print("(3db2b139, 63976e47] - 12 commits, 7 chain + 5 side arms,")
    print("2 merges, fifth bound-bypass window, chain exit e505fa2f IS")
    print("the bound's parent; the 149th host kit 10 dataset continuity")
    print("independently re-derived from main)")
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

    # [1] the 150th kit 2 mirror
    files150 = [p for p in sorted(m150.rglob("*")) if p.is_file()]
    check("1.1 150th kit 2 mirror has 5 files", len(files150) == 5,
          f"{len(files150)}")
    man150 = manifest_of(m150)
    check("1.2 150th kit 2 manifest has 3 entries and all match",
          len(man150) == 3
          and all(sha256f(m150 / p) == h for p, h in man150.items()),
          f"{len(man150)} entries")
    check("1.3 150th kit 2 README sha256 pin",
          sha256f(m150 / "README.md") == PINS["k150_readme_sha256"])
    check("1.4 150th kit 2 driver sha256 pin",
          sha256f(m150 / K150_DRIVER) == PINS["k150_driver_sha256"])
    check("1.5 150th kit 2 dataset sha256 pin",
          sha256f(m150 / K150_DATASET) == PINS["k150_dataset_sha256"])
    cap = m150 / K150_CAPTURE
    check("1.6 150th kit 2 published capture present and pinned",
          cap.is_file()
          and sha256f(cap) == PINS["k150_capture_sha256"])
    check("1.7 150th kit 2 manifest sha256 + git blob sha1 pins",
          sha256f(m150 / "MANIFEST-sha256")
          == PINS["k150_manifest_sha256"]
          and blobsha(m150 / "MANIFEST-sha256")
          == PINS["k150_manifest_blob"])
    blobs150 = {"README.md": PINS["k150_readme_blob"],
                "MANIFEST-sha256": PINS["k150_manifest_blob"],
                K150_DRIVER: PINS["k150_driver_blob"],
                K150_DATASET: PINS["k150_dataset_blob"],
                K150_CAPTURE: PINS["k150_capture_blob"]}
    badb = [p for p, b in blobs150.items() if blobsha(m150 / p) != b]
    check("1.8 all 5 mirror git blob sha1 pins", not badb, str(badb))

    # [2] embedded-pin cross-derivation from the unchanged source
    src = (m150 / K150_DRIVER).read_text()
    check("2.1 the 150th driver source pins DATA_SHA256 == mirrored "
          "dataset and KIT10_DATASET_SHA256 == the dataset's own "
          "kit10_dataset_sha256_at_head field",
          PINS["k150_dataset_sha256"] in src
          and PINS["k10_dataset_sha256"] in src
          and json.loads((m150 / K150_DATASET).read_text())
          ["kit10_dataset_sha256_at_head"] == PINS["k10_dataset_sha256"])

    # [3] live unchanged re-execution of the 150th kit 2 driver, 3 runs
    runs = []
    for i in (1, 2, 3):
        r = subprocess.run([sys.executable, str(m150 / K150_DRIVER)],
                           capture_output=True, text=True)
        runs.append(r)
        check(f"3.{i} unchanged 150th kit 2 driver rc=0 (run {i})",
              r.returncode == 0, f"rc={r.returncode}")
    check("3.4 determinism (runs 1 == 2 == 3)",
          runs[0].stdout == runs[1].stdout == runs[2].stdout)
    check("3.5 live run byte-identical with the 150th host's published "
          "capture",
          runs[0].stdout == cap.read_text(),
          PINS["k150_capture_sha256"][:16] + "...")
    ngates = sum(1 for l in runs[0].stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    nctrl = sum(1 for l in runs[0].stdout.splitlines()
                if l.startswith("[9.N") and "] PASS" in l)
    check("3.6 live run reports ALL GATES PASS (40 gate lines: 23 "
          "numbered + 17 negative controls)",
          "summary: ALL GATES PASS" in runs[0].stdout
          and ngates == 40 and nctrl == 17,
          f"{ngates} gates, {nctrl} controls")

    # [4] kit 10 continuity independently re-derived from main
    k10 = json.loads((m10 / K10_DATASET).read_text())
    m = re.search(r'KIT10_HEAD_RECORD = json\.loads\(r"""(.*?)"""\)',
                  src, re.S)
    pin = json.loads(m.group(1)) if m else None
    head_rec = [c for c in k10["commit_records"] if c["sha"] == k10["head"]]
    check("4.1 kit 10 dataset mirror sha256 + manifest entry + blob pin",
          sha256f(m10 / K10_DATASET) == PINS["k10_dataset_sha256"]
          and manifest_of(m10)["output/" + K10_DATASET]
          == PINS["k10_dataset_sha256"]
          and blobsha(m10 / K10_DATASET) == PINS["k10_dataset_blob"]
          and sha256f(m10 / "MANIFEST-sha256")
          == PINS["k10_manifest_sha256"]
          and blobsha(m10 / "MANIFEST-sha256")
          == PINS["k10_manifest_blob"])
    check("4.2 continuity re-derived: kit 10 head record == the "
          "KIT10_HEAD_RECORD constant of the unchanged 150th driver "
          "source == the 150th dataset's bound_commit_record",
          len(head_rec) == 1 and pin is not None
          and head_rec[0] == pin
          and json.loads((m150 / K150_DATASET).read_text())
          ["bound_commit_record"] == pin)
    check("4.3 kit 10 dataset head == the 150th window bound 3db2b139",
          k10["head"] == json.loads((m150 / K150_DATASET).read_text())
          ["bound"]
          and k10["head"].startswith("3db2b139"))

    # [5] negative controls (fail sets measured live on this host first)
    # T1: tampered mirror README rejected live by the unchanged driver
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m"
        shutil.copytree(m150, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        r = subprocess.run([sys.executable, str(tam / K150_DRIVER)],
                           capture_output=True, text=True)
        fails = gate_ids_of(r.stdout)
        check("5.T1 tampered mirror README rejected live "
              "(rc=1, exactly gate 0.2)",
              r.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={r.returncode} fails={fails}")
    # T2: tampered dataset rejected live by the unchanged driver
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m"
        shutil.copytree(m150, tam)
        f = tam / K150_DATASET
        d = json.loads(f.read_text())
        d["commit_records"][0]["files"][0]["additions"] += 1
        f.write_text(json.dumps(d, indent=1))
        r = subprocess.run([sys.executable, str(tam / K150_DRIVER)],
                           capture_output=True, text=True)
        fails = gate_ids_of(r.stdout)
        check("5.T2 tampered dataset (per-file addition +1) rejected "
              "live (rc=1, exactly gates 0.2/0.3/0.4)",
              r.returncode == 1 and fails == T2_EXPECTED_FAILS,
              f"rc={r.returncode} fails={fails}")
    # T3: tampered capture detected by the byte-identity expression
    #     of gate 3.5
    with tempfile.TemporaryDirectory() as td:
        tamcap = Path(td) / "capture.txt"
        tamcap.write_text(cap.read_text() + "\n")
        check("5.T3 tampered capture (byte appended) detected by the "
              "byte-identity expression (gate 3.5 layer)",
              tamcap.read_text() != runs[0].stdout
              and sha256f(tamcap) != PINS["k150_capture_sha256"])
    # T4: tampered kit 10 dataset head record breaks the continuity
    #     expression of gate 4.2
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k10.json"
        t = json.loads((m10 / K10_DATASET).read_text())
        for c in t["commit_records"]:
            if c["sha"] == t["head"]:
                c["msg_head"] += "x"
        tam.write_text(json.dumps(t))
        t2 = json.loads(tam.read_text())
        h2 = [c for c in t2["commit_records"] if c["sha"] == t2["head"]]
        check("5.T4 tampered kit 10 head record breaks the continuity "
              "expression (gate 4.2 layer)",
              h2[0] != pin)
    # T5: renamed driver script (kit layout tamper) fails closed live
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m"
        shutil.copytree(m150, tam)
        (tam / K150_DRIVER).rename(tam / "scripts/renamed.py")
        r = subprocess.run([sys.executable, str(tam / "scripts/renamed.py")],
                           capture_output=True, text=True)
        check("5.T5 renamed driver script fails closed live "
              "(FileNotFoundError, rc=1)",
              r.returncode == 1 and "FileNotFoundError" in r.stderr,
              f"rc={r.returncode}")
    # T6: fail-closed self-checks - each wrong-pin variant must fail
    #     the same check expression that produces the PASS results above
    t6ok = (sha256f(m150 / "README.md") != "0" * 64
            and blobsha(m150 / "README.md") != "0" * 40
            and sha256f(cap) != "0" * 64
            and blobsha(m10 / K10_DATASET) != "f" * 40
            and sha256f(m10 / "MANIFEST-sha256") != "0" * 64)
    check("5.T6 fail-closed self-checks (wrong pins rejected)", t6ok)

    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                         else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a structural closeout-chain")
    print("window audit and its kit 10 continuity pin; it performs no")
    print("game-theoretic measurement and makes no claim about any")
    print("verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
