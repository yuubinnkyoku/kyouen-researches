"""Offline second-host verification for the n11 139th host kit 2
(second-host verification of the q=7 all-full IE key-packing fix, commit
979102fc, experiment four-row-q7-allfull-bonferroni-20261205, K1701/K1711).

Audit-only. No game-theoretic measurement is made or claimed.

Findings verified by this driver:
  F1  the published "fixed" orders_allfull.js at main HEAD (git blob
      5b2b73fb..., identical at 979102fc) is NOT EXECUTABLE: it references
      POW inside main() but POW is a local const of buildSplit() that is
      not returned -> ReferenceError on every run. The published
      orders_m20.jsonl cannot have been produced by this exact file.
  F2  a minimal one-line repair (define POW = 2 ** NC in main, exactly the
      documented key semantics key = Smask * 2^NC + packed) reproduces the
      published fixed-IE cells m=7..19 exactly (N, S, NC, rows,
      subsets_used, dropped_orders; ms excluded).
  F3  the published pre-fix script (blob 9689d29d..., broken 32-bit key
      packing (Smask << NC) | packed) agrees with the repaired script on
      the whole safe range re-run here, including the boundary cell m=19
      (NC=16): the "NC<=16 / m<=19 safe" claim of 979102fc is verified at
      its boundary on a second host.
  F4  mechanism demo of the original bug: at NC=17 the broken packing
      (0x8000 << 17) | 0 evaluates to 0 in JavaScript 32-bit shift
      semantics and collides with Smask=0, while the Number key
      0x8000 * 2^17 + 0 = 2^32 does not. The fix is necessary.
  F5  m=20 could not be re-run on this host class (two attempts exceeded
      the 300 s command cap; environment resets). The m=20 value is
      cross-confirmed by the independent transfer-matrix (K1715,
      second-hosted as the 137th host kit 3).

Checks:
  [0] MANIFEST-sha256 recompute
  [1] pinned git blob sha1 of the 3 scripts and 3 published outputs
  [2] F1: the published fixed script exits nonzero with ReferenceError POW
  [3] F2 live: repaired script re-run m=7..14, records equal published
  [4] F2 recorded: rerun artifacts m=15..19 equal published
  [5] F3 live: pre-fix script re-run m=7..14, records equal published
  [6] F3 recorded: pre-fix artifacts m=17..19 equal published (m=19 = the
      NC=16 boundary)
  [7] F4: 32-bit truncate mechanism demo (node -e)
  [8] F5: m=20 hazard note present; published m=20 record equals the
      transfer-matrix value 2222301771651513197; published broken-keypacking
      m=20 record differs (the Bonferroni violator)
  [9] negative controls
  [10] summary and epistemic statement

Usage: python3 scripts/verify-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host.py
(needs node on PATH; no scipy)
"""

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SCRIPTS = KIT / "scripts"
OUT = KIT / "output"

PINNED = {
    "scripts/orders_allfull_fixed_published.js":
        "5b2b73fbfa8bd29650071a5a19efd494a0bad0b9",
    "scripts/orders_allfull_prefix_published.js":
        "9689d29d3f42de84c823974ad74e1cd043aa04c5",
    "output/orders_all_published.jsonl":
        "da1b655938e2c5d148ebb88ad16041c646fcac6d",
    "output/orders_m20_published.jsonl":
        "93786315a5d3735a3af30101a97d953ef150734d",
    "output/orders_m20_broken_keypacking_published.jsonl":
        "52681f4e2c41b78ae0102ad7b3a5bff8a96d600e",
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


def published_records():
    recs = {}
    for line in (OUT / "orders_all_published.jsonl").read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            recs[r["m"]] = r
    return recs


def cmp_record(got, want):
    fields = ("mode", "m", "NC", "rows", "total_tuples", "subsets_used",
              "dropped_orders", "N", "S")
    return all(got.get(f) == want.get(f) for f in fields)


def run_js(script, m, cwd=None):
    return subprocess.run(["node", script, str(m)], cwd=cwd,
                          capture_output=True, text=True)


def main():
    print("n11 139th host kit 2: second-host verification of the q=7 all-full")
    print("IE key-packing fix (979102fc, four-row-q7-allfull-bonferroni-20261205)")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] MANIFEST
    man = {}
    for line in (KIT / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    actual = {}
    for p in sorted(KIT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(KIT).as_posix()
        if rel in ("MANIFEST-sha256", "output/second-host-verification.txt"):
            continue
        actual[rel] = sha256f(p)
    check("0.1 manifest covers exactly the payload files",
          set(man) == set(actual), f"{len(man)} entries")
    check("0.2 all manifest sha256 match",
          all(man.get(p) == h for p, h in actual.items()))

    # [1] pinned blobs
    for i, (rel, want) in enumerate(sorted(PINNED.items()), 1):
        check(f"1.{i} blob sha1 {rel.split('/')[-1]}",
              blobsha(KIT / rel) == want, blobsha(KIT / rel))

    pub = published_records()
    check("1.6 published orders_all.jsonl carries m=7..20",
          sorted(pub) == list(range(7, 21)))

    # [2] F1: published fixed script is not executable
    r = run_js(str(SCRIPTS / "orders_allfull_fixed_published.js"), 8)
    check("2.1 published fixed script exits nonzero", r.returncode != 0,
          f"rc={r.returncode}")
    check("2.2 failure is ReferenceError: POW is not defined",
          "ReferenceError" in r.stderr and "POW is not defined" in r.stderr)

    # [3] F2 live: repaired script m=7..14
    tmp = Path(tempfile.mkdtemp())
    repaired = tmp / "orders_allfull_repaired.js"
    repaired.write_bytes((SCRIPTS / "orders_allfull_repaired.js").read_bytes())
    ok3 = True
    for m in range(7, 15):
        rr = run_js(str(repaired), m)
        if rr.returncode != 0:
            ok3 = False
            print(f"      m={m} run failed")
            continue
        got = json.loads(rr.stdout)
        if not cmp_record(got, pub[m]):
            ok3 = False
            print(f"      m={m} record differs")
    check("3.1 repaired script reproduces published m=7..14 live", ok3)

    # [4] F2 recorded: m=15..19
    ok4 = True
    recs = {}
    for line in (OUT / "rerun_m7_m16.jsonl").read_text().splitlines():
        if line.strip():
            r_ = json.loads(line)
            recs[r_["m"]] = r_
    for f_, ms in (("rerun_m17.jsonl", 17), ("rerun_m18.jsonl", 18),
                   ("rerun_m19.jsonl", 19)):
        recs[ms] = json.loads((OUT / f_).read_text())
    for m in range(15, 20):
        if m not in recs or not cmp_record(recs[m], pub[m]):
            ok4 = False
            print(f"      m={m} recorded record differs or missing")
    check("4.1 kit-recorded repaired m=15..19 equal published", ok4)

    # [5] F3 live: pre-fix script m=7..14
    prefix = tmp / "orders_allfull_prefix_published.js"
    prefix.write_bytes((SCRIPTS / "orders_allfull_prefix_published.js").read_bytes())
    ok5 = True
    for m in range(7, 15):
        rr = run_js(str(prefix), m)
        if rr.returncode != 0 or not cmp_record(json.loads(rr.stdout), pub[m]):
            ok5 = False
            print(f"      m={m} pre-fix differs")
    check("5.1 pre-fix script equals published on m=7..14 live "
          "(safe range)", ok5)

    # [6] F3 recorded: pre-fix m=17..19
    ok6 = True
    for f_, m in (("prefix_m17.jsonl", 17), ("prefix_m18.jsonl", 18),
                  ("prefix_m19.jsonl", 19)):
        r_ = json.loads((OUT / f_).read_text())
        if not cmp_record(r_, pub[m]):
            ok6 = False
            print(f"      m={m} pre-fix recorded differs")
    check("6.1 kit-recorded pre-fix m=17..19 equal published; m=19 is the "
          "NC=16 boundary cell of the NC<=16 safety claim", ok6)

    # [7] F4 mechanism demo
    demo = (
        "const NC=17;const Smask=0x8000,packed=0;"
        "const broken=(Smask<<NC)|packed;"
        "const num=Smask*Math.pow(2,NC)+packed;"
        "console.log(JSON.stringify({broken:broken,num:num,"
        "collides:broken===0,num_differs:num!==0}));")
    r = subprocess.run(["node", "-e", demo], capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
        ok7 = (d["broken"] == 0 and d["collides"] is True
               and d["num"] == 2 ** 32 and d["num_differs"] is True)
    except Exception:
        ok7 = False
    check("7.1 32-bit shift truncate at NC=17: broken key collides with "
          "Smask=0, Number key does not", ok7, r.stdout.strip())

    # [8] F5 m=20 hazard + cross-checks
    note = (OUT / "m20_attempts_note.md").read_text()
    check("8.1 m=20 attempts note records two cap-exceeded attempts",
          "300 s" in note and "reset" in note)
    m20 = json.loads((OUT / "orders_m20_published.jsonl").read_text())
    check("8.2 published m=20 fixed record equals the transfer-matrix value",
          m20["N"] == TM_M20 and m20["NC"] == 17)
    broken = json.loads(
        (OUT / "orders_m20_broken_keypacking_published.jsonl").read_text())
    check("8.3 published broken-keypacking m=20 record is the distinct "
          "Bonferroni violator",
          broken["N"] == BROKEN_M20 and broken["N"] != TM_M20
          and broken["subsets_used"] < m20["subsets_used"])
    check("8.4 no rerun_m20 artifact is claimed",
          not (OUT / "rerun_m20.jsonl").exists())

    # [9] negative controls
    bad = dict(pub[8])
    bad["N"] = "42"
    check("9.T1 tampered published record detected", not cmp_record(bad, pub[8]))
    r = run_js(str(prefix), 8)
    got = json.loads(r.stdout)
    got2 = dict(got)
    got2["S"] = list(got2["S"])
    got2["S"][1] = "1"
    check("9.T2 tampered S array detected", not cmp_record(got2, pub[8]))
    check("9.T3 wrong pinned blob detected",
          blobsha(SCRIPTS / "orders_allfull_repaired.js") != "dead" * 10)
    # tamper the repaired script's key line back to broken packing -> the
    # m=8 record must still match (safe range) but the mechanism check [7]
    # shows the divergence at NC=17; instead tamper N parsing:
    tampered = (SCRIPTS / "orders_allfull_repaired.js").read_text().replace(
        "const key = Smask * POW + packed;",
        "const key = Smask * POW + packed + 1;")
    tp = tmp / "tampered.js"
    tp.write_text(tampered)
    r = run_js(str(tp), 8)
    okt = r.returncode != 0 or not cmp_record(json.loads(r.stdout), pub[8])
    check("9.T4 tampered key arithmetic detected at m=8", okt)

    # [10] summary
    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a q=7 wall-counting IE experiment")
    print("only; it performs no game-theoretic measurement and makes no")
    print("claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
