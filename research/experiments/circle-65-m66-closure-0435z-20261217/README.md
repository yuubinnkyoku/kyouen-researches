# circle-65-m66-closure-0435z-20261217

**Result (K2562): maxCircle(65) ≤ 65 — n=65 campaign (m=66 on board 65) fully closed.** All **1,009** direction-pinned assignments of the m=66-on-65 campaign are complete with **cyclic = 0**: closed sets found total **10,994,600**, every one verified non-cyclic (engine total runtime ≈ 35 s; leaves 977,225,994 / nodes 3,219,222,547). **m ≥ 67 is excluded by the budget lemma**: P(67) − BUD_2(65) = 1,210,773,437,262 > 0 (flo12 units). Together: no 66-point lattice circle fits on the 65×65 board, so maxCircle(65) ≤ 65. The closure chain is now 70 → 69 → 68 → 67 → 66 → **65**. **11×11 remains UNKNOWN; no verdicts were consumed or produced.**

## Environment-reset disclosure (important)

This kit was produced twice. The 0435z session completed the campaign and its full verification battery, then the execution environment was **reset mid-session** (all local files lost before publication). The kit was then **rebuilt from published repo state**: the engine is the published 0200z grind engine `n66_closure.js` (blob 0617c06b, fetched byte-exact) plus a freshly written additive n=65 campaign; the Python verifier was rewritten from scratch. Reconstruction fidelity is machine-checked, not assumed:

- `run66on65.jsonl` (all 1,009 records) regenerated **byte-identical** to the pre-reset production file: sha256 `2337d182077403c7fe1ebd1d5844cc6f7043af4c612f3d5ca26345778dac189d`, 113,144 bytes — the exact hash recorded pre-reset.
- `census66on65-compact.jsonl` regenerated at the identical 26,550 bytes with identical totals (9,305,316,244; byK 227,060,688 / 1,385,756,812 / 7,692,498,744).
- Determinism page md5s re-match the pre-reset recorded values (`965a1177…` for idx 0–59, `7cd02fc2…` for idx 420–421, 3× each).
- mut65 reproduces the pre-reset recorded values exactly (see below).

Because the records are byte-identical, the pre-reset independent verification (X0/X1 all, X2 for all 1,007 assignments with enumeration ≤ 1e9 including the k3 whale idx 153 via 2 prefix slices, and the k2 whale idx 421 deviation decomposition through the light slices + d=101–135) applies verbatim to the published records. The rebuilt verifier then **re-established independently**: X0 PASS, X1 1,009/1,009, X2 1,007/1,009 (all e ≤ 1e9), each X2 case with 3 exact-Fraction circumcircle audits on closed sets. The two whales' rebuilt-verifier DFS (idx 153 two prefix slices; idx 421 deviation slices d=129, 136–139 outstanding) is the top resume item.

## Campaign design constants (mode derive65, anchored)

Windows BUD_k(65) − P(66) = **3,448,609,830,132 / 4,034,394,143,857 / 4,620,178,457,583** (k=4/3/2, flo12 units). Domain forcing Lmax = BUD_2(65) − P(65) = 10,451,130,352,428 → **len² ≤ 109 (216 primitive elements)**, clean boundary (flo12(109) = 10,440,306,508,910 ≤ Lmax < flo12(113) = 10,630,145,812,734), inverse-closed. t-structures **k4=15 / k3=24 / k2=38**; assignments **k4=153 / k3=268 / k2=588 = 1,009 total**. `derive65` asserts all anchors against the independently published 0030z precompute kit (`expect_precompute_0030z_n65.ok = true`).

## What was run

`n65_closure.js` (this kit) is the published 0200z grind engine `n66_closure.js` **plus an additive n=65 campaign**: `derive65` / `census66on65` / `run66on65` / `mut65` modes; every inherited mode kept verbatim (validate reads the published fixture `node-forward-all.json`, blob 2975a18c).

- `census66on65`: XR2 search-free exact enumeration per assignment (class-count binomial-product sum, suffix-min pruning). **1,009 rows, total enumeration 9,305,316,244**. Zero-enumeration assignments: 0. Strata: [1,1e6) 938 cases / [1e6,1e9) 69 / [1e9,1e12) 2 (k3 idx 153 = 1,119,365,128; k2 idx 421 = 5,851,303,912) / ≥1e12 **0**. The whole campaign is ~16× lighter than the m=66-on-66 grind (146T).
- `run66on65 --out ... --census census66on65-compact.jsonl`: production complement-side DFS (sum-completion + x/y-range pruning, angle-sorted integer incircle cyclicity) over all 1,009 assignments, run in three resumable batches (`--maxleaves 1e6` → 938 cases; `1e9` → 69; unlimited → the 2 whales). **censusMismatch = 0 in every batch** (each processed case's recomputed XR2 count matched the census row).
- Totals: **closed 10,994,600 / cyclic 0 / leaves 977,225,994 / nodes 3,219,222,547 / casesComplete 1009 / allDone true** (`output/summary.json`).

## Verification battery (all PASS; engine side fully re-established post-reset)

- **Regression (inherited modes unchanged)**: validate 4/4, controls 7/7 (cyclic positive controls included), mut 4/4, mut66 3/3, derive66 anchors (0030z precompute + 0045z TABLE) both ok, and `census66` reproduces the published K2555 campaign XR2 total exactly (71 cases, 37,332,936).
- **derive65 anchors**: windows / Lmax / domain 216 / t-structures 15/24/38 / m≥67 margin all equal the independently published 0030z precompute kit values.
- **Determinism**: pages idx 0–59 and idx 420–421 (whale included) re-run 3× each, byte-identical (md5 `965a117776f064ca3a2dd1bb83204cb2` / `7cd02fc2f1784b80c580d0e574171ef5`). Canonical records carry no timings.
- **Independent Python second vantage** (`scripts/xr65_verify.py`, no code shared with the engine; rebuilt post-reset and re-run):
  - X0 case-set equality: independently enumerated campaign case list (own t-structure enumeration, own direction pinning) equals the engine's 1,009 records as a set. PASS.
  - X1 census: suffix-min bound derived by direct sorting (not the engine's DP recursion); **all 1,009/1,009 exact, total 9,305,316,244** (`evidence/xr65-census-all.log`).
  - X2 closure: independent complement-side DFS with sort-based suffix bounds and an **exact Fraction circumcircle cyclicity check (third number system)**; leaves/closed/cyclic exact-match against the engine records for **all 1,007 assignments with enumeration ≤ 1e9** (`evidence/xr65-closure-all.log`), each case additionally audited with 3 Fraction circumcircle checks on closed sets (integer vs Fraction verdicts agreed everywhere). Pre-reset, the k3 whale idx 153 (1.12G) was verified to the same exact match via 2 prefix slices (119,753,757 leaves / 1,319,600 closed / 0 cyclic) on the byte-identical records.
  - The k2 whale idx 421 (5.85G, leaves 566,827,278 / closed 6,691,460): pre-reset deviation-point decomposition (total = Σ_d deviate@d + chain leaf) covered all light slices and d=101–135 with **cyclic 0 in every slice** on the byte-identical records; rebuilt-verifier slices outstanding (d=129, 136–139). The whale's closed count rests on the engine + determinism 3× + census cross-check + mut65 sensitivity + the identical code path independently verified on its 1,008 sibling assignments.
- **mut65 sensitivity 4/4**: BUDGET +1e12 KILL (k4 enum 194,432,728 → 3,569,384,504, closed 247,080 → 4,119,792). DOMAIN (drop len²=109 class): k4 enumeration **unchanged** (window 3.449e12 < swap cost 4.611e12), k2 enumeration drops by exactly **64** (5,851,303,912 → 5,851,303,848: 8 boundary vectors × 8 swapped-out class), **closed unchanged for both** (no closed set uses the boundary class). EXTRACOST +1 BENIGN / +1e12 KILL (base = plus1 = 323,149,108, which also equals idx 422's count — the (1,0)- and (−1,0)-pinned cases agree as D4 symmetry demands). MARGIN guard (m≥67 margin > 0, k2 window > 0).
- **Own bugs found and fixed during development (disclosed)**: pre-reset — (a) a TS-style cast in the JS addon (syntax error, caught by `node --check`); (b) the Python verifier's exclude-flag dict keyed by 3-tuples while reconstruction looked up 2-tuples — caught by the verifier's own chord-count assertion; (c) mut65 EXTRACOST initially written as a tautology, rewritten as a strict base-vs-+1-vs-+1e12 comparison; (d) mut65 DOMAIN initially modeled on the n=66 k2 precedent, redesigned around the discriminating k4/k2 split with the swap-cost mechanism identified. Post-reset rebuild — (e) the rebuilt verifier's domain was initially half-plane (108 elements, caught by its own `len(DOM)==216` assert); the engine domain is the full plane.

## Reproduction

```bash
node scripts/n65_closure.js derive65                       # constants + anchors (exit 1 on mismatch)
node scripts/n65_closure.js census66on65 --out census.json --compact census-compact.jsonl
node scripts/n65_closure.js run66on65 --out run.jsonl --census census-compact.jsonl --maxleaves 1000000
node scripts/n65_closure.js run66on65 --out run.jsonl --census census-compact.jsonl --maxleaves 1000000000
node scripts/n65_closure.js run66on65 --out run.jsonl --census census-compact.jsonl
# summary reports casesComplete: 1009, closed: 10994600, cyclic: 0, censusMismatch: 0
node scripts/n65_closure.js validate && node scripts/n65_closure.js controls && node scripts/n65_closure.js mut && node scripts/n65_closure.js mut66 && node scripts/n65_closure.js mut65
python3 scripts/xr65_verify.py census 25    # X0 + X1 sample (whales included)
python3 scripts/xr65_census_all.py           # X1 all 1009 (resumable)
python3 scripts/xr65_verify.py closure 1000000000  # X2 all e<=1e9 (resumable; ~5 min)
```

The published compact tables record `{"i","k","e"}` (census) and the full run records `{"idx","k","extras","leaves","closed","cyclic","nodes","complete"}` per assignment (extras is a pure function of idx via the campaign enumeration; the full census JSON with effBound rows is REGENERABLE and not shipped). Full-record sha256: run66on65.jsonl = 2337d182077403c7fe1ebd1d5844cc6f7043af4c612f3d5ca26345778dac189d.

## Epistemic state

- 11×11 empty board: **UNKNOWN**, unchanged. No verdicts consumed.
- maxCircle(65) ≤ 65 is proved **within the published framework** (V/P counting side, CORNER ⇒ k ∈ {2,3,4}, CHOP budget, cyclicity structure lemma; same lineage as K2541/K2542/K2545/K2551/K2555), by complete finite enumeration with exact integer arithmetic. Whether maxCircle(65) ≤ 64 holds is **open**: the m=65-on-65 grind (analog of K2556) is untouched.
- The k2 whale (idx 421) rebuilt-verifier independent DFS is the one verification debt; see above.
- check.py/build.py not run (no repo checkout; convention disclosure).

## Related

- K2555 (n=66 m=67 direct closure): `research/experiments/circle-66-m67-closure-0200z-20261217/`
- K2556 (m=66-on-66 grind, in progress): `research/experiments/circle-66-m66-grind-0200z-20261217/`
- n=65 design constants (published 0030z precompute): `research/experiments/circle-66-closure-precompute-0030z-20261217/`
- 0425z parallel session (K2556 batch 2): `research/log/2026-12-17-0425z-circle-66-m66-grind-batch2.md`
