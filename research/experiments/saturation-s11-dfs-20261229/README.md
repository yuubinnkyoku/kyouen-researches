# saturation-s11-dfs-20261229: s_11 (8/9-stone maximal safe sets on 11x11) exhaustive DFS lane kit

Date: 2026-12-29 (fast lane). Status at publication: tooling + calibration complete; the
11x11 k=8 / k=9 decisions are NOT claimed yet (see honest status below).

## Problem

s_11 = minimum size of a maximal safe set on the standard 11x11 q=4 kyouen board
(forbidden: 4 stones on a common circle or line). Published: 8 <= s_11 <= 10
(K0312 global 6/7-stone exclusion + K0320 10-stone maximal witness). Deciding
k=8 and k=9 fixes s_11 exactly and feeds K0147/K0148/K0149.

## Reformulation (standard, from the saturation lane)

A stone set S is maximal safe iff
(1) safety: no curve (circle-or-line equivalence class of the board) contains 4 stones;
(2) coverage: every non-stone point lies on a curve holding exactly 3 stones of S.

Curve tables are built by `scripts/build_curves.py` (exact integer arithmetic; circle keys
via the scaled (D,E,F,L) normal form, line keys via primitive (A,B,C)). Verification gate:
sum over curves of C(|C|,4) reproduces the published forbidden-quartet census F_8..F_11
(K0057) exactly (see output/calibration.txt).

## D4-span reduction (span mode) and its completeness argument

Claim: for the n x n board and k < s_{n-1}, the following enumeration is complete for
"k-stone maximal safe set exists?" up to D4 symmetry:

  root stone = minimum row-major-index stone, restricted to row 0, x in 0..floor((n-1)/2);
  all other stones have index strictly greater than the root;
  at least one stone in row n-1.

Proof: if a k-stone maximal safe set had both row-span <= n-2 and column-span <= n-2 it
would fit inside an axis-aligned (n-1)x(n-1) window, and maximality on the whole board
implies maximality inside that window (every window point is covered), giving a k-stone
maximal set on (n-1)x(n-1) - impossible since s_{n-1} > k. Hence some direction has span
n-1; rotate so it is the column direction: stones exist in row 0 and row n-1. Reflect
horizontally so the leftmost row-0 stone has x <= floor((n-1)/2). The minimum-index stone
is then exactly that row-0 stone (row-0 indices are the smallest), i.e. the root, and the
row-n-1 requirement holds. Every D4 orbit of a k-stone maximal set has >= 1 member of
this shape, and D4 preserves safety and maximality. QED.

For 11x11: k=8 and k=9 both satisfy k < s_10 = 10 (K0034), so span mode is valid for both.
For calibration, span mode was exercised exactly on the valid pairs (n,k) with k < s_{n-1}:
(5,3),(6,4),(7,5),(8,6),(9,7) - all UNSAT as expected (s_n > k in each case).

`rep` mode (root = any D4 representative 0<=y<=x<=floor((n-1)/2), others any index) is a
complete enumeration without the span reduction and is used for the SAT-side and small-board
calibration.

## Searcher (scripts/search.js)

Exhaustive DFS with incremental trail state:
- cnt[C] = (#stones on C) - 1, maintained via deduplicated pair scans (a curve's first
  stone contributes no pair increment; all thresholds are stated in this semantics).
- safety check is O(1): coverCnt[x] = number of 3-stone curves through x; placing x is
  unsafe iff coverCnt[x] > 0 (a 3-stone curve through x would make x the 4th stone).
- coverage accounting: coverCnt[q] (#3-stone curves through q), cnt2count[q] (#curves
  through q with >=2 stones; equals #2-stone curves through q whenever q is uncovered),
  unc (#uncovered non-stone points), nDoomed2 (#uncovered points with no 2-stone curve).
- f==1 prune: nDoomed2 > 0 => prune (the last stone can only cover points lying on one of
  its 2-stone curves); otherwise candidates for the last stone are restricted to points
  on 2-stone curves through the anchor point p* = uncovered point with minimum cnt2count.
- f==2 doomed-anchor restriction: if nDoomed2 > 0 the 7th stone is restricted to
  1-stone curves through a doomed point (sound; measured to never fire on 11x11 probes).
- span mode: row n-1 stone required; when absent at f==1 the last-stone candidates are
  restricted to row n-1.
- every witness found is re-verified from scratch by an independent checker inside the
  program (full curve rescan) before being reported.

Known bugs found and fixed during development (recorded for audit): the pair-scan cnt
off-by-one (stones-1 vs stones), event loops seeing the new stone before inS was set,
unsafe-rollback missing event side effects, rep-mode root re-placement. The final
version passed a full state-invariant checker (recomputed cnt/coverCnt/cnt2count/unc/
nDoomed2 from scratch after every placement) on 5x5 k=5 rep to completion.

## Calibration results (output/calibration.txt)

rep mode: 5x5 k=4 UNSAT / k=5 SAT(5), 6x6 k=5 UNSAT / k=6 SAT(6), 7x7 k=6 UNSAT / k=7
SAT(2 by timeout) - all match published s_n. span mode: (5,3),(6,4),(7,5),(8,6) UNSAT,
(9,7) in flight at publication. Positive control: the published 11x11 10-stone witness
(K0320) re-verified safe+maximal by the independent checker. Census gate: F_8..F_11
reproduced exactly.

## Chunked cross-session grind (scripts/run_chunks.js)

The full 6-root k=8 decision exceeds any single fast-lane session, so the search is split
into prefix chunks (root, s1..s5) driven by `run_chunks.js` (requires `search.js` v2's
`makeSearcher`/`runChunk`). Mechanics:

- A chunk that exceeds its TLE is subdivided one level deeper (fix the next stone to each
  legal index in turn). This is complete: every k-stone set has exactly one prefix per level,
  and `search.js` enumerates exactly the same candidate set for that stone, so the children
  partition the parent's remaining space.
- A chunk that times out at max depth (default 5 fixed stones beyond the root) is retried
  with a doubled TLE, first within the same session while budget remains, then by later
  sessions (escalation is recorded in the progress file).
- A chunk with a TIMEOUT record at depth < max is never re-run; it is replaced by its children.
- Progress is a JSONL file (one record per attempt: `{ts, root, s1..s5, tle, status,
  nodes, witnesses, seconds}`); it is the only cross-session state and must be committed
  to the repo periodically by the session operator.
- Coverage: `covered(c) = DONE(c) OR DONE(strict prefix of c) OR (TIMEOUT(c) at depth < max
  AND all children covered)`. All roots covered with zero witnesses => exhaustive UNSAT
  (re-verify by replaying the progress file before claiming).
- Two processes may grind disjoint root ranges (e.g. `0-2` and `3-5`) on separate progress
  files; the union of covered roots is the decision.

End-to-end validation on the known-UNSAT case 8x6 span (single run: 2101710 nodes, UNSAT):
the chunked grind with BASE_TLE=3s reaches ALL-ROOTS-DONE with zero witnesses, both in one
pass and across a simulated session boundary (budget-exit then resume); a root-split run
(roots 0-1 then 2-3 on one shared progress file) also reaches ALL-ROOTS-DONE. Prefix
completeness was additionally checked on the SAT case 5x5 k5 rep: the union of witnesses
over all 144 (root, s1) chunks equals the 3 distinct witnesses of the unrestricted run.

## Independent progress verification (scripts/verify_progress.js)

`run_chunks.js` says "UNSAT pending operator re-verification"; `verify_progress.js` IS
that re-verification. It is written independently of the runner's coverage code (same
documented semantics, separate implementation: explicit strict-prefix enumeration instead
of a key-scan) and additionally:

- validates every record (parse, span root membership, prefix monotonicity root<s1<...<s5,
  no gaps, depth <= MAX_DEPTH, non-negative nodes/witnesses);
- flags semantic anomalies: witnesses>0 without a WITNESS record, re-run of an already
  subdivided TIMEOUT chunk, records run despite a DONE strict ancestor (last two are
  harmless for correctness but indicate wasted work);
- recomputes per-root coverage and prints the frontier (uncovered TIMEOUT chunks);
- re-checks any WITNESS record independently against curves_N.json (safety + maximality);
- with `--sample CHEAPEST_N` re-executes the C cheapest DONE chunks with the searcher
  (no TLE: DONE chunks are deterministic) and requires EXACT node-count and witness-count
  matches, confirming the progress file is a faithful record of searcher outputs.

Verdict lines: `VERIFIED-ALL-ROOTS-COVERED` (zero witnesses, zero bad records: the UNSAT
evidence is complete, pending only searcher correctness, which the calibration ladder
anchors separately), `VERIFIED-PARTIAL` (no claim possible yet), `WITNESS PRESENT`
(SAT candidate; independent recheck verdict printed). A single bad record downgrades the
verdict to PARTIAL (fail-closed).

Validation of the verifier itself (2026-12-29): 7x5 span single-pass grind -> VERIFIED-
ALL-ROOTS-COVERED with doneNodes=65652 (exact ladder match) and --sample 3 exact node
matches; 7x5 span with BASE_TLE=0.15s (forces TIMEOUT subdivision) -> 99 records, 2
subdivided TIMEOUT chunks, all roots covered through children, 0 anomalies; truncated
progress file -> correctly VERIFIED-PARTIAL with frontier; injected fake WITNESS ->
recheck FAILED (unsafe curve); injected corrupt record (s2<s1) -> INVALID flagged and
verdict downgraded. Live 11x11 k=8 files (r012+r345, 49 records at test time): 0 bad
records, 0 anomalies, 0 witnesses, frontier consistent with the two running processes.

## Honest status of the 11x11 decision (NOT claimed)

Probes (output/probe-11-8-span.txt): ~2.4k-3.9k dfs-nodes/s; the first (root=0, s1=1)
subtree alone exceeds 100s; measured branching L4->L5 ~81, L5->L6 ~52, L6->L7 ~30;
the f==1 doomed2 check is the only coverage prune that fires (f2Restrict=0 throughout).
Crude extrapolation: the full 6-root k=8 decision is O(10^9..10^10) nodes, ~10-40
core-hours - beyond a single fast-lane session. Plan: cross-session chunked grind with
chunk = (root, second stone), progress persisted per chunk, resumed by later sessions.
No s_11 value is claimed here; k=8/k=9 remain undecided at publication time.

2026-12-29 follow-up (same day, second work block): the chunked grind is now running
(search.js v2 + run_chunks.js, two processes on roots 0-2 / 3-5, progress files
`output/progress-11-8-span-r012.jsonl` and `...-r345.jsonl`). Machine note: this
sandbox generation sustained ~46k dfs-nodes/s single-threaded (8x6 span: 2101710 nodes
in 45.1s), ~15x faster than the probe environment; at that rate the k=8 decision is
plausibly a few sessions of grind. Still NO s_11 value claim until all roots are covered.

## Reproduce

  python3 scripts/build_curves.py          # writes curves_5..11.json at the kit root
  node scripts/search.js 7 6 rep 0         # expect UNSAT (s_7=7)
  node scripts/search.js 11 8 span 300    # partial run; TIMEOUT lines mark incompleteness
  node scripts/verify_progress.js 11 8 span 5 output/progress-11-8-span-r012.jsonl output/progress-11-8-span-r345.jsonl --sample 2

Verdict line semantics: "DONE ... verdict=UNSAT(roots covered)" is a valid exhaustive-UNSAT
statement ONLY if no PARTIAL-TIMEOUT line precedes it; PARTIAL-TIMEOUT runs make no claim.
