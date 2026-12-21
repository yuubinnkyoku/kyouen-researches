# circle-66-m67-closure-0200z-20261217

**Claim (K2553 candidate): maxCircle(66) ≤ 66.** For every placement of 67 stones on the 66×66 board, there exists a placement of 68 stones on the 66×66 board that contains no four concyclic stones (i.e. m=67 on board 66 is impossible, so the maximum circle-free set on the 66×66 board is at most 66). This closes the m=67 on board 66 case directly, analogous to K2551's n=66 treatment. **11×11 remains UNKNOWN; no verdicts were consumed or produced.**

## Result

- Campaign constants derived and cross-anchored against the 0030z precompute kit and the 0045z TABLE kit: window widths k4/k3/k2 = 1617657935287 / 2203442249012 / 2789226562738, domain l² ≤ 74 (152 elements), Lmax = 8620178457583, t-structure 2/4/6, 71 assignment cases (k4: 9 / k3: 19 / k2: 43). m ≥ 68 excluded by budget (margin 3041725332107).
- XR2 census: total enumeration 37,332,936 (k4 298,384 / k3 3,826,456 / k2 33,208,096), no zero assignments.
- Production run (`run67on66`): all 71 cases **closed = 49,656, cyclic = 0 → closureProven = true** (0.54 s).
- Python independent vantage (`xr66_vantage.py`): recomputes the 71-case assignment structure, XR2 counts, and complement-side DFS closed/cyclic counts from scratch (Fraction-exact incircle test, no x/y pruning); reproduces closed=49,656 / cyclic=0 and the leaves==enumeration identity (37,332,936) exactly. All checks PASS, 3 runs byte-identical.

## Engine lineage

`scripts/n66_closure.js` extends the 0030z published engine (blob `3f041dc1…`) with PRIM rmax=15 and embedded P(m) anchors. All prior modes are preserved: derive66 / census66 / run67on66 / census66on66 / mut66 plus the inherited validate / controls / mut / run68 / workload67 / whale. `scripts/node-forward-all.json` is the published engine blob (sha256 `d33b3033…`, blob `2975a18c`).

## Reproduction

```bash
node scripts/n66_closure.js derive66        # constants + anchors
node scripts/n66_closure.js census66       # campaign-66 XR2 census
node scripts/n66_closure.js run67on66      # production closure run -> output/run67on66.jsonl
node scripts/n66_closure.js census66on66   # m=66-on-66 groundwork census (see below)
node scripts/n66_closure.js validate --full # 4/4 PASS (~2.5 min)
node scripts/n66_closure.js controls         # 7/7 PASS (positive controls included)
node scripts/n66_closure.js mut66            # 3/3 (KILL 1 + BENIGN 2, reasons identified)
python3 scripts/xr66_vantage.py full output/census66.json output/run67on66.jsonl
```

## Verification battery (all PASS)

- `validate --full` 4/4: XR2-N69-125, PRUNED-N69-125 (closed totals 218,736), N70-4, N68-ANCHORS (whale-inclusive), 2 m 28 s.
- `controls` 7/7: includes POS-N4M8 and C2-S5-8PT positive controls.
- `mut` 4/4, `mut66` 3/3 (the single KILL and both BENIGN outcomes are understood mathematically: the KILL mutates an anchor constant, the BENIGN cases mutate values outside the m=67-on-66 proof surface).
- `run68` K2551 reproduction: 518/6/0 and 23142/42/0, k4 impossible, as published.
- `whale` 8 slices: per-slice counts match published whale.jsonl exactly; closed 22,579,526 / cyclic 0.
- `workload67` regression: 12,570 rows, total enumeration 3,213,690,216,312, 16 zero-assignment indices match, and every fetchable row (295 published head rows) matches the published file line-by-line.
- Determinism: see `determinism-3x.md`.

## Groundwork: m=66 on board 66 census (no closure claim)

`output/census66on66-compact.jsonl.part-0..3` + `census66on66-summary.json` record the full census for the next target, maxCircle(66) < 66 (i.e. m=66 on board 66): 89,797 assignments (k4 14,645 / k3 27,032 / k2 48,120, matching the 0045z TABLE), total enumeration **146,093,494,473,324 (~146T, ≈45× the m=67-on-67 workload)**. Largest slices: k2 all-t=1 47.0T, k3 all-t=1 14.8T, k4 all-t=1 4.46T; 504 zero assignments; 78,551 assignments under 1e6. 4 runs byte-identical. This is a roadmap artifact only: it makes no closed/open statement about m=66 on board 66.

The compact table is published as 4 line-boundary parts (transport size limit of the push tooling); the exact original file is recovered with:

```bash
cat output/census66on66-compact.jsonl.part-0 output/census66on66-compact.jsonl.part-1 \
    output/census66on66-compact.jsonl.part-2 output/census66on66-compact.jsonl.part-3 \
    > output/census66on66-compact.jsonl
# sha256 of the joined file: d706cfec5dfcebab7e0522c76c72d7145dc6dc0ce400602105666f78453078af
```

Each line is `{"i":<idx>,"e":"<enumeration>"}`; idx is the engine's census66on66 assignment order, so the grind can reproduce per-assignment extras from idx.

## Epistemic state

- 11×11 empty board: **UNKNOWN**, unchanged.
- No s5 verdict cache entries, s4 certificates, or df-pn results were consumed or produced by this kit.
- Per repo convention, `check.py` / `build.py` were not run against this kit (they target the s-lane artifacts, not closure kits).
- The closure claim rests on: (1) the engine's 71-case run, (2) the independent Python vantage, (3) the mutation/controls/validate battery, and (4) byte-identical determinism across repeated runs. The Python vantage shares no code with the Node engine.
