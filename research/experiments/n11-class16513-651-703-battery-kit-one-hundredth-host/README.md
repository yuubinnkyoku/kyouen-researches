# n11 class-16513 battery kit (100th host)

Standard 11x11 lane, long-term lane. Class 16513 (the last completely untouched
class of the r528-end frontier window 529-703), rows 651..703, 53 rows.

## Scope

- Full two-implementation battery per row: gate 4-pass (pp1..pp4, fresh-cold,
  budget 15M, escalation to 30M on cap/INDET) + third_impl pair (r0/r1, cap 15M,
  escalation to 30M on runlimit).
- Chain extension pins are DEFERRED until the ladder reaches row 651
  (rows 529..650 must be measured and inserted first). This kit publishes
  measurement evidence only; insertion/pinning is a later host's step,
  following the 93rd-host premeasure precedent.
- All rows are adoption-pending scratch. WIN/LOSS adjudication belongs to the
  chain owner. The standard 11x11 empty board, 19 central-reply roots,
  two-stone root {60,27}, third move {100,108}, S2 and every closure class
  (16513 included) remain UNKNOWN at all times. Verdicts are not consumed.

## Environment pins (all verified this host before any measurement)

- gate sources: kyouen_dfpn_root.cpp sha256 9193f5b6..., kyouen_residual_micro.hpp
  5976935d..., n11_s5_quarantine.hpp 2e36d694... (byte-identical to the trio pins
  used by every host since the 94th).
- gate binary: reused ELF built by the 97th host from the pinned trio with
  zig 0.13.0 (tarball d45312e6...); exec bit restored locally.
- third_impl.js sha256 08ea958f... (pin unchanged since the 94th host).
- k18 calibration (this host, published in raws/): gate 4/4 node-exact
  result=2 nodes=2,794,769; third pair node-identical verdict=2 nodes=3,206,199
  clean ttOverwrites=66,792. Byte-identical to the published calibration values.

## Input

- input/r651.input.csv .. input/r703.input.csv: one line each,
  `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, LF-terminated.
- input/input-manifest-651-703.txt: per-file sha256 + s5 index + lo/hi/legal.
- Keys cross-checked 53/53 against BOTH
  n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv
  (lines 123..175) and
  n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/coverage-map-520-703-r528end.csv
  (probe_order 651..703, serving_class 16513, evidence_status none). 0 mismatch.

## Raw output format

- raws/rNNN.pp1..4.out: `replay,id,stones,legal,is_or,budget,result,nodes,wall_s,lo,hi`
  (result 1=WIN 2=LOSS 0=cap/INDET).
- raws/rNNN.t.r0/r1.out: `third,row,stones,legal,legal,verdict,nodes,ttHits,wall_s,lo,hi,status,...`
  (status clean / runlimit:cap). Escalated 30M runs use suffix .e30.
- .err files are omitted from the publication: gate errs are 0 bytes, third errs
  contain only the node UNDICI experimental-agent warning (no measurement content).

## Status

- Battery launched 2026-12-04 03:24 UTC; results are appended incrementally to
  output/battery-summary-651-703.csv. This README is updated by the results
  commit when the battery completes.

## Status update (131st host, 2026-12-05)

This battery died unpublished: no `output/battery-summary-651-703.csv`
was ever committed, and the kit remains input-only. The third-impl
half of this battery is now complete via the 131st-host premeasure
kit (`n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host`,
commit `0669f8dc`): all 53 rows measured with the same pinned
third_impl.js and the same 15M/30M protocol, 44 WIN(1) + 7 LOSS(2)
+ 2 INDET-at-30M (rows 660, 695, runlimit:cap at both caps),
51/51 resolved pairs node-identical, three-instance convergence
with a concurrent lane session. Rows 660 and 695 remain unresolved
by third-impl and are the segment's hard rows. The gate 4-pass
half of the battery remains open (no gate run of this segment has
been published); gate confirmation of the 51 resolved rows is the
next step, per the 93rd-host premeasure precedent. All rows remain
adoption-pending scratch; no verdict is consumed.
