# n11 class-14338 battery (218th host kit) independent re-parse verification from published raw transcripts

Experiment date: 2026-12-08 (~02:0x-02:2xZ UTC, long-term-lane session).
Point-in-time verification record; **no host ordinal** (same convention
as the class-16686 and class-14295 published-raws re-parses, commits
`ef448af2` / `c136eb20`).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## What was verified

The 218th host kit (`research/experiments/n11-class14338-segment-1891-1945-battery-two-hundred-eighteenth-host/`,
published 2026-12-08 01:41-01:43Z; first attempt mis-rooted at the
repo root and fully repaired, then republished at the correct path as
commits `5a67b03a`/`a829ea6f`/`2c11d548` (mis-rooted) and
`cc4866c5`/`0a0af03b`/`eeb31615` (correct path) with 69 root-stray
cleanups `909b7bf3`..`a7fa4bf6`) claims: 55/55 rows measured
(queue rows 1891-1945), **7 WIN [1893, 1894, 1898, 1901, 1940, 1941,
1942] / 48 LOSS / 0 INDET**, one 30M escalation (r1942: 15M 4/4 INDET
-> 30M result=1 @17,980,263 gate / @21,028,610 third),
two-implementation agreement 55/55, BAD=0, and dup cross-check
anchors r1893=r1732 (class-6040 lane) and r1895=r1717 (class-5535
lane; forward prediction, r1895 measured first).

This experiment re-derives every per-row verdict **from the kit's
published raw transcripts only**, with a verifier written from
scratch for this purpose (`reparse_218kit.py`; single-pass
dict-based parser, deliberately different in structure from the
kit's own `assemble_lane14338.py`, which is neither imported nor
re-run), and cross-checks the re-derivation against the kit's
published results CSV and verify report.

## Method

1. Fetch the kit's `MANIFEST-sha256`, `README.md`, `queue.txt`,
   `input/rows1891-1945-facts.txt`, `input/k18.input.csv`, all 7
   `output/` files and both scripts from main (fetched at `e272c618`,
   2026-12-08 01:52:30Z). Re-compute sha256 of every fetched file and
   compare against the kit's own MANIFEST pins: **13/13 exact**.
2. For the 55 per-row inputs not fetched: hash the lane-local
   counterparts in the 205th-class14338 lane staging dir and compare
   against the published MANIFEST pins: **57/57 exact** (blob-vs-
   lane-local identity; 55 row inputs + facts + k18.input.csv).
   Total pin coverage: 70/70 (every MANIFEST line except the
   MANIFEST itself).
3. Re-assemble `raw-gate-passes.txt` from its two published parts
   (byte split, not line-aligned; direct concatenation) and parse
   all 224 gate pass blocks independently.
4. Per row: exactly one resolving cap with a 4-pass set; all 4
   passes node-exact on the replay fields (stones, legal, is_or,
   budget, result, nodes; wall_s excluded); a 15M INDET verdict must
   escalate to a 4/4 node-exact 30M set.
5. Parse `raw-third.txt` independently: per row an A/B pair at the
   resolving third cap, node-identical on all fields except wall_s;
   third result must agree with the gate result.
6. Re-derive the k18 calibration records from `raw-k18cal.txt`
   (gate 2 passes `88,0,15000000,2,2794769` node-exact; third prefix
   `third,k18cal,5,88,88,2,3206199,1825665`).
7. Cross-check all 55 rows field-by-field against the published
   `results-gate-14338.csv` (key, legal, cap, verdict, nodes,
   third_verdict, third_nodes, third_cap, third_pair=identical).
8. Re-tally WIN/LOSS/INDET and compare with the published
   verify-report claims.
9. Re-derive the two cross-segment duplicate groups from the
   published transcripts and compare node-for-node against the
   partner lanes' own raw files (local 173rd-class6040 and
   172nd-class5535 lane outputs), excluding row-id and wall_s.

## Result: ALL PASS (rc=0)

- [1] MANIFEST pins: 13/13 fetched published files + 57/57
  lane-local counterparts sha256-exact (70/70 total).
- [2] gate re-parse: **55/55** rows resolved with 4/4 node-exact
  passes (wall_s excluded); 224 blocks parsed; the only escalation
  is r1942 (15M 4/4 INDET -> 30M 4/4 node-exact result=1
  @17,980,263), exactly as published.
- [3] k18cal: gate 2 passes exact; third prefix exact.
- [4] third re-parse: **55/55** rows A/B node-identical at the
  resolving cap, result agrees with gate (two-impl agreement
  55/55).
- [5] facts-vs-transcripts: key and legal agree for every row
  (gate transcript key_lo:key_hi vs facts key; gate legal and third
  declared/derived legal vs facts legal).
- [6] results CSV cross-check: **55/55** rows agree with the
  independent re-derivation, all 9 fields each.
- [7] tally: win=7 loss=48 indef=0; win_rows=[1893, 1894, 1898,
  1901, 1940, 1941, 1942]; all verify-report claims PASS.
- [8] duplicate groups closed node-exact against the partner
  lanes' own raws:
  - **r1893 = r1732**: gate result=1 @4,642,734 nodes @15M and
    third result=1 @5,385,620 reproduced node-exact from the
    class-6040 lane raws (fresh-run cross-check, different hosts).
  - **r1895 = r1717**: gate result=2 @1,738,765 @15M and third
    result=2 @1,964,626 reproduced node-exact from the class-5535
    lane raws (forward-prediction confirmation: r1895 was measured
    first, r1717 later published with the same values).

Full machine output: `reparse-output.txt`. Verifier:
`reparse_218kit.py` (sha256 prefix `65d12d67a40ac1db`).

## Scope and honest disclosures

- This is a re-parse of published bytes, not a re-run of the
  searches: it verifies internal consistency, cross-implementation
  agreement and publish-integrity of the record, not the df-pn
  implementations themselves (those are covered by the pinned k18cal
  calibration inside the kit and by prior SHV kits).
- The 57 lane-local pin checks hash the local staging copies; they
  prove published-blob == lane-local content under the kit's own
  pins (sha256 preimage), not an independent GitHub blob fetch of
  those 55 files.
- Files were fetched from main at `e272c618` (2026-12-08 01:52:30Z);
  the kit itself was published 01:41-01:43Z. No republishing or
  modification of the kit was done.
- check.py / build.py were not run in this session (the repo was not
  fully fetched; convention disclosure as in prior kits). No
  knowledge item was created or changed; the session log records
  the operational facts.
