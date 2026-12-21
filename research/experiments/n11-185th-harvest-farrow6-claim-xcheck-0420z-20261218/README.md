# n11 185th-harvest + farrow6-claim + 0840z-xcheck third-party verification (0420z long-lane session, 2026-12-18)

Independent third-party cross-check, from published repo data only, of:
1. the 185th class-14102 lane harvest kit research/experiments/n11-185th-lane-harvest-0910z-20261216/
   (claim af0d248f, 2026-12-16 09:13:52Z),
2. the farrow6 harvest claim (0b8c0bc7, 15:01:28Z), whose kit was never published, and
3. the 0840z r26286-battery-xcheck kit research/experiments/n11-r26286-battery-xcheck-0840z-20261216/
   (the kit that certified the post-b33 forward-side EMPTY milestone; never third-party checked
   before this session).

Environment: scheduled-task session with NO filesystem access and NO mount. All fetches via
the GitHub API (public main only); hashing with an independent pure-JS SHA-256 (self-test PASS
vs "abc" and empty input). check.py/build.py not run (no repo checkout; n11-lane convention).
PC unreachable.

## Results summary (all PASS)

| leg | target | result |
|-----|--------|--------|
| X0  | 185th harvest kit, 24 files vs MANIFEST-sha256 (fresh re-fetch) | 24/24 MATCH, 0 BAD (incl. 336,767-char walk-index-0913z.txt) |
| XR  | results-gate-14102.csv re-derived from raws, own parser, all 9 fields | 56/56 MATCH, 0 mismatches; aggregates match (win=14, loss=40, indef=2, two_impl 52/52, hi=0 keys 26) |
| XP  | cross-kit pins r3293 / r3338 / k18cal | all reproduced (vs r26286 battery kit, 143rd pin + 0855z erratum, r2378 claim) |
| X0' | 0840z r26286-battery-xcheck kit, 23 files vs MANIFEST-sha256 | 23/23 MATCH, 0 BAD |
| X4' | 0840z remeasure raws parsed; r3293/r26286 duppin pin | reproduced from public data: gate 4/4 node-exact 2 @3,694,271; third pair-identical 2 @4,296,829 (quads=95670, ttOverwrites=454819, memoPower=22) |
| XF  | farrow6 partner pins re-extracted from 223rd lane raws (10237 kit) | 6/6 match the 1605z postnote pre-commitment table; consistent with claim 0b8c0bc7 |
| X3  | claim ordering, 6 commits | all consistent (public timestamps) |

Per-leg evidence: output/ (hash tables, re-derivation report, pin parses, ordering, audit).

## XR - independent re-derivation (185th kit)
Own parser, no code sharing with kit scripts. raw-gate-passes.txt: 1,104 lines (43 rows with
4 gate passes @15M + 13 rows escalated to 30M; 56 rows total); raw-third.txt: 128 lines.
All 56 rows of results-gate-14102.csv re-derived on all 9 fields: 56/56 full match, zero
mismatches. Aggregates match the published assemble/verify reports: win=14 (rows 3285, 3286,
3287, 3289, 3308, 3309, 3311, 3312, 3316, 3321, 3324, 3327, 3332, 3333), loss=40, indef=2
(r3310, r3326), two_impl 52/52 agree, hi=0 keys 26, all gate passes 4/4 node-exact, 52 third
pairs all "identical".

Own-bug disclosure: the first version of this session's replay parser had off-by-one field
indices; detected immediately via systematic mismatches, fixed, re-run clean. The published
kit data was never at fault.

## XP - cross-kit pins (185th kit)
- r3293: gate result=2 @3,694,271 / third result=2 @4,296,829 - matches the r26286 duppin
  battery kit pins (key 1154328879490400289:0, legal 88).
- r3338: gate 2 @7,230,832 (matches the 143rd pin), third 2 @8,342,021 (confirms the 0855z
  erratum correction).
- k18cal: gate 2 passes node-exact 88,0,15000000,2,2794769; third k18cal 3206199,1825665
  (matches the r2378 claim pins).

## X4' - 0840z remeasure raws (further public vantage on the pin)
The remeasure raws carry the pin exactly: pp1-pp4 all node-exact
"88,0,15000000,2,3694271"; third A/B pair-identical "2 @4,296,829" with equal internal
counters (quads=95670, ttOverwrites=454819, memoPower=22); measure.log pre-states the pins at
START. The r3293/r26286 duppin pin is now reproduced across three published raw sets (185th
lane r3293, 0910z r26286 battery, 0840z remeasure), all parsed independently from public data.

## XF - farrow6 claim partner pins
The farrow6 harvest kit was never published (claim 0b8c0bc7 only). The 223rd lane raws
(10237 kit, hash-verified) yield all 6 partner pins exactly as pre-committed in the 1605z
postnote table (r3073, r3064, r3065, r3067, r3093, r3101; all result=2 @15M, 4/4 node-exact,
pairs identical), consistent with the claim's stated values. This verifies the partner side and
the claim's internal consistency; the lane side (6 rows, win=0 loss=6, dup_pin_exact 6/6)
remains publicly unverifiable until that kit is published.

## X3 - claim ordering
Six claims verified by public commit timestamp (af0d248f 09:13:52Z, f1d02e9e 09:27:51Z,
289a1083 14:54:39Z, 0b8c0bc7 15:01:28Z, 11504911 15:05:38Z, a54d2975 15:25:53Z); all
orderings consistent. FARROW6_DONE 15:00:38Z and lane launch 14:54:53Z are mount facts cited
in claim messages, not independently verifiable (disclosed).

## Epistemic status
- 11x11 empty board: UNKNOWN (unchanged). result=1/2 are per-row df-pn engine results, NOT
  board verdicts. Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is chain-owner only.
- Post-b33 pin-horizon forward-side obligation set: EMPTY (unchanged; the certifying kit's
  files and remeasure raws verified this session).
- check.py/build.py not run (no repo checkout; n11-lane convention). PC unreachable; no mount
  (scheduled task).

## Addendum (same session): X0 of the 0910z r26286-duppin-side battery kit
The 0910z battery kit research/experiments/n11-r26286-duppin-side-0910z-20261216/ (22 files +
MANIFEST) was also fully hash-verified: 22/22 MATCH, 0 BAD, including the 336,889-char
walk-index-0930z.txt (sha256 59f37e45..., exactly the value the 0840z kit's reconstruction
evidence asserted). Its third pair parses node-identical to the 0840z remeasure (2 @4,296,829,
expansions=2,345,023, quads=95670, ttOverwrites=454819, memoPower=22) with distinct wall times
(12.62/12.91 vs 12.61/12.86), and its measure.log differs: the two kits are genuinely
separate deterministic runs. Gate .out/.err, done, input.csv and the x5empty logs are
byte-identical across the two kits (deterministic node-exact outputs; integer wall seconds
coincided). The r26286 side of the duppin pin is now verified at two independent published
measurements plus the 185th lane r3293 raws. Evidence: output/x0-0910z-duppin-kit-hashcheck.txt

## Addendum 2 (same session): X0 of the 223rd lane harvest kit (10237)
The 223rd kit research/experiments/n11-10237-lane-harvest-1420z-20261216/ (17 files + MANIFEST),
the source of the farrow6 partner pins (XF leg), was fully hash-verified: 17/17 MATCH, 0 BAD.
Its raw-gate-passes.txt and raw-third.txt were already hash-verified in the XF leg and are
re-verified in this pass. The XF leg's partner-pin re-extraction therefore stands on a fully
integrity-verified source kit. Evidence: output/x0-10237-kit-hashcheck.txt
## Addendum 3 (same session): X0 of the 1520z 10237/8247 harvest xcheck kit
The 1520z xcheck kit research/experiments/n11-10237-8247-harvest-xcheck-1520z-20261216/
(18 files) - the direct predecessor third-party verification of the 10237/8247 lane harvests -
was fully hash-verified: 18/18 MATCH, 0 BAD. Together with addendum 2, the verification chain
around the 10237 harvest (the XF leg's source) is now integrity-verified at two layers: the
harvest kit itself and its prior xcheck kit. Evidence: output/x0-1520z-xcheck-kit-hashcheck.txt
