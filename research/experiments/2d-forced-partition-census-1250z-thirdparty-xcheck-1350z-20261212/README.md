# Third-party xcheck of `2d-forced-partition-census-1250z-20261212` (8cc59293, K2194 provisional)

## What this is

Independent third-party verification of the published kit
`research/experiments/2d-forced-partition-census-1250z-20261212/`
(commit 8cc59293, K2194 provisional): the forced-partition locus
characterization (minSigmaC(T,a,b) = 2b-3 in closed form, branch A
T=a+S / branch B T=(3a+S)/2 with a odd), the census over the published
cap table (determined faces forced at T=cap+1; undetermined faces
pinnable/route), the K2166 unification, and partition-instance counts
for 9 forced cases.

## Checks

- **F1 transport integrity**: 3/3 published files sha256-match the
  published MANIFEST (README 7ce4ccad, census_forced.js e5c98fe7,
  census_forced.json 3cc74912).
- **F2 engine rerun**: `census_forced.js` executed twice in this
  container; both runs byte-identical to the published
  `census_forced.json` and to each other.
- **F3 independent implementation** (`scripts/indep_fpc_check.py`,
  Python, written for this xcheck, zero code shared with the Node
  script):
  - minSigmaC closed form (independent derivation via sorted marginal
    costs) vs exhaustive profile enumeration: 1,080 checks, 0
    mismatches.
  - Locus closed form (branch A/B) vs direct enumeration: 168 (a,b)
    pairs, 0 mismatches.
  - K2166 unification (T=3a in locus iff 3a=2b-3): a<=20, b<=40, all
    match.
- **F4 partition counts**: independent bitmask DP (different code
  structure: lru_cache recursion over (mask, triples, singles) with
  triples grouped by smallest covered value) reproduces all 9 forced
  cases, including the large route counts (7,10)@19 -> 8,380
  sum-level / 35,380 y-level and (7,11)@20 -> 13,902 / 28,478, plus
  profiles and columnOrderings.
- **F5 census recomputation**: determined list (7 faces), undetermined
  list (15 faces), and the a7row detail all field-identical to the
  published JSON, recomputed from the same published cap table.
- **F6 K2188 cross-checks**: (3,3)@6 -> 1, (3,4)@7 -> 4, (3,5)@8 ->
  3 sum-level / 4 y-level, (3,6)@9 -> 0, (7,12)@21 -> 0 all match the
  K2188 published partition facts.

Two runs of the independent check byte-identical, exit 0.

## Erratum found (README prose only; machine output unaffected)

The README's 確定面 (determined faces) table lists 6 faces, but the
published JSON `determined` list correctly contains 7: **(4,5)**
(cap=9, T=10, orientation (5,4)) is forced — branch A with S=2b-3=5=a
gives T=a+S=10=cap+1 — but is missing from the README table. The JSON
is correct and self-consistent (independently recomputed here); the
omission is in the README prose only. Substantive README claims
(pinnable=0, the route faces, K2166 unification) are unaffected.

## Verdict

**XCHECK PASS** with one README prose erratum (missing (4,5) row in
the determined-faces table). No machine defects.

## Epistemic state

- The locus characterization is a universal paper claim; machine
  checks corroborate. The census is finite computation over the
  published cap table (transcribed; spot-checked against K2177/K2180/
  K2163 published values).
- Partition instance counts quantify route feasibility; they are not
  UNSAT proofs.
- 11x11 empty-board weak solution: **UNKNOWN** (unchanged; no
  verdicts consumed).
- check.py / build.py not run (no repo checkout; per-repo convention).
- User's computer unreachable (scheduled task run).

## Reproduce

```
python3 scripts/indep_fpc_check.py orig/output/census_forced.json
node census_forced.js   # from the original kit
```

See `output/xcheck-tally.txt` for the one-line summary.
