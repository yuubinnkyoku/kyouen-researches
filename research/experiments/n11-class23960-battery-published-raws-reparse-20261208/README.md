# n11 219th-kit independent re-parse verification: ALL PASS (two-session-race kit; final published state verified end-to-end)

Experiment date: 2026-12-08 (~03:0xZ), by the 2026-12-08 long-term-lane
session (the same session that pushed the kit's first full publication
`f67abc3e` at 02:45:58Z, 68 seconds before a parallel session's
4-commit publication of the same directory; see the session log
section 5, commit `9e0959c5`). This experiment independently re-parses
the FINAL published state (the parallel session's README/MANIFEST/
byte-midpoint parts + the byte-identical shared files) from the
published blobs only.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Mirror provenance (published bytes only)

Every mirror file is one of:
- byte-identical to the published blob (git blob-sha1 match against
  the repo listing, checked 2026-12-08 ~03:0xZ: input 57/57, scripts
  4/4, queue.txt, lane log, raw-k18cal, raw-third, results CSV,
  verify report), or
- the published README.md / MANIFEST-sha256 fetched from main, or
- the two raw-gate-passes parts reconstructed as `head -c 39501` /
  `tail -c 39502` of the lane-local raw, sha256-verified equal to the
  published pins (`e3aec45a...` / `4969b830...`).

Check A re-verifies every MANIFEST pin against the mirror regardless,
so the provenance claim is itself machine-checked.

## Result: ALL PASS, 0 FAILS

- **A. MANIFEST pins 70/70** (every published pin matches the
  mirror bytes).
- **B.** The two parts concatenate byte-exact to the lane-local raw
  (79,003B). Boundary fact, recorded not failing: the published
  midpoint BYTE split cuts the `r2083,15000000,pp1,...` line
  (part1of2 ends `r2083,15`, part2of2 begins `000000,pp1,`) —
  concatenation is mandatory before any script touches the parts
  (the census-addendum lesson, commit `4925ba8034`). 224 replay
  blocks parsed; 55/55 rows with 4/4 node-exact gate passes; one
  30M escalation re-derived: r2067 (result=2 @17,754,847).
- **C.** third A/B pairs node-identical 55/55 (wallS excluded);
  resolving caps re-derived.
- **D.** k18cal gate 2/2 exact `88,0,15000000,2,2794769`; third
  prefix `third,k18cal,5,88,88,2,3206199,1825665`.
- **E.** facts-vs-transcripts key/legal agreement 55/55.
- **F.** two-implementation verdict agreement 55/55.
- **G.** re-derived results vs published results-gate-23960.csv:
  field-exact 55/55.
- **H.** tally re-derived: win=2 [2065, 2102], loss=53, indef=0;
  verify-report tokens all present.
- **I.** duplicate group **r2099 = r968 closed node-exact against
  the class-23482 lane's own raw files** (gate verdict=2 @4,978,251
  and third verdict=2 @5,656,829, partner-lane direct comparison,
  independent of the census pin). r2086 = r2047 is a forward
  cross-check pending the in-flight 22637 lane; r2065 = r6 and
  r2107 = r73 are first measurements (no anchor to check).

The published kit is therefore independently verifiable end-to-end
in its final (parallel-session) state: pins, transcripts, CSV,
report and the dup-group closure all reproduce from the published
bytes plus the partner lane raws.

## Documentation discrepancies recorded (not corrected, per the concurrent-write rule)

1. The published README describes the parts split as "midpoint byte
   split, direct concatenation reconstructs" but does not warn that a
   line is CUT at the boundary (part1of2's last line is the fragment
   `r2083,15`). Re-parsers must concatenate before parsing.
2. The published README's log caveat ("the lane log begins at
   20:46:10Z with a k18cal OK line") and header ("first launch
   ~20:0xZ") do not match the published lane23960.log, which begins
   at 20:44:23Z with `LANE23960_START pid=1027` (generation 1);
   no pre-20:44:23 generation appears in it. Non-load-bearing
   (per-row .done/.third.done guards + the 224 replay transcripts
   carry the per-row ground truth).

## Files

- `README.md` (this file), `reparse_219kit.py` (the verifier;
  deliberately structured differently from the published assembler
  so agreement is evidence, not tautology), `reparse-output.txt`
  (raw run output, exit 0), `MANIFEST-sha256` (pins the other three
  files; itself excluded).

check.py / build.py were not run in this session (convention
disclosure as in prior kits). Verdicts NOT consumed; 11x11 UNKNOWN.
