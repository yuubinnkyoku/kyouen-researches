# n11 noderatio v3 + third-indef gap reconciliation (0950z Dec 13)

Experiment date: 2026-12-13, 0900z long-term-lane session (scheduled,
parallel-run aware). Baseline main at publication: `20bdc108` + this
session's prereg `93d9767e`.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class UNKNOWN at all times. No
verdict is consumed by this experiment; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping, not win/loss distance.**

## 1. What this is

A cross-lane, machine-generated statistical and reconciliation pass over
EVERY gate `.done` / third `.third.done` file on the knowledge mount
(snapshot 2026-12-13 09:24:40Z; 5,038 files; 2,520 gate rows). It extends
the 0800z noderatio v2 (146 rows) by 16.8x, corrects its cap semantics,
falsifies its band-max rule, reconciles the entire third-indef backlog
against published escalation batteries, and lands a cap-rule structural
improvement in the three staged (not-started) lanes.

## 2. Corrected file-format semantics (v2's parsing pitfall)

- gate `.done`: `v nodes cap` (resolved) or `0 nodes cap indef`
  (gate INDET at that cap).
- third `.third.done`: `v nodes cap pair-identical` where **cap is the
  third run's OWN cap**, which escalates 2x from the gate-resolving cap
  (15M->30M), NOT the gate cap; or `0 nodes cap indef` (third INDET at the
  max attempted cap). v2 grouped ratios by gate cap with third cap
  assumed equal; v3 groups by the (gate cap, third cap) cell.

## 3. Noderatio v3 results (2,455 confirmed rows)

- third/gate ratio over all confirmed rows: **mean 1.1624, sd 0.0197,
  min 1.1109, max 1.2427, p99 1.2062** (noderatio-v3-histogram.txt,
  noderatio-v3-cells.txt).
- Per cell (noderatio-v3-cells.txt):
  - gate 15M / third 15M: n=2114, mean 1.1584, max 1.2187
  - gate 15M / third 30M (escalated): n=110, mean 1.1823, max 1.2130
  - gate 30M / third 30M: n=231, mean 1.1886, max 1.2427
- **FALSIFICATION: the v2 band-max 1.2060 (146 rows) does not bound the
  fleet.** v3 max is 1.2427 (r5426, 216th class-5746 lane). Any rule using
  1.206 as a hard ceiling (e.g. "30M/1.206 ~ 24.9M gate nodes are safe")
  is falsified; the empirical safe divisor is 1.2427 (30M/1.2427 =
  24.14M) at best, and the overlap zone below shows even that is not a
  clean cut.
- Escalation structure: 110/2224 (4.9%) of gate-15M rows needed the 30M
  third; **0 of 231+36 gate-30M rows could escalate in-lane** (lane
  drivers have no 60M third retry) — this is the structural origin of the
  third-indef backlog.
- Boundary (third-at-30M outcome vs gate nodes): OK max 25,396,601
  (r737); FAIL min 24,957,756 (r5849). The overlap zone is consistent
  with the per-row ratio spread, not a single threshold.
- Anomalies (disclosed): r5757's 15M third escalation was spurious (empty
  15M output file, crash artifact; resolved at 30M with 6.87M nodes,
  ratio 1.1684, no correctness impact). r5853 (14165 lane) and r5964
  (14170 lane) share the identical gate node count 28,217,209 — flagged
  for the dup-key ledger (different keys/classes; coincidence or
  symmetry, unexplained here).

## 4. Third-indef backlog reconciliation (36 rows -> 35 closed, 3 OPEN)

All 36 gate-resolved/third-INDET-at-30M rows are enumerated with their
closing battery in output/third-indef-reconciliation.txt (search-verified
against main `20bdc108`): 31 closed by published third-60M batteries
(180th r724/r730; 221st r989/r1814/r2026; 224th r1399; 234th r1564; 236th
r1016; 237th r5919; 245th r2746; 247th r5778; 248th r3029; 250th r2773;
closed-20261209 kits r1449/r2774/r5840/r5849/r5853/r5796/r5931/r5952/
r5964/r5965/r5966; 2100z r2182/r7695; 233rd r3006; 2330z r7784; the
r1538/r1560/r1827 launch; 0845z-today r2280), r660 closed in-lane by the
100M thirdx pair, and **exactly 3 OPEN: r2263, r2267, r2268 (class 6203,
disclosed as gate-only in the 227th-host kit)**. The Dec-8 03:3xZ
"OPEN gap set EMPTY" census predates the 6203 lane's completion and did
not cover them. This session's third-60M battery for the 3 open rows is
running under prereg `93d9767e`
(research/log/2026-12-13-n11-6203-third60m-battery-prereg-0950z.md);
first result already inside the preregistered range: r2263 A
LOSS(2) @31,135,358 nodes (predicted 30.43M, range [29.07M, 32.50M]).

All 26 gate-indef-30M rows have published decisive escalations (indef100m
/ gate60m batteries; r2281 by the 0845z session today). Two rows were
third-pending at snapshot time (in-flight lanes; not backlog).

## 5. Cross-cap determinism (machine-verified, load-bearing)

third_impl.js node counts are cap-independent up to the stopping bound:

- k18cal at cap 30M: `third,k18cal,5,88,88,2,3206199,1825665,...` —
  protocol fields byte-identical to the fleet-pinned 15M prefix.
- r2221 (6203 lane) at cap 30M: verdict 2, nodes 4,001,074, secondary
  2,290,671, ttOverwrites 286,784 — identical to its published 15M
  pair.

Consequence: running the third pair at 2x the gate-resolving cap costs
the SAME nodes on the success path (the third stops at r*g either way)
and merely removes the INDET boundary. Historical waste from doomed
same-cap attempts: ~110 x 15M + ~36 x 30M ~ 2.7G nodes, plus the battery
and session overhead of closing the backlog piecemeal.

## 6. Structural improvement applied (staged lanes; end-to-end verified)

The three PREPARED-NOT-STARTED lanes staged by this session
(224th/7791, 226th/7948, 227th/20418) are patched:

- lane driver: gate-RESOLVED rows run the third pair directly at 2x the
  gate-resolving cap (15M gate -> 30M third; 30M gate -> 60M third);
  gate-INDEF rows keep the 15M/30M measurement path unchanged; the indef
  marker is now written at the last attempted cap.
- assembler: third scan extended to cap 60,000,000.

End-to-end verification (synthetic single-row lane, real engines): the
patched 7791 driver ran r2221 (gate done pre-placed as 15M-resolved) and
produced the third pair at cap 30M with nodes 4,001,074 — identical to
the same row's 15M runs — and the patched assembler reports BAD=0,
two-impl agree=1. bash -n clean on all three drivers; consolidate is
cap-agnostic (glob `r*.third.A.*`), verified by inspection.

## 7. Reproducibility

- scripts/make_dump.sh re-derives the dump from the mount (in-flight
  lanes will have advanced; see the script header).
- Pinned snapshot artifacts (on the mount, not pushed for size):
  donedump.txt sha256 `a29ca4da48746b989cc1e863a143ab34f2503110be80870bed198306d24816eb`
  (5,038 lines); rows_v3.json sha256
  `0f2e375a3efbae02edd0aabacb9fd529ebd0b39430d1080a89760ae0029f1231`.
- scripts/analyze_v3.py + input/donedump.txt (mount) reproduce
  output/analysis-output.txt byte-identically.
- Snapshot caveat: rows landed after 09:24:40Z (in-flight 20423/4137
  lanes) are not in the statistics; the two third-pending rows and any
  new third-indef rows from those lanes are outside this census.

Verdicts NOT consumed; 11x11 UNKNOWN.
