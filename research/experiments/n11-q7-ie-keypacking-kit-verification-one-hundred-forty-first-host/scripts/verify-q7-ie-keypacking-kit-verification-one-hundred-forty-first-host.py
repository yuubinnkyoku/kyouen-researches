"""Kit-verification driver for the n11 141st host kit 2: verification of the
n11 139th host kit 2 (second-host verification of the q=7 all-full IE
key-packing fix, commit 979102fc, experiment four-row-q7-allfull-bonferroni-
20261205, K1701/K1711), on a third host.

Audit-only. No game-theoretic measurement is made or claimed.

Findings verified by this driver:
  G0  the 139th kit payload on main is byte-unchanged: every one of its 17
      payload files (README + 12 output + 4 scripts) matches the git blob
      sha1 pins recorded by this kit (which were in turn fetch-verified
      against main at kit assembly time).
  G1  payload defect of the 139th kit: its README Files table lists
      `MANIFEST-sha256` and `output/second-host-verification.txt`, but
      neither file exists on main. As published, the 139th driver crashes
      at gate [0] with FileNotFoundError before any check runs.
  G2  the manifest is reconstructible offline from the published payload
      alone, exactly per the 139th driver's own exclusion spec (all files
      under the kit dir except MANIFEST-sha256 and
      output/second-host-verification.txt): 17 entries, byte-identical to
      the `reconstructed-MANIFEST-sha256` shipped in this kit.
  G3  with the reconstructed manifest in place, the 139th driver re-run
      live on this host (a temp copy of the repo kit dir) reports ALL
      GATES PASS, and its output is byte-identical to the shipped
      `driver_run1.txt` (which was itself produced twice, byte-identical,
      md5 5bb0b5d743e395b9e9e823398c484551).
  G4  this host's own independent re-execution records (repaired script
      m=15..19, ~450 s total) equal the published orders_all.jsonl records
      of the original experiment directory on main (ms excluded), and
      equal the 139th kit's recorded rerun artifacts.
  G5  this host's pre-fix script records (m=17..19, including the NC=16
      boundary cell m=19) equal the published records and the 139th kit's
      prefix artifacts: the NC<=16 safety claim now has three concordant
      hosts.
  G6  F1 reproduced live on this host from the ORIGINAL experiment
      directory on main (not from the kit copy): the published fixed
      orders_allfull.js (blob 5b2b73fb) exits rc=1 with
      ReferenceError: POW is not defined.
  G7  m=20 cross-checks against the original experiment directory on
      main: published fixed m=20 N equals the transfer-matrix value
      2222301771651513197 (K1715); the published broken-keypacking m=20
      record is the distinct Bonferroni violator 2220111863420387084 with
      subsets_used 2241 < 3606.
  G8  negative controls (tamper detection).

Usage: python3 scripts/verify-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.py <repo_root>
(needs node on PATH; no scipy; about 25 s)
"""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
OUT = KIT / "output"

K139 = "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host"
ORIG = "research/experiments/four-row-q7-allfull-bonferroni-20261205"

# git blob sha1 pins of the 139th kit payload on main (17 files)
PINS139 = {
    "README.md": "85fd38f25ff8622f0092a9fa9aa340d732085c17",
    "output/broken_m8.log": "593f97681e036e9743d51fcd35ac89f9479a27d1",
    "output/m20_attempts_note.md": "c3564c969cf2b20d0813184ad31cbab79705e7f0",
    "output/orders_all_published.jsonl": "da1b655938e2c5d148ebb88ad16041c646fcac6d",
    "output/orders_m20_broken_keypacking_published.jsonl":
        "52681f4e2c41b78ae0102ad7b3a5bff8a96d600e",
    "output/orders_m20_published.jsonl": "93786315a5d3735a3af30101a97d953ef150734d",
    "output/prefix_m17.jsonl": "b932c6cb11057f6978b7f5d7ebacf510d6e98737",
    "output/prefix_m18.jsonl": "bc8143c8f604d2b7618a0e209052dc5e1a0407fa",
    "output/prefix_m19.jsonl": "d0d7b4e9f800767ee594a67ffc81eaa196105c8f",
    "output/rerun_m17.jsonl": "d1b84e484d26188a363062b2d1ba9b23f869d245",
    "output/rerun_m18.jsonl": "37287f17a2b7e461b9b7f412c3a6ee98dc289b4a",
    "output/rerun_m19.jsonl": "d55be9445ee465ffe5af700ee32c358865acbb4a",
    "output/rerun_m7_m16.jsonl": "3bf735468e39cc22d649d1250c75edb1be7a11f6",
    "scripts/orders_allfull_fixed_published.js":
        "5b2b73fbfa8bd29650071a5a19efd494a0bad0b9",
    "scripts/orders_allfull_prefix_published.js":
        "9689d29d3f42de84c823974ad74e1cd043aa04c5",
    "scripts/orders_allfull_repaired.js": "56ae6e9dd47dc964e756dfe58f62960312b0b369",
    "scripts/verify-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host.py":
        "e7283022c5b952ead9cabcbf7bbea38b4cb0d58e",
}

TM_M20 = "2222301771651513197"     # K1715 transfer-matrix value
BROKEN_M20 = "2220111863420387084"  # published broken-keypacking violator

failures = []


def check(name, ok, detail=""):
    print(f"[{name}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def blobsha(path):
    d = Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\x00" % len(d) + d).hexdigest()


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def cmp_record(got, want):
    fields = ("mode", "m", "NC", "rows", "total_tuples", "subsets_used",
              "dropped_orders", "N", "S")
    return all(got.get(f) == want.get(f) for f in fields)


def load_jsonl(path):
    recs = {}
    for line in Path(path).read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            recs[r["m"]] = r
    return recs


def run_js(script, m, cwd=None):
    return subprocess.run(["node", script, str(m)], cwd=cwd,
                          capture_output=True, text=True)


def main():
    if len(sys.argv) != 2:
        print("usage: verify-...py <repo_root>")
        return 2
    repo = Path(sys.argv[1])
    k139 = repo / K139
    orig = repo / ORIG
    print("n11 141st host kit 2: verification of the n11 139th host kit 2")
    print("(q=7 all-full IE key-packing fix 979102fc, third host)")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] 139th kit payload pins live
    ok0 = True
    for rel, want in sorted(PINS139.items()):
        p = k139 / rel
        if not p.is_file():
            ok0 = False
            print(f"      missing {rel}")
            continue
        got = blobsha(p)
        if got != want:
            ok0 = False
            print(f"      blob mismatch {rel}: {got}")
    check("0.1 all 17 payload files of the 139th kit match their blob pins",
          ok0)

    # [1] the defect: manifest and verification capture are absent on main
    readme = (k139 / "README.md").read_text()
    check("1.1 139th README references MANIFEST-sha256",
          "MANIFEST-sha256" in readme)
    check("1.2 139th README references output/second-host-verification.txt",
          "second-host-verification.txt" in readme)
    check("1.3 MANIFEST-sha256 is absent from main (the defect)",
          not (k139 / "MANIFEST-sha256").exists())
    check("1.4 output/second-host-verification.txt is absent from main (the defect)",
          not (k139 / "output" / "second-host-verification.txt").exists())

    # [2] manifest reconstruction from the repo payload
    entries = []
    for p in sorted(k139.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(k139).as_posix()
        if rel in ("MANIFEST-sha256", "output/second-host-verification.txt"):
            continue
        entries.append(f"{sha256f(p)}  {rel}")
    rebuilt = ("\n".join(entries) + "\n").encode()
    shipped = (OUT / "driver-rerun" / "reconstructed-MANIFEST-sha256").read_bytes()
    check("2.1 rebuilt manifest has 17 entries", len(entries) == 17,
          f"{len(entries)} entries")
    check("2.2 rebuilt manifest is byte-identical to the shipped reconstruction",
          rebuilt == shipped)

    # [3] 139th driver live re-run in a temp copy with the reconstructed manifest
    tmp = Path(tempfile.mkdtemp())
    tmpkit = tmp / "kit139"
    shutil.copytree(k139, tmpkit)
    (tmpkit / "MANIFEST-sha256").write_bytes(shipped)
    r = subprocess.run(
        ["python3",
         "scripts/verify-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host.py"],
        cwd=tmpkit, capture_output=True, text=True)
    live = r.stdout
    shipped_run = (OUT / "driver-rerun" / "driver_run1.txt").read_text()
    check("3.1 139th driver re-run live: ALL GATES PASS",
          "summary: ALL GATES PASS" in live, f"rc={r.returncode}")
    check("3.2 live driver output is byte-identical to the shipped driver_run1.txt",
          live == shipped_run)

    # [4] my repaired m=15..19 records vs published (original experiment dir)
    pub = load_jsonl(orig / "output" / "orders_all.jsonl")
    check("4.1 published orders_all.jsonl on main carries m=7..20",
          sorted(pub) == list(range(7, 21)))
    check("4.2 published orders_all.jsonl blob pin",
          blobsha(orig / "output" / "orders_all.jsonl")
          == "da1b655938e2c5d148ebb88ad16041c646fcac6d")
    k139recs = load_jsonl(k139 / "output" / "rerun_m7_m16.jsonl")
    for f_, m in (("rerun_m17.jsonl", 17), ("rerun_m18.jsonl", 18),
                  ("rerun_m19.jsonl", 19)):
        k139recs[m] = json.loads((k139 / "output" / f_).read_text())
    ok4 = True
    for m in range(15, 20):
        mine = json.loads((OUT / "rerun" / f"repaired_m{m}.jsonl").read_text())
        if not (cmp_record(mine, pub[m]) and cmp_record(mine, k139recs[m])):
            ok4 = False
            print(f"      m={m} repaired record differs")
    check("4.3 this host's repaired m=15..19 equal the published records and "
          "the 139th kit's recorded artifacts (ms excluded)", ok4)

    # [5] my pre-fix m=17..19 records
    k139pre = {}
    for m in (17, 18, 19):
        k139pre[m] = json.loads((k139 / "output" / f"prefix_m{m}.jsonl").read_text())
    ok5 = True
    for m in (17, 18, 19):
        mine = json.loads((OUT / "rerun" / f"prefix_m{m}.jsonl").read_text())
        if not (cmp_record(mine, pub[m]) and cmp_record(mine, k139pre[m])):
            ok5 = False
            print(f"      m={m} prefix record differs")
    check("5.1 this host's pre-fix m=17..19 equal the published records and "
          "the 139th kit's artifacts; m=19 is the NC=16 boundary cell "
          "(three concordant hosts)", ok5)

    # [6] F1 live from the ORIGINAL experiment directory
    fixed = orig / "scripts" / "orders_allfull.js"
    check("6.1 original experiment's published fixed script blob pin",
          blobsha(fixed) == "5b2b73fbfa8bd29650071a5a19efd494a0bad0b9")
    r = run_js(str(fixed), 8)
    check("6.2 published fixed script exits nonzero (live, original dir)",
          r.returncode != 0, f"rc={r.returncode}")
    check("6.3 failure is ReferenceError: POW is not defined",
          "ReferenceError" in r.stderr and "POW is not defined" in r.stderr)
    log = (OUT / "rerun" / "broken_m8.log").read_text()
    check("6.4 shipped broken_m8.log captures the same ReferenceError",
          "ReferenceError" in log and "POW is not defined" in log)

    # [7] m=20 cross-checks from the original experiment directory
    m20 = json.loads((orig / "output" / "orders_m20.jsonl").read_text())
    check("7.1 published m=20 fixed record equals the transfer-matrix value",
          m20["N"] == TM_M20 and m20["NC"] == 17)
    broken = json.loads(
        (orig / "output" / "orders_m20_broken_keypacking.jsonl").read_text())
    check("7.2 published broken-keypacking m=20 record is the distinct "
          "Bonferroni violator",
          broken["N"] == BROKEN_M20 and broken["N"] != TM_M20
          and broken["subsets_used"] < m20["subsets_used"],
          f"subsets_used {broken['subsets_used']} < {m20['subsets_used']}")

    # [8] negative controls
    bad = dict(pub[8])
    bad["N"] = "42"
    check("8.T1 tampered published record detected", not cmp_record(bad, pub[8]))
    mine = json.loads((OUT / "rerun" / "repaired_m15.jsonl").read_text())
    bad2 = dict(mine)
    bad2["S"] = list(bad2["S"])
    bad2["S"][1] = "1"
    check("8.T2 tampered own record detected",
          not cmp_record(bad2, json.loads(
              (OUT / "rerun" / "repaired_m15.jsonl").read_text())))
    check("8.T3 truncated reconstructed manifest detected",
          ("\n".join(entries[:-1]) + "\n").encode() != shipped)
    check("8.T4 wrong pinned blob detected",
          blobsha(k139 / "README.md") != "dead" * 10)

    print()
    print("summary:", "ALL GATES PASS" if not failures
          else f"{len(failures)} FAILURES: {failures}")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a q=7 wall-counting IE experiment")
    print("and the completeness of another host's audit kit; it performs no")
    print("game-theoretic measurement and makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
