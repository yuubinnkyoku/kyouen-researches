# n11 class-12857 segment battery (rows 1234-1287) — 193rd host (nominal)

Lane battery for probe worklist rows 1234..1287 (54 rows, complete
serving_class 12857), run by the 164th-prep lane driver
(`_n11-164th-class12857-lane`, staged 2026-12-06). Published as
`research/experiments/n11-class12857-segment-1234-1287-battery-one-hundred-ninety-third-host/`
(69 files: README.md, MANIFEST-sha256, queue.txt, input/ 56,
output/ 6, scripts/ 4).

## Protocol

Same as the preceding segment batteries: per row 4 fresh-cold gate
passes at 15M node budget (node-exact replay fields 4-8), 4/4 INDET
escalation to 30M, third-impl A/B pair at the resolving cap
(node-identical fields 1-8,10-), k18 calibration before/after.
Engine pins identical to all prior lanes (host_bin 36542394...,
third_impl.js 08ea958f...).

## Results (assembler BAD=0)

- 54/54 measured. result=1: rows 1234, 1272, 1275, 1278, 1282 (5).
  result=2: 48 rows. INDET: r1254 (key 1188950301626863648:0, legal
  95; 4/4 INDET at 15M and 30M, third INDET at 30M).
- Caps: 52 rows at 15M, 2 rows at 30M (r1234 resolved, r1254 INDET).
- Two-impl A/B agreement 53/53.
- Duplicate keys cross vs rows 1..1233: r1264=r560 and r1271=r613,
  both re-measured fresh and node-exact against the published
  96th/127th and 128th/129th host values (third nodes 2,611,493 /
  2,052,695; expansions 1,564,870 / 1,176,321; ttOverwrites 12270 /
  1302; every non-wallS field exact).
- r1254 is the segment's only fully-INDET row; a separate 100M indef
  battery (staged as _n11-188th-r1254-indef100m-battery, ordinal
  re-checked at its own publish) had its gate stage resolve result=1
  nodes=40,839,599 on the parallel host at 13:19:33Z, third pair
  pending at this kit's publication. This kit records only the
  lane-level measurements.

## Driver history (honest record)

Four LANE12857_START banners in the shipped log (10:54:42Z, 11:25:26Z,
12:03:59Z, 13:26:05Z): three mid-segment driver deaths (environment
resets; the last killed the driver right after r1282 third.A at
13:01:07Z), every restart resume-safe via per-pass/per-row .done
guards (70 SKIP lines), queue complete at 13:41:50Z. No row measured
twice; the final driver verified all 54 .done markers.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2, all closure classes (12857 included) remain
UNKNOWN at every point. All rows adoption-pending scratch; verdicts NOT
consumed; WIN/LOSS adjudication is chain-owner only. nodes/wall_s are
df-pn bookkeeping. check.py/build.py not run (no repo checkout in the
measurement sandbox; disclosed per convention).
