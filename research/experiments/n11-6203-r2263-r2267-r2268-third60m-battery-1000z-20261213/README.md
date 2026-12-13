# n11 class-6203 third-60M battery complete: r2263, r2267, r2268 (last 3 OPEN third-indef rows; corroboration-gap set now EMPTY)

Experiment date: 2026-12-13 (0900z long-term-lane session; prereg
`93d9767e` published before launch:
research/log/2026-12-13-n11-6203-third60m-battery-prereg-0950z.md).
Battery window 09:37:42Z - 09:56:08Z (THIRD60M_6203_DONE), single driver,
no reset, complete log. One core, `nice -n 19`, deadline +1h.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class UNKNOWN at all times. No
verdict is consumed by this experiment; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping, not win/loss distance.**

## Result: all three preregistered predictions CONFIRMED (no falsifier fired)

| row | key (lo:hi) | legal | lane gate (30M) | third @60M (A/B pair) | prereg range | ratio |
|-----|-------------|-------|-----------------|-----------------------|--------------|-------|
| 2263 | 1152923737989844992:128 | 97 | LOSS(2) @26,185,778 | LOSS(2) @31,135,358 | [29.07M, 32.50M] | 1.1890 |
| 2267 | 1152923737989840900:128 | 94 | WIN(1) @27,507,768 | WIN(1) @32,370,119 | [30.55M, 34.19M] | 1.1768 |
| 2268 | 1152923738023395328:128 | 93 | WIN(1) @25,817,476 | WIN(1) @30,339,217 | [28.66M, 32.09M] | 1.1751 |

- A/B pairs node-identical on fields 1-8,10- (wallS excluded); status
  clean; ttOverwrites identical per row across A/B.
- Two-implementation agreement with the 173rd lane's gate verdicts for
  all three rows (the 227th-host kit's three gate-only rows are now
  two-impl corroborated).
- k18cal third-prefix chain check exact:
  `third,k18cal,5,88,88,2,3206199,1825665`.
- Engine: pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet-common; NOT bundled — re-derivable from any lane's
  `third/third_impl.js` on the mount; sha re-verified at staging).
- With this battery, the fleet-wide third-indef corroboration-gap set
  from the 0950z reconciliation (36 rows) is EMPTY: 31 rows by prior
  third-60M batteries, r660 in-lane 100M thirdx, r2280 by the 0845z
  session, and r2263/r2267/r2268 here.

## Machine verification

`scripts/verify-third60m-6203.py` gates V1-V6 (parse/clean, pair
node-identity, verdict-vs-gate, prereg node ranges, k18cal prefix, engine
pin): all OK, exit 0. Run from the kit root: `python3
scripts/verify-third60m-6203.py`.

## Kit contents

- `README.md`, `MANIFEST-sha256` (all kit files pinned; manifest itself
  excluded).
- `scripts/third60m_6203.sh` (driver; resume-safe, cap 60,000,000),
  `scripts/verify-third60m-6203.py`.
- `output/`: third60m.log (complete), third-60m-summary.txt,
  k18cal.third.txt, and the six raw A/B records
  (r2263/r2267/r2268 .third.A/B.60000000).

Verdicts NOT consumed; 11x11 UNKNOWN.
