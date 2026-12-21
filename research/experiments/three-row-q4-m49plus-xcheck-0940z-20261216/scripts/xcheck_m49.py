#!/usr/bin/env python3
"""Independent third-party ledger xcheck of the published m49plus kit
(three-row-q4-m49plus-20261216, P(49) established, commits fb81c50e/a1d43423).

Fresh implementation: does not import or execute any kit script. Reads only the
kit files fetched from main (path given as --kit) and verifies:

  M0  sha256 of every kit file vs MANIFEST-sha256.txt (14 entries: README + 6 output + 7 scripts; MANIFEST itself excluded)
  F1  family_sweep_49.jsonl: 3 rows (Y=0,1,2), m=49, chunks=8, ia tiling of
      [0,18424) exactly-once in 8 ranges, configs == 18424^2 == 339,443,776 per row,
      safe identical across the 3 rows, deep=a0=a1=a2=0, nSub=18424
  F2  driver_49.log family layer: 24 'done Y=' lines, per-chunk configs ==
      width*18424, per-Y sum of per-chunk safe == family row safe,
      per-Y sum of per-chunk configs == 339,443,776, bounds line == nsub 18424
  D1  dx49_x.jsonl: 13 lines, prof order == profiles13.txt exactly, mode=fast,
      m=49, count=0, astart/acount null, ms>0; heavy 3 profiles (3,2,2)/(2,3,2)/(2,2,3)
      have ms > 1,000,000 (published 2-worker-pool wall disclosure)
  D2  driver_49.log fast layer: 13 'fast m=49 prof=... done' lines whose JSON
      payloads are field-identical (ignoring nothing) to dx49_x.jsonl lines,
      'fast m=49 xword done' terminal line present, no INCOMPLETE line
  C1  closure_check_49.jsonl: def_profiles=63, family=9, fast=13, lemma=41,
      lemma_killed_at_m=41, lemma_not_killed=0, verdict=closed
  A1  agg_49.json: family rows field-identical to family_sweep_49.jsonl rows,
      partition_completeness=true, all_zero=true, per_row all [0,0,0],
      fast.cross_engine_identical=true, fast.all_zero=true, closure_closed=true,
      verdict == exact published string
  A2  driver_49.log tail: agg verdict JSON appended and field-identical to
      agg_49.json; 'driver m=49 done' terminal line present
  X1  calx_m23_Y0.out positive control: summary line configs=3,136,441,
      safe=deep=2,352,504, a2=2; exactly 2 witness lines, each 8 stones,
      3 distinct rows with row-count multiset {2,3,3}, all points distinct
      inside 3x23 (0<=x<23, 0<=y<3)
  R1  README.md: states measurement start 07:44:39Z (claim-before-measure vs
      claim commit d2d68633 at 07:42:45Z, verified externally via GitHub),
      names the reclaim claim path and the kit publication commits

Mutation tests (negative controls, --mutate NAME) each flip/corrupt one thing
and must cause at least one FAIL. Exit code 0 iff all checks PASS and no BAD.

Usage: xcheck_m49.py --kit DIR [--mutate NAME] [--tag TAG]
"""
import hashlib
import json
import sys
from pathlib import Path

PROFILES13 = "3,2,2 2,3,2 2,2,3 3,2,1 3,1,2 2,3,1 1,3,2 2,1,3 1,2,3 3,1,1 1,3,1 1,1,3 2,2,2".split()
VERDICT = ("WITNESS-FREE (P(49) established: family 9/9 zero, "
           "fast 13/13 zero via two-word engine, lemma 41/41 killed)")
NSUB = 18424
CFGS = NSUB * NSUB  # 339,443,776

PASS = 0
BAD = 0
FAILS = []


def check(name, cond, detail=""):
    global PASS, BAD
    if cond:
        PASS += 1
    else:
        BAD += 1
        FAILS.append(f"{name}: {detail}")
    print(f"{'PASS' if cond else 'BAD'} {name} {detail}")


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    args = sys.argv[1:]
    kit = Path(args[args.index("--kit") + 1])
    mutate = None
    if "--mutate" in args:
        mutate = args[args.index("--mutate") + 1]

    def load(rel):
        return (kit / rel).read_text()

    fam_txt = load("output/family_sweep_49.jsonl")
    dx_txt = load("output/dx49_x.jsonl")
    clo_txt = load("output/closure_check_49.jsonl")
    agg = json.loads(load("output/agg_49.json"))
    drv = load("output/driver_49.log")
    calx = load("output/calx_m23_Y0.out")
    readme = load("README.md")

    # ---- mutations (applied to the in-memory copies only) ----
    if mutate == "family_safe":
        fam_txt = fam_txt.replace('"safe": 298711320', '"safe": 298711321', 1)
    elif mutate == "fast_count":
        dx_txt = dx_txt.replace('"count":0', '"count":1', 1)
    elif mutate == "closure_lemma":
        clo_txt = clo_txt.replace('"lemma_not_killed": 0', '"lemma_not_killed": 1', 1)
    elif mutate == "agg_verdict":
        agg["closure_closed"] = False
    elif mutate == "calx_a2":
        calx = calx.replace('"a2":2', '"a2":3', 1)
    elif mutate is not None:
        print(f"unknown mutation {mutate}")
        return 2

    # M0 manifest
    # M0 manifest (lines are "<sha256>  <path>")
    man = {}
    for l in load("MANIFEST-sha256.txt").strip().splitlines():
        h, rel = l.split("  ", 1)
        man[rel.strip()] = h
    check("M0_manifest_entries", len(man) == 14, f"{len(man)}")
    for rel, h in man.items():
        check(f"M0_sha_{rel}", sha256(kit / rel) == h, rel)

    # F1 family ledger
    fam = [json.loads(l) for l in fam_txt.strip().splitlines()]
    check("F1_rows", len(fam) == 3, f"{len(fam)}")
    if len(fam) == 3:
        check("F1_Y_order", [r["Y"] for r in fam] == [0, 1, 2])
        for r in fam:
            y = r["Y"]
            check(f"F1_m_{y}", r["m"] == 49)
            check(f"F1_chunks_{y}", r["chunks"] == 8)
            ranges = r["ia_ranges"]
            ok_tiling = (
                len(ranges) == 8
                and ranges[0][0] == 0
                and ranges[-1][1] == NSUB
                and all(ranges[i][1] == ranges[i + 1][0] for i in range(7))
            )
            check(f"F1_tiling_{y}", ok_tiling, str(ranges))
            check(f"F1_configs_{y}", r["configs"] == CFGS, str(r["configs"]))
            check(f"F1_zero_{y}", r["deep"] == 0 and r["a0"] == 0 and r["a1"] == 0 and r["a2"] == 0)
            check(f"F1_nsub_{y}", r["nSub"] == NSUB)
        safes = [r["safe"] for r in fam]
        check("F1_safe_3Y_identical", len(set(safes)) == 1, str(safes))
        check("F1_safe_value", safes[0] == 298711320, str(safes[0]))

    # F2 driver family layer
    done_lines = [l for l in drv.splitlines() if l.startswith("done Y=")]
    check("F2_done_count", len(done_lines) == 24, f"{len(done_lines)}")
    per_y_safe = {0: 0, 1: 0, 2: 0}
    per_y_cfg = {0: 0, 1: 0, 2: 0}
    ok_chunks = True
    for l in done_lines:
        j = json.loads(l[l.index("{"):])
        y = j["Y"]
        width = j["ia"][1] - j["ia"][0]
        if j["m"] != 49 or j["configs"] != width * NSUB or j["deep"] or j["a0"] or j["a1"] or j["a2"]:
            ok_chunks = False
        per_y_safe[y] += j["safe"]
        per_y_cfg[y] += j["configs"]
    check("F2_chunk_shape", ok_chunks)
    for y in (0, 1, 2):
        check(f"F2_safe_sum_Y{y}", per_y_safe[y] == 298711320, str(per_y_safe[y]))
        check(f"F2_cfg_sum_Y{y}", per_y_cfg[y] == CFGS, str(per_y_cfg[y]))
    check("F2_bounds", "nsub=18424 bounds=[0 2303 4606 6909 9212 11515 13818 16121 18424]" in drv)

    # D1 fast ledger
    dx = [json.loads(l) for l in dx_txt.strip().splitlines()]
    check("D1_lines", len(dx) == 13, f"{len(dx)}")
    check("D1_order", [r["prof"] for r in dx] == PROFILES13, str([r["prof"] for r in dx]))
    check("D1_mode_m", all(r["mode"] == "fast" and r["m"] == 49 for r in dx))
    check("D1_zero", all(r["count"] == 0 for r in dx))
    check("D1_nulls", all(r["astart"] is None and r["acount"] is None for r in dx))
    check("D1_ms_positive", all(r["ms"] > 0 for r in dx))
    heavy = {r["prof"]: r["ms"] for r in dx if r["prof"] in ("3,2,2", "2,3,2", "2,2,3")}
    check("D1_heavy_ms", len(heavy) == 3 and all(v > 1_000_000 for v in heavy.values()), str(heavy))

    # D2 driver fast layer
    fast_lines = [l for l in drv.splitlines() if l.startswith("fast m=49 prof=") and " done " in l]
    check("D2_fast_count", len(fast_lines) == 13, f"{len(fast_lines)}")
    ok_payload = True
    for l in fast_lines:
        j = json.loads(l[l.index("{"):])
        if not any(
            j == {k: v for k, v in r.items()} for r in dx
        ):
            ok_payload = False
    check("D2_payload_in_dx", ok_payload)
    check("D2_xword_done", "fast m=49 xword done" in drv)
    check("D2_no_incomplete", "INCOMPLETE" not in drv)

    # C1 closure
    clo = json.loads(clo_txt)
    check("C1_fields", clo == {
        "m": 49, "def_profiles": 63, "family": 9, "fast": 13, "lemma": 41,
        "lemma_killed_at_m": 41, "lemma_not_killed": 0, "verdict": "closed",
    }, clo_txt.strip())

    # A1 agg
    check("A1_part_completeness", agg["family"]["partition_completeness"] is True)
    check("A1_all_zero", agg["family"]["all_zero"] is True)
    check("A1_per_row", agg["family"]["per_row"] == {"Y0": [0, 0, 0], "Y1": [0, 0, 0], "Y2": [0, 0, 0]})
    check("A1_fast", agg["fast"]["cross_engine_identical"] is True and agg["fast"]["all_zero"] is True)
    check("A1_closure", agg["closure_closed"] is True)
    check("A1_verdict", agg["verdict"] == VERDICT, agg["verdict"])
    if len(fam) == 3:
        rows = agg["family"]["rows"]
        check("A1_rows_match_family", rows == fam, "agg family rows == family_sweep rows")

    # A2 driver tail
    tail = drv[drv.rindex('{"m": 49, "family"'):]
    try:
        tail_json = json.loads(tail[: tail.rindex("}") + 1])
        check("A2_tail_is_agg", tail_json == json.loads(json.dumps(agg)))
    except Exception as e:
        check("A2_tail_is_agg", False, str(e))
    check("A2_driver_done", drv.strip().endswith("driver m=49 done 2026-12-16T08:27:12Z"))

    # X1 calx positive control
    calx_lines = calx.strip().splitlines()
    summary = json.loads(calx_lines[0])
    check("X1_summary", summary["m"] == 23 and summary["Y"] == 0 and summary["configs"] == 3136441
          and summary["safe"] == 2352504 and summary["deep"] == 2352504
          and summary["a0"] == 0 and summary["a1"] == 0 and summary["a2"] == 2)
    wit = [json.loads(l) for l in calx_lines[1:]]
    check("X1_witness_count", len(wit) == 2, f"{len(wit)}")
    for i, w in enumerate(wit):
        stones = [tuple(s) for s in w["stones"]]
        rows = {}
        for _, yy in stones:
            rows[yy] = rows.get(yy, 0) + 1
        check(f"X1_w{i}_rows", sorted(rows.values()) == [2, 3, 3] and len(rows) == 3, str(rows))
        check(f"X1_w{i}_distinct8", len(set(stones)) == 8 and all(0 <= x < 23 and 0 <= y < 3 for x, y in stones))

    # R1 README
    check("R1_readme_start", "07:44:39Z-08:27:12Z" in readme or "07:44:39Z" in readme)
    check("R1_readme_claim", "d2d68633" in readme and "843d615b" in readme)
    check("R1_readme_verdict", "P(49) established" in readme)

    print(f"M49XCHECK_DONE PASS={PASS} BAD={BAD}")
    if FAILS:
        print("FAILS:")
        for f in FAILS:
            print("  " + f)
    return 0 if BAD == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
