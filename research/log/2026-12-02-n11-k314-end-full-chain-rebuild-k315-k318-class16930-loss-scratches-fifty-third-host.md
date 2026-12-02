# n11 k314-end FULL CHAIN REBUILD from published logs (byte-exact, 294 rows, all pins) + k314-end refresh + k315..k318 class-16930 LOSS scratches + extension pins - FIFTY-THIRD HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply roots,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes remain UNKNOWN. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All new
measurements are adoption-pending pre-adoption scratch rows; node
counts are df-pn bookkeeping only and never encode a distance.

## Environment rebuilt and verified (53rd host, after sandbox reset)

Sandbox reset wiped the workspace; everything was rebuilt from
stage-persisted published artifacts: zig 0.13.0 tarball
(d45312e6, verified), gate sources trio at 154f3b7a (root
9193f5b6 / micro 5976935d / quarantine 2e36d694, all shas
verified), `zig c++ -std=c++20 -O2` build. k18 calibration
byte-exact (input csv 40a6aa78, raw sha 04975a19, nodes 2,794,769,
result 2, wall_s 5). gate_runner 9e483210, third_impl 08ea958f,
k20 head cache a6dfdd15 (6,928 rows) all sha-verified. Gate trusted
on this host.

## Full chain k21..k314 rebuilt byte-exact from published logs ONLY

Starting from the published k20 adoption-kit merged head a6dfdd15
(6,928 rows), this session re-extracted the 294 increment rows
k21..k314 from the published research/log corpus alone (1,762 n11
logs concatenated, ~9.2 MB), resolved every candidate by DFS with
sha256 pin verification at each step (row inserted under the
published serialization rule: header line, rows sorted by
(len(lo), lo, len(hi), hi), joined "\n", trailing newline; pin =
sha256 of file bytes), and reproduced the canonical

- **k314-end 81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26
  (7,222 rows)**

byte-exactly. Every published chain pin available in the logs
matched along the DFS path, including k21 30db3ff3, k41 SCEN
c49c0eb1, k50 4b8af76b, k63 03ba1ce8, k64 fd840327, k69 d3181d36,
k73 5f326b68, k74 fd96d6bb, k99-end 92c5232e, k104-end 38d6f59e,
k114-end e0259287, k124-end cba8481a, k129-end b77f5544,
k134-end faaf2a81, k143-end ca59ec18, k161-end c524ec73,
k182-end 89adac0d, k187-end 531708c1, k190-end 3e650a39,
k197-end caeb422d, k205-end 2134fe1c, k213-end af3fc2c1,
k283-end 8f558d2e, k292-end 1df75202, k311-end 8e49cc14... and
k312/k313/k314-end from the fifty-second host.

Extraction lessons fixed this session (host-local tooling, recorded
for reproducibility):

- an f-string brace bug silently corrupted one replay-row regex
  (`{1,12}` interpolated instead of `{{1,12}}`), dropping five rows
  (k76..k79, k82); fixed, all 294 rows now have candidates;
- chain serialization conventions applied: k103/k104/k105/k107/
  k108/k110/k111 stored hi=0, k61/k62 hi 32/64, k71/k72 hi 4228;
- log-direct value corrections (the fifty-first-host list)
  re-applied: k42 1315631633331650560:0 W 13,183,855; k59 key
  1171516479615533056:0; k61 hi 32 W 11,019,409; k63/k64/k65
  25M/25M/30M W values; k67 `...4688:128` W 3,347,117; k68 nodes
  14,097,048; k130..k134 from the thirty-third-host table;
- git-commit shas and refresh-output shas (k69 a39d943a, k73
  220366b3, k187 eb753216, k86 f7f812b2) correctly EXCLUDED from
  the chain-pin set (they are not serialization pins).

Practical effect: the complete 7,222-row chain state through k314
is now reproducible by ANY host from the published logs alone,
with zero dependence on any prior host's private chain files.

## k314-end frontier refresh (class-16930 premeasure, read-only)

Refresh clone of the published k22 premeasure template (f306885e,
differing in exactly the three regions: docstring, CACHE path,
expected cache sha), run against the rebuilt canonical k314-end
cache. All five input pins verified (dependency graph, update8
plan, board source, evidence policy, quarantine). Outputs:

- closure classes: 789
- probe worklist: **63,758 rows** (vs 63,906 at k283-end)
- schema n11-centralreply-19root-frontier-refresh-20261122-v1

Top of the worklist: probe_order 1..7 all serve class 16930
(class_unknown_now 26, closure_first 26).

## Measurements k315..k318 (adoption-pending scratch, 15M)

Protocol as published: `--n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<csv>
--exact-replay-budget=15000000`, FOUR fresh-cold passes (p1..p4,
one process each), plus the two-implementation third_impl pair
(r0/r1, cap 400M, wallcap 260, memo-power 22). All four targets are
worklist probe_order 1..4 of the k314-end refresh, all serving
class 16930. All four closed LOSS(2) inside 15M, zero cutoffs,
node-identical across all six runs per target; third tt state
clean in every run; legal derived == legal input in every run.

| row | probe | target | key | legal | verdict | gate nodes | third pair nodes (r0/r1) | third exp | csv sha |
|-----|-------|--------|-----|-------|---------|-----------|--------------------------|-----------|---------|
| k315 | 1 | s5 549875 | 1154047404782125056:272 | 81 | LOSS(2) | 6,561,305 | 7,481,103 / 7,481,103 | 4,306,634 | d11a4488 |
| k316 | 2 | s5 550798 | 1157425104502652928:272 | 90 | LOSS(2) | 1,899,390 | 2,136,437 / 2,136,437 | 1,292,462 | c8aae118 |
| k317 | 3 | s5 552089 | 1152923703898537984:272 | 89 | LOSS(2) | 10,188,617 | 11,815,214 / 11,815,214 | 6,584,003 | 4c7c4ed9 |
| k318 | 4 | s5 554393 | 1152921504875806720:272 | 91 | LOSS(2) | 7,328,712 | 8,555,570 / 8,555,570 | 4,610,586 | da9aa22f |

gate wall_s per pass: k315 12/12/13/13, k316 3/3/3/3, k317
22/21/21/21, k318 14/14/14/14; third wall_s: k315 23.66/22.79,
k316 7.15/6.92, k317 36.24/36.65, k318 25.58/25.47 (wall_s is
resource-dependent). Raw 16-hex shas (this host, for the record):
k315 p1..p4 a86818d1/a86818d1/31d6cdab/31d6cdab (wall straddle),
third a0d5964d/8137fb76; k316 p1..p4 f3272e2f x4, third
be2cc05f/89fb15b8; k317 p1..p4 3c1921dd/62001d23 x3, third
2290f763/cd251b12; k318 p1..p4 b23b3fe3 x4, third
f14962a4/2085e54c.

Four consecutive class-16930 LOSS rows; class 16930 stays UNKNOWN
(losses do not close a class), and no class status changed.

## Chain extension pins k315-end..k318-end (hypothetical, owner-pending)

Appending this session's measured rows to the canonical k314-end
chain under the published serialization rule:

- **k315-end a2fa61237115f3588da12b6ab6b4ce661652f5a6047835ac783754feb142bbc9
  (7,223 rows)**
- **k316-end c1d6ffc00671f2525ced5eb916d8bcad200732afa115cb81263f828009d283dc
  (7,224 rows)**
- **k317-end 94372aa960f207be5c6c5fd59f2f6106f435d169638a4584d48e4c72e6601375
  (7,225 rows)**
- **k318-end d8376e4bea07bfb890d6bc0469d6b9a2efc93a8e9840a4a061d2131bbf7348d8
  (7,226 rows)**

All four pins are hypothetical until the chain owner adopts the
rows (k33 precedent); the pinned k314-end state remains the head
of record.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- All k315..k318 rows are adoption-pending scratch; no verdict
  adopted, no class flipped, no WIN rows this session.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All four targets closed under the 15M cap with no cutoff rows.
- The full-chain rebuild is a serialization/reproducibility
  result only; it asserts no new verdicts.

## Next candidates

- Continue class 16930: probe_order 5..7 (1152921504875282688:272
  legal 89, 1152921504673955840:66624 legal 90,
  1152921504875282432:784 legal 80) then deeper worklist rows;
  26 unknown children of class 16930 at the k314-end state (22
  after the four LOSS scratches, owner-pending).
- Merge/conflict guard: hourly lane runs in parallel; fetch latest
  main before any further push (HEAD at push time 01da8456).
