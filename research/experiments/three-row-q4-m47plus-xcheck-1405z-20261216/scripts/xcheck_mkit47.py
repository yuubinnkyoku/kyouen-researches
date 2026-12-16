#!/usr/bin/env python3
"""m=47-adapted third-party ledger xcheck for the three-row-q4 m47plus kit
(family 9 / fast 13 / lemma 41 enumeration-closure sweep, P(47) established).

Derived from the published parameterized checker xcheck_mkit.py
(three-row-q4-m48plus-xcheck-0940z-20261216, sha256 cf1de1d9...) with four
disclosed hunks (FIX-A/FIX-B/FIX-C/NEW-D, each marked inline):

  FIX-A  bounds formula: last bound is NSUB (driver formula), not
         min(8*step, NSUB). The published formula is wrong whenever
         NSUB % 8 != 0 (m=47: 16208 != 16215; m=57: 29256 != 29260);
         m=48/49 (NSUB % 8 == 0) masked the bug.
  FIX-B  F1_zero_y requires a0/a1/a2 == 0 (witness counts) and no longer
         requires deep == 0: deep is an engine partial count and m=47
         publishes Y1 deep=12 (kit README observation).
  FIX-C  F2 chunk shape drops the deep term (same reason as FIX-B).
  NEW-D  F2_deep_sum_Yy: driver-log per-chunk deep sums must equal the
         family-row deep value (new check, stronger than the published
         checker for the deep != 0 case).

Layers:
  M0  sha256 of every kit file vs MANIFEST-sha256.txt
  F1  family_sweep_M.jsonl: 3 rows, 8-chunk ia tiling of [0,NSUB), configs == NSUB^2,
      safe identical across rows, a0/a1/a2 = 0
  F2  driver_M.log family layer: 24 'done Y=' lines, per-chunk configs == width*NSUB,
      per-Y safe/configs/deep sums == family row values, bounds line
  D1  dxM_x.jsonl: 13 lines in profiles13.txt order, mode=fast, m=M, count=0,
      heavy 3 profiles above --heavy-ms-min
  D2  driver fast layer (pool: 13 payload lines matching dxM_x.jsonl; gen: xword done)
  C1  closure_check_M.jsonl: 8 exact fields, verdict closed
  A1  agg_M.json: rows == family rows, partition_completeness, all_zero, per_row zeros,
      closure_closed, exact verdict string
  A2  driver tail == agg JSON, terminal done line
  X1  calx_m23_Y0.out positive control (summary fields, 2 witnesses, 8 stones,
      row multiset {2,3,3}, in-board)
  R1  README mentions P(M) established

Usage: xcheck_mkit47.py --kit DIR --m 47 --driver pool --heavy-ms-min N
       [--mutate NAME]
"""
import hashlib
import json
import sys
from math import comb
from pathlib import Path

PROFILES13 = "3,2,2 2,3,2 2,2,3 3,2,1 3,1,2 2,3,1 1,3,2 2,1,3 1,2,3 3,1,1 1,3,1 1,1,3 2,2,2".split()

PASS = 0
BAD = 0
FAILS = []


def check(name, cond, detail=""):
    global PASS, BAD
    print(f"{'PASS' if cond else 'BAD'} {name} {detail}")
    if cond:
        PASS += 1
    else:
        BAD += 1
        FAILS.append(name)


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    args = sys.argv[1:]

    def arg(k, d=None):
        return args[args.index(k) + 1] if k in args else d

    kit = Path(arg("--kit"))
    M = int(arg("--m"))
    drvtype = arg("--driver")
    heavy_min = int(arg("--heavy-ms-min"))
    mutate = arg("--mutate")

    NSUB = comb(M, 3)
    CFGS = NSUB * NSUB
    step = NSUB // 8
    # FIX-A (1405z, disclosed): published formula [min(i*step, NSUB) for i in range(9)]
    # sets the 9th bound to min(8*step, NSUB), which != NSUB whenever NSUB % 8 != 0
    # (m=47: 16208 != 16215; also m=57: 29256 != 29260). The published drivers
    # (sweepNN.sh / driver_gen.sh) append N as the last bound. Match the driver
    # formula: 8 interior bounds + final NSUB.
    bounds = [min(i * step, NSUB) for i in range(8)] + [NSUB]

    def load(rel):
        return (kit / rel).read_text()

    fam_txt = load(f"output/family_sweep_{M}.jsonl")
    dx_txt = load(f"output/dx{M}_x.jsonl")
    clo_txt = load(f"output/closure_check_{M}.jsonl")
    agg = json.loads(load(f"output/agg_{M}.json"))
    drv = load(f"output/driver_{M}.log")
    calx = load("output/calx_m23_Y0.out")
    readme = load("README.md")
    verdict = f"WITNESS-FREE (P({M}) established: family 9/9 zero, fast 13/13 zero via two-word engine, lemma 41/41 killed)"

    if mutate == "family_safe":
        fam_txt = fam_txt.replace('"safe": ', '"safe": 1', 0)  # no-op guard
        import re
        fam_txt = re.sub(r'"safe": (\d+)', lambda m_: f'"safe": {int(m_.group(1)) + 1}', fam_txt, count=1)
    elif mutate == "fast_count":
        dx_txt = dx_txt.replace('"count":0', '"count":1', 1)
    elif mutate == "closure_lemma":
        clo_txt = clo_txt.replace('"lemma_not_killed": 0', '"lemma_not_killed": 1', 1)
    elif mutate == "agg_verdict":
        agg["closure_closed"] = False
    elif mutate == "calx_a2":
        calx = calx.replace('"a2":2', '"a2":3', 1)
    elif mutate:
        print(f"unknown mutation {mutate}")
        return 2

    # M0
    man = {}
    for l in load("MANIFEST-sha256.txt").strip().splitlines():
        h, rel = l.split("  ", 1)
        man[rel.strip()] = h
    check("M0_manifest_entries", len(man) == 14, f"{len(man)}")
    for rel, h in man.items():
        check(f"M0_sha_{rel}", sha256(kit / rel) == h, rel)

    # F1
    fam = [json.loads(l) for l in fam_txt.strip().splitlines()]
    check("F1_rows", len(fam) == 3, f"{len(fam)}")
    if len(fam) == 3:
        check("F1_Y_order", [r["Y"] for r in fam] == [0, 1, 2])
        for r in fam:
            y = r["Y"]
            ranges = r["ia_ranges"]
            ok_tiling = (
                len(ranges) == 8
                and ranges[0][0] == 0
                and ranges[-1][1] == NSUB
                and all(ranges[i][1] == ranges[i + 1][0] for i in range(7))
                and [rr[0] for rr in ranges] == bounds[:8]
            )
            check(f"F1_tiling_{y}", ok_tiling, str(ranges))
            check(f"F1_m_{y}", r["m"] == M)
            check(f"F1_chunks_{y}", r["chunks"] == 8)
            check(f"F1_configs_{y}", r["configs"] == CFGS, str(r["configs"]))
            # FIX-B (1405z, disclosed): deep is an engine partial count, not a
            # witness count; m=47 publishes Y1 deep=12 (README observation).
            # Witness semantics live in a0/a1/a2. Require a0/a1/a2 == 0 only,
            # and cross-check the family-row deep value against the driver-log
            # per-chunk deep sums in F2 (F2_deep_sum_Yy, new checks).
            check(f"F1_zero_{y}", r["a0"] == 0 and r["a1"] == 0 and r["a2"] == 0)
            check(f"F1_nsub_{y}", r["nSub"] == NSUB)
        safes = [r["safe"] for r in fam]
        check("F1_safe_3Y_identical", len(set(safes)) == 1, str(safes))

    # F2
    done_lines = [l for l in drv.splitlines() if l.startswith("done Y=")]
    check("F2_done_count", len(done_lines) == 24, f"{len(done_lines)}")
    per_y_safe = {0: 0, 1: 0, 2: 0}
    per_y_cfg = {0: 0, 1: 0, 2: 0}
    per_y_deep = {0: 0, 1: 0, 2: 0}
    ok_chunks = True
    for l in done_lines:
        j = json.loads(l[l.index("{"):])
        width = j["ia"][1] - j["ia"][0]
        # FIX-C (1405z, disclosed): drop the `j["deep"]` term (engine partial
        # count, legitimately non-zero for m=47 Y1; see FIX-B).
        if j["m"] != M or j["configs"] != width * NSUB or j["a0"] or j["a1"] or j["a2"]:
            ok_chunks = False
        per_y_safe[j["Y"]] += j["safe"]
        per_y_cfg[j["Y"]] += j["configs"]
        per_y_deep[j["Y"]] += j["deep"]
    check("F2_chunk_shape", ok_chunks)
    for y in (0, 1, 2):
        check(f"F2_cfg_sum_Y{y}", per_y_cfg[y] == CFGS, str(per_y_cfg[y]))
        if len(fam) == 3:
            check(f"F2_safe_sum_Y{y}", per_y_safe[y] == fam[y]["safe"], f"{per_y_safe[y]} vs {fam[y]['safe']}")
            # NEW-D (1405z): driver-log per-chunk deep sums must equal the
            # family-row deep value (m=47: Y0=0, Y1=12, Y2=0).
            check(f"F2_deep_sum_Y{y}", per_y_deep[y] == fam[y]["deep"], f"{per_y_deep[y]} vs {fam[y]['deep']}")
    check("F2_bounds", f"nsub={NSUB} bounds=[{' '.join(str(b) for b in bounds)}]" in drv)

    # D1
    dx = [json.loads(l) for l in dx_txt.strip().splitlines()]
    check("D1_lines", len(dx) == 13, f"{len(dx)}")
    check("D1_order", [r["prof"] for r in dx] == PROFILES13)
    check("D1_mode_m", all(r["mode"] == "fast" and r["m"] == M for r in dx))
    check("D1_zero", all(r["count"] == 0 for r in dx))
    check("D1_nulls", all(r["astart"] is None and r["acount"] is None for r in dx))
    check("D1_ms_positive", all(r["ms"] > 0 for r in dx))
    heavy = {r["prof"]: r["ms"] for r in dx if r["prof"] in ("3,2,2", "2,3,2", "2,2,3")}
    check("D1_heavy_ms", len(heavy) == 3 and all(v > heavy_min for v in heavy.values()), str(heavy))

    # D2
    if drvtype == "pool":
        fast_lines = [l for l in drv.splitlines() if l.startswith(f"fast m={M} prof=") and " done " in l]
        check("D2_fast_count", len(fast_lines) == 13, f"{len(fast_lines)}")
        ok_payload = all(
            any(json.loads(l[l.index("{"):]) == {k: v for k, v in r.items()} for r in dx)
            for l in fast_lines
        )
        check("D2_payload_in_dx", ok_payload)
    check("D2_xword_done", f"fast m={M} xword done" in drv)
    check("D2_no_incomplete", "INCOMPLETE" not in drv)

    # C1
    clo = json.loads(clo_txt)
    check("C1_fields", clo == {
        "m": M, "def_profiles": 63, "family": 9, "fast": 13, "lemma": 41,
        "lemma_killed_at_m": 41, "lemma_not_killed": 0, "verdict": "closed",
    }, clo_txt.strip())

    # A1
    check("A1_part_completeness", agg["family"]["partition_completeness"] is True)
    check("A1_all_zero", agg["family"]["all_zero"] is True)
    check("A1_per_row", agg["family"]["per_row"] == {"Y0": [0, 0, 0], "Y1": [0, 0, 0], "Y2": [0, 0, 0]})
    check("A1_fast", agg["fast"]["cross_engine_identical"] is True and agg["fast"]["all_zero"] is True)
    check("A1_closure", agg["closure_closed"] is True)
    check("A1_verdict", agg["verdict"] == verdict, agg["verdict"])
    if len(fam) == 3:
        check("A1_rows_match_family", agg["family"]["rows"] == fam)

    # A2
    tail = drv[drv.rindex(f'{{"m": {M}, "family"'):]
    try:
        tail_json = json.loads(tail[: tail.rindex("}") + 1])
        check("A2_tail_is_agg", tail_json == json.loads(json.dumps(agg)))
    except Exception as e:
        check("A2_tail_is_agg", False, str(e))
    check("A2_driver_done", f"driver m={M} done" in drv)

    # X1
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

    # R1
    check("R1_readme_verdict", f"P({M}) established" in readme)

    print(f"MKITXCHECK_DONE m={M} PASS={PASS} BAD={BAD}")
    if FAILS:
        print("FAILS: " + ",".join(FAILS))
    return 0 if BAD == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
