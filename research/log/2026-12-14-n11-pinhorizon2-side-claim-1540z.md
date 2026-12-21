# n11 pin-horizon forward side measurement claim, batch 2 (2026-12-14 long-term lane session 1540z, ~15:41Z)

Second batch of the same session (1530z batch: claim b4e0172d, kit
2aa7bc5a, 3/3 node-exact partner matches). This batch discharges six
more cheap future pin obligations from the 1515z pin-horizon
decomposition (454bcc55 / 49d56e5a), selected as the next-cheapest by
partner gate node count after the 1530z trio. Same design, same
in-driver partner comparison, same caps (15M/15M).

## Pre-claim verification (this session, machine-checked 15:39-15:41Z)

- Pinned worklist `probe-worklist.csv` (202992f5...), 63,758 rows /
  59,962 unique keys. Dup groups re-derived by python csv STRING
  comparison; each of the six target groups has EXACTLY 2 members:
  - r23952 == r2096 — key `1152921504673955840:66576`, s5_index
    753540, legal 85, classes 23777 / 23960
  - r23933 == r2046 — key `1152921504675004416:1040`, s5_index
    732414, legal 94, classes 23777 / 22637
  - r40461 == r951 — key `1152921573628313600:16`, s5_index
    743192, legal 88, classes 23034 / 23482
  - r34849 == r2262 — key `1152923737998229504:128`, s5_index
    219866, legal 84, classes 6200 / 6203
  - r30820 == r2071 — key `1152921504673955844:66560`, s5_index
    691036, legal 96, classes 21470 / 23960
  - r31507 == r927 — key `1152921573594759168:528`, s5_index
    666389, legal 92, classes 20175 / 23482
- None of the six target rows is measured in any side bank on the
  mount (checked); their classes (23777, 23034, 21470, 6200, 20175)
  have no staged lane.
- Partner ledgers re-read from the knowledge mount this session (all
  gate 4/4 node-exact + third pair-identical @15M):
  - r2096 (212th-class23960): gate `85,0,15000000,2,1156298`; third
    2 nodes=1286819 secondary=821072 ttOverwrites=6
  - r2046 (210th-class22637): gate `94,0,15000000,2,1265496`; third
    2 nodes=1414590 secondary=890494 ttOverwrites=24
  - r951 (154th-class23482): gate `88,0,15000000,2,1627985`; third
    2 nodes=1818257 secondary=1135977 ttOverwrites=369
  - r2262 (173rd-class6203): gate `84,0,15000000,2,1663169`; third
    2 nodes=1863639 secondary=1156927 ttOverwrites=420
  - r2071 (212th-class23960): gate `96,0,15000000,2,1655796`; third
    2 nodes=1869045 secondary=1110263 ttOverwrites=433
  - r927 (154th-class23482): gate `92,0,15000000,2,1767547`; third
    2 nodes=1996836 secondary=1188518 ttOverwrites=1214
- Source lane binaries re-pinned from `_n11-212th-class23960-lane`
  (a partner lane): bin/host_bin `36542394eb3f7ab0...`,
  third/third_impl.js `08ea958f...` (fleet pins, verified).

## Measurement design (claim-before-measure)

Identical to the 1530z batch: gate 4 fresh-cold passes @15M
node-exact on replay fields 4-8; third A/B pair @15M node-identical
on fields 1-8,10- (wallS excluded); expected partner ledgers pinned
verbatim in the driver; IN-DRIVER GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH checks; PINHZ2_CONFLICT logged without aborting
remaining rows; HARDENED; RESUME-SAFE. Bank:
`_n11-pinhorizon-side-1540z-20261214-bank`.

## CPU disclosure

Same as the 1530z batch: a 2nd single-threaded process in this
container alongside lane5596 for its duration (partner gate nodes
1.16M-1.77M, third 1.29M-2.00M; expected ~15-25 min total, nice 19).
Fleet-wide briefly 5 single-threaded drivers, back to 4 at batch
end; no lane is preempted or modified.

## Epistemic status (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; nodes are ledger
counts. All rows remain adoption-pending scratch; verdicts are NOT
consumed here; WIN/LOSS adjudication is chain-owner-only.
