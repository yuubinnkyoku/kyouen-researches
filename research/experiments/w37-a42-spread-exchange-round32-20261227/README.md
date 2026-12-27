# Round32 — Spread-exchange trades `a=42` and `a=49`, known-cover containment, anchored residual completion

**Task:** task-151 (scratch only; no commits, no tracked edits). **Verdict:** exchange theorem independently verified for fixed `S0 = tracked exactcover_all.json spreads[8]`; **no new 2-cover found**. Both known-cover switching and anchored residual completion are negative for the exchange sides tested.

## Headline results

1. **Global pair census reproduced.** All `1176` tracked spreads, `C(1176,2)=690,900` unordered pairs: intersection histogram `{1:176400, 8:514500}`, disjoint `0`.
   - Intersection-8 ordered pairs `1,029,000`; distinct oriented trades `(R,A)` `1,029,000`; distinct unordered trades `514,500`; distinct 42-line side masks `411,600`.
   - Intersection-1 ordered pairs `352,800`; distinct oriented trades `352,800`; distinct unordered trades `176,400`; distinct 49-line side masks `58,800`.
2. **All 875 intersection-8 partners of `S0`:** each gives `D=S0∩T` (8 lines), `R=S0\T` (42), `A=T\S0` (42); `R,A` are pairwise-skew partial spreads with equal point incidence `{0:64,1:336}` (support 336, outside 64); `R∪D=S0`, `A∪D=T`. All 875 pass direct incidence/pairwise-skew checks and tracked `common.verify` (`ok`, `partial_spread`, `equal_incidence`, `indecomposable`, component `[42,42]`, edges 336).
   - Fixed-`S0` grouping: **350 distinct `D` and 350 distinct `R`**, 875 distinct `A`; partners per `D` histogram `{2:175, 3:175}`; spreads containing `D` including `S0` histogram `{3:175, 4:175}`. (This corrects the earlier mixed-size `400/{2,3,6}` quick grouping; the corrected lead values were reproduced.)
3. **All 300 intersection-1 partners of `S0`:** `D={shared line}`, `R=S0\D` (49), `A=T\D` (49), partial spreads equal incidence `{0:8,1:392}`; all 300 pass `common.verify` (`ok`, `partial_spread`, edges 392, component `[49,49]`, indecomposable). Shared lines: 50, each with 6 partners; distinct `R` 50, distinct `A` 300. Lead explicit pair `(U=index0,V=index25, shared line 0)` reproduced exactly, including both 49-line lists.
4. **Analytic `a=42` family matched:** `c=5 → T=index2`, `c=2 → T=index4` (= CP-SAT `A`), `c=0 → T=index13`; every analytic `A` is exactly `T\S0`, and the unique tracked spread containing that `A` is `T`. Witness `R=S0\D` with `D={0,57,126,188,250,263,325,387}`, and tracked spreads containing `D` are `[2,4,8,13]`.
5. **Known-cover containment scan (both orientations): 0 hits.** Literal B-fixed `known10080` and `39,000` explicit known-Sp-orbit transports (`38,996` distinct; union with literal `49,069` distinct covers), all loads verified:
   - `a42`: for all 875 `(R,A)`, neither contained-in-cover with other side disjoint nor reverse occurs. Max overlap: literal `|C∩R|=23`, `|C∩A|=29`; orbit sources max 29 on either side.
   - `a49`: for all 300 `(R,A)` and lead pair `(0,25)`, 0 hits both orientations. Max literal overlap `R=23`, `A=30`; orbit max 30.
6. **Anchored residual completion to any 2-cover: exact UNSAT for every fixed-`S0` R-side.**
   - `a=42`: all **350 distinct `R42`** (covers all 875 partner instances; residual constraints depend only on `R`) UNSAT by lean CaDiCaL195, wall `2.22–8.34 s`, mean `3.89 s`, clauses `11,488`; 15-process total wall `103.3 s`.
   - `a=49`: all **50 distinct `R49`** plus lead pair `R=U0\{0}` UNSAT; per-row wall `0.93–2.25 s`, mean `1.37 s`, clauses `9,136`.
   - Cross-engine: CP-SAT `INFEASIBLE` on `k=0,2,3,25` (and `UNKNOWN` at 20 s on 11 other sampled partners); HiGHS `infeasible` on `k=2` (49.3 s). All exact statuses agree.
   - Consequence: **no 2-cover contains any of these fixed-`S0` exchange R-sides**; thus no switch `C-R+A` from any 2-cover `C` exists for them in either orientation. General non-exchange 2-covers are not excluded.

## Files

| file | content |
|---|---|
| `REPORT.md` | full theorem, counts, verification details, scans, residual statuses, scope |
| `results/summary.json` | consolidated machine-readable results + output SHA-256 |
| `results/exchange_results.json`, `partner_witness_lists.json` | full exchange verification and all 875 `a42` + 300 `a49` partner lists |
| `results/known_containment_scan.json/.out` | both-orientation scan over 49,069 known-orbit covers |
| `results/residual_a42_sat_all350.jsonl`, `.log` | all 350 a42 CaDiCaL UNSAT records |
| `results/residual_a49_sat.json`, `.log` | all 50 a49 CaDiCaL UNSAT records + lead pair |
| `results/residual_sample_cpsat.jsonl`, `residual_sample_sat.jsonl` | 15-partner cross-engine sample (a42) |
| `verify_exchange.py`, `common.py` (verbatim tracked copy), `scan_known.py`, `scan_known_full.py`, `residual.py`, `batch_residual.py`, `a49_residual.py`, `build_summary.py` | scripts; `explore*.py`, `trial_*.json` early probes kept for history |
| `results/verify_exchange.out`, `known_containment_scan.out` | run logs |

## Reproduce

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python scratch/a42-spread-exchange-round32/verify_exchange.py
python scratch/a42-spread-exchange-round32/batch_residual.py --solver sat --time-limit 180 --workers 1 --procs 15 --reps all --out scratch/a42-spread-exchange-round32/results/residual_a42_sat_all350.jsonl
python scratch/a42-spread-exchange-round32/a49_residual.py
python scratch/a42-spread-exchange-round32/scan_known_full.py
python scratch/a42-spread-exchange-round32/build_summary.py
```

## Honest limits

* Residual UNSAT is CaDiCaL SAT-solver exact status on a directly checkable CNF (no DRAT/LRAT exported). CP-SAT/HiGHS cross-checks are exact integer/float-MIP statuses on sampled `R`, not all350.
* The all-`R` residual negative is for `S0=index8` and its 350/50 distinct R-sides. We do not claim global nonexistence across arbitrary unrelated 2-covers; known-orbit scan is bounded to the tracked 49,069 covers in the two sources.
* No new profile/orbit/cover discovered. Total scratch size < 2 MB.
