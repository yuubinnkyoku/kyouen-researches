# n11 202nd host: second-host verification of the 198th kit (class-8956 segment 1288-1341 battery)

Experiment date: 2026-12-07 (~15:55-16:4xZ session). The 198th kit
(published by the 197th-host session, commit `9f6e4602`) measured
probe-worklist rows 1288..1341 (54 rows, all serving_class 8956) at a
15M gate budget with 4 fresh-cold passes per row and a pinned
third_impl.js A/B pair, resolving 54/54 rows (3 WIN r1292/r1321/r1332,
51 LOSS, 0 INDET) with two-implementation agreement 54/54. This kit
re-verifies that publication on an independent host without
re-running any search: every published aggregate is re-derived from
the raw transcripts in a byte-exact mirror of the 198th kit.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (8956
included) are UNKNOWN at all times. No verdict is consumed by this
verification; all rows remain adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Mirror intake (zero manual transcription)

- All 69 kit files fetched from live main via the GitHub App
  connector and written through a sentinel-delimited pipe (no manual
  retyping). `MANIFEST-sha256`: 68/68 file hashes exact, README pinned
  hash exact; MANIFEST self-hash pinned
  `3d553d3575dca918911c750ffbf4357d49108e34252d570adb8d06e18ecab7e2`.
- An environment reset destroyed the first (non-persistent) mirror
  mid-session; the mirror was rebuilt under the persistent knowledge
  mount and re-verified 68/68 before any gate ran. Both builds
  produced the identical MANIFEST self-hash.

## Re-derivation from raw transcripts (19 gates, ALL PASS)

- k18cal: 2 passes node-exact `88,0,15000000,2,2794769`, third
  prefix `third,k18cal,5,88,88,2,3206199,1825665`, k18 input pin
  exact.
- Gate transcripts: 864 tagged lines = 54 rows x 4 passes x 4 lines;
  per row all 4 passes node-exact on (legal,is_or,budget,result,nodes);
  key_lo/key_hi and legal match the facts file 54/54; budget 15M
  everywhere (no 30M escalation in this segment).
- Third transcripts: 108 tagged lines; A/B node-identical on all
  fields except the A/B tag and wallS, 54/54; keys/legal vs facts.
- Two-implementation agreement 54/54 (gate verdict == third verdict).
- `results-gate-8956.csv` re-derived line-by-line from the
  transcripts + facts and compared byte-exact (55 lines including
  header).
- `verify-report-8956.txt` re-derived field-exact: win=3 loss=51
  indef=0, win_rows=[1292, 1321, 1332], two_impl 54/54, BAD=0.
- Bookkeeping sums re-derived exact: gate resolving node sum
  304,834,840; third resolving node sum 352,512,952.
- WIN rows node-exact vs the 198th README pins: r1292 (key
  1153484729438175232:1040, legal 82, gate 4,296,620, third
  4,902,153), r1321 (key 1152921779484753920:1048, legal 80, gate
  9,512,876, third 11,198,331), r1332 (key 1152921779484753920:1072,
  legal 76, gate 8,241,616, third 9,555,487).
- Incident records re-checked against the transcripts:
  - r1331 pp1 restoration: pp1 wall_s=28 (fresh-cold restoration
    run), 4/4 node-exact `97,0,15000000,2,5651361`, third result=2 @
    6,635,096 (A/B node-identical) — the 198th README's four-way
    corroboration claim is confirmed on this host from the shipped
    records.
  - r1324 duplicate-overwrite: third wallS 67.59 (A) / 69.61 (B)
    with node fields identical, gate `99,0,15000000,2,8034775` —
    matches the disclosed duplicate-driver re-run overwrite.
- Lane log: exactly 4 LANE8956_START banners (pids 4199 / 3397 /
  12513 / 372, pins `bin=36542394eb3f7ab0 third=08ea958ff59c3234`
  on every banner), 54 per-row gate lines and 54 third lines each
  matching the transcripts node-exact, 54 row START lines matching
  the facts keys/legal, 90 SKIP lines, LANE8956_DONE 14:58:12Z.
- queue.txt = rows 1288..1341 in order; facts file 54 rows; all 54
  per-row input CSVs key/legal-consistent with the facts.
- README protocol pins present (gate binary, third_impl, worklist).
- Re-derivation record shipped as
  `output/rederivation-data.json` (per-row gate/third values, counts,
  sums; deterministic JSON) and compared byte-exact on every
  verification run (gate 4.1).

## Tamper controls (live-measured, then pinned)

Each control mutates a copy of the mirror; the listed gates FAIL
(rc=1, fail-closed, no false PASS observed):

- T1 MANIFEST hash bump: {1.2}
- T2 append of a byte-identical duplicate of an existing gate line
  (semantically inert for derived values; disclosed): {1.2, 2.2}
- T2b interior gate node bump (r1290 pp1): {1.2, 2.2, 2.5, 2.7, 3.1, 4.1}
- T3 third B line dropped (r1290): {1.2, 2.3}
- T3b third A node bump (r1290): {1.2, 2.3, 2.5, 2.7, 3.1, 4.1}
- T4 results CSV verdict flip (r1290): {1.2, 2.5}
- T5 verify-report win=3 -> win=4: {1.2, 2.6}
- T5b verify-report line dropped: {1.2, 2.6}
- T6 lane log gate-line node tamper (r1290): {1.2, 3.1}
- T7 facts legal bump (r1290): {1.2, 2.2, 2.3, 2.5, 3.1, 3.2, 4.1}
- T8 per-row input CSV legal bump (r1290): {1.2, 3.2}
- T9 README worklist pin changed: {1.2, 3.3}
- T10 rederivation-data.json node bump: {4.1}

## Reproduction

```
python3 scripts/verify-8956-battery-shv-two-hundred-second-host.py <mirror-198>
```

`<mirror-198>` is a byte-exact mirror of
`research/experiments/n11-class8956-segment-1288-1341-battery-one-hundred-ninety-eighth-host/`
(69 files; gate 1.2 enforces the published MANIFEST). The shipped
capture is `output/second-host-verification.txt` (stdout + rc line,
3 runs byte-identical).

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes (8956 included)
UNKNOWN at all times. All rows adoption-pending scratch; verdicts NOT
consumed; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are
df-pn bookkeeping. This kit is a reproducibility verification only;
no verdict follows from it. check.py/build.py not run (sandbox has no
repo clone; customary disclosure).
