# 2026-12-18 n11 long-lane session (1700z start): parallel head reprojection withheld as redundant after field-exact cross-check of the 1630z r6 kit; r6 viable shared-key analysis kit published (queue head key-disjoint, multi-service keys mapped, blast radius <= 4)

## Context

- Resume: 1600z session end state (HEAD 8cd246e7 at session start; the
  1700z work item was "full frontier re-projection with the head as a
  fifth source", the 1600z kit's named next step).
- Epistemic: 11x11 empty board UNKNOWN; everything below is
  adoption-pending projection; verdicts NOT consumed; WIN/LOSS
  adjudication is chain-owner only.

## Item 1: the parallel full re-projection and its fate

The session computed the full 19-root head-ifadopted re-projection
independently (adaptation of the published r5 script: head as a fifth
source, 7 variants, A10-A14/X8/X9 audits, checkpointed, two runs
byte-identical, 27/27 PASS). Headline: ifadopted_h free 35->46
(board-verified), excluded_now 1,403->1,528, worklist 60,134->58,791,
viable head 5343@46; baseline_h free 32->39.

At publication time the session found the parallel 1630z session had
already published the SAME computation as
`n11-ifadopted-r6-headannex-reprojection-1630z-20261218` (their
ifadopted_r6 == this session's ifadopted_h; their ifhead == baseline_h),
plus an additional r6w layer (the 1500z 8816 WIN child folded: 8816
excluded, and the same key also excludes 8820/9030) and a stronger
bracket reproduction (X10, 32/32).

**The 1700z kit was therefore WITHHELD from main as redundant**
(staging scratch only). Instead its value was converted into an
independent cross-check of the published r6 kit:

- viable ranking: 619 rows x 14 common fields, 0 mismatches
- closure classes: 730 rows x 11 common fields, 0 mismatches
- per-root coverage: 11 common fields, 0 mismatches
- class-delta: this session's 132-row delta set == the published
  135-row set minus exactly {8816, 8820, 9030} (the r6w layer)
- headlines identical in every field, including the disclosed greedy
  worsening (joint greedy 35,816 under r6; 43,163 under ifhead)

Two independently adapted executions (different sessions, different
audit sets 27 vs 30, different checkpoint slicings, one shared r5
script lineage) agreeing field-exactly is a robustness fact for the r6
kit's numbers, recorded here; no artifact was duplicated on main.

## Item 2: r6 viable shared-key analysis kit (published)

`research/experiments/n11-r6-viable-sharedkey-analysis-1800z-20261218/`
(7 files, 3 commits 6ae72a0f/4bf11704/9d419dbc, fetch-back verified
7/7 byte-exact incl. the two CRLF CSVs). Motivation: the r6w layer
showed one WIN key excluding three classes at once -- how much key
sharing is there across the r6 queue, in both directions?

Results (all projections under the r6 stack; fail-closed ingestion
reproduces the published r6 headline and all 619 per-class unknown
counts field-exactly before any analysis output is written):

- **Queue honesty**: ranks 1-7 share zero keys with higher ranks;
  top-6 union == sum == 307. First shared key at rank 8 (6547 with
  3392). Top-50 saving 12/2,799 (0.4%). The published per-class queue
  costs do not double-count; no reordering can cheapen the head.
- **Cross-impact map**: 3,362 keys serve 2-3 viable classes (3,267 +
  95). Rank-1 class 5343: 5 of its 46 keys serve 6 other viable
  classes (ranks 170-608); 44/46 keys serve 2+ unknown classes.
  A WIN on a multi-service key excludes every viable class it serves
  (the 8816/8820/9030 mechanism, mapped in full in
  multi-service-keys.csv); a LOSS shrinks all of them.
- **Full-universe blast radius**: 957,643 distinct unknown keys over
  the 32,985 unknown classes; radius distribution 1: 5,059 / 2:
  44,420 / 3: 77,695 / 4: 830,469; max 4. No single measurement can
  exclude more than 4 unknown classes under r6. The 8816 triple
  (radius 3) is verified at key level (s5_index 313364's blast radius
  is exactly the triple, matching the published r6w delta).
- Closure-scope fact: 54,368 distinct unknown keys over the 730 r6
  closure classes (measured; no identity claimed with the published
  worklist_total 58,791, which is a greedy-machinery planning
  quantity).

13/13 audits PASS, deterministic (two runs byte-identical), ~4 s.

## Parallel activity recorded

- 1630z session: r6 head-annex reprojection kit (see above) + r6w
  layer (8816/8820/9030 excluded by the 1500z WIN child).
- Fast lane 1530z addendum-4 (K2629, HEAD 62372974 at this session's
  last main check): enumeration bug disclosure, threat-zone census,
  Theorem Q, Lemma M2. No interaction with this session's paths.

## Lessons

- Check main for parallel kits BEFORE publishing same-scope work; an
  hourly-cadence lane WILL collide. A redundant computation is still
  convertible into an independent-reproduction certificate -- but only
  if it is withheld, cross-checked, and recorded, not duplicated.
- Python's csv module writes CRLF by default; the repo's published
  CSVs are CRLF, so this matches convention, but get_file_contents
  normalizes CRLF->LF on read-back -- fetch-back verification of CRLF
  files must reconstruct the line endings before sha256 (done here,
  2/2).
- The 1700z kit's variant checkpoint (pickle) stores per-class
  unknown COUNTS but not the key lists; key-level analysis needs a
  fresh lean pass over the graph (cheap, ~4 s), not a variant rerun.

## Next (resume for the next session)

1. The r6 critical path is unchanged and now proven cost-honest:
   5343@46 first, then 13342@50, 5473/16957@51, 15601@54. A 5343
   battery also moves 6 other viable classes (ranks 170-608) and ~44
   co-served unknown classes per the new kit.
2. Chain-owner decisions pending: (a) annex the November head (r6:
   free 46), (b) adopt the 1500z 8816 WIN child (r6w: excludes
   8816/8820/9030; blast radius readable from multi-service-keys.csv).
3. Cross-check harvest: when the 1615z (16757) / 1630z (23963)
   batteries publish, join their rows against the head (expect
   node-exact; any mismatch is a red-flag fact for the annex decision).
4. The withheld 1700z staging tree remains local scratch; nothing on
   main references it.

11x11 UNKNOWN. Verdicts not consumed. Head-adoption statements are
projections conditional on the chain owner's annex decision.
