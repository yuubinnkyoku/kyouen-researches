# n11 pin-horizon forward side measurement claim, batch 3 (2026-12-14 long-term lane session 1600z, ~15:47Z)

Third batch of the same session (1530z: claim b4e0172d, kit 2aa7bc5a,
3/3 node-exact; 1540z: claim dc09f2ed, batch in flight with 4/6 rows
node-exact so far). This batch discharges six more cheap future pin
obligations from the 1515z pin-horizon decomposition (454bcc55 /
49d56e5a), the next-cheapest after the 1540z six. Same design, same
in-driver partner comparison, same caps (15M/15M). The driver launches
when the 1540z batch completes (keeps at most 2 single-threaded
processes in this container).

## Pre-claim verification (this session, machine-checked 15:44-15:46Z)

- Pinned worklist `probe-worklist.csv` (202992f5...). Dup groups
  re-derived by python csv STRING comparison; each of the six target
  groups has EXACTLY 2 members:
  - r21162 == r1668 — key `1154047404513705984:71303168`, s5_index
    540481, legal 80, classes 33069 / 16008
  - r48489 == r2012 — key `1155173304688971776:16`, s5_index
    664453, legal 96, classes 20080 / 22637
  - r3622 == r1185 — key `1152921779484754945:70368744177664`,
    s5_index 224784, legal 92, classes 6547 / 34948
  - r52556 == r2109 — key `1152921504673955840:16843776`, s5_index
    763374, legal 106, classes 23961 / 23960
  - r36048 == r953 — key `1152925971641270272:16`, s5_index
    750244, legal 88, classes 23337 / 23482
  - r10164 == r768 — key `1152925919833292832:0`, s5_index
    348928, legal 88, classes 13616 / 10968
- None of the six target rows is measured in any side bank on the
  mount (checked); their classes (33069, 20080, 6547, 23961, 23337,
  13616) have no staged lane.
- Partner ledgers re-read from the knowledge mount this session (all
  gate 4/4 node-exact + third pair-identical @15M):
  - r1668 (171st-class16008): gate `80,0,15000000,2,1868186`; third
    2 nodes=2100283 secondary=1277709 ttOverwrites=2453
  - r2012 (210th-class22637): gate `96,0,15000000,2,1883580`; third
    2 nodes=2138153 secondary=1239545 ttOverwrites=1774
  - r1185 (163rd-class34948): gate `92,0,15000000,2,1892047`; third
    2 nodes=2148485 secondary=1287969 ttOverwrites=1823
  - r2109 (212th-class23960): gate `106,0,15000000,2,1916446`; third
    2 nodes=2163152 secondary=1287265 ttOverwrites=1996
  - r953 (154th-class23482): gate `88,0,15000000,2,1917480`; third
    2 nodes=2174863 secondary=1285073 ttOverwrites=2875
  - r768 (153rd-class10968): gate `88,0,15000000,2,1927245`; third
    2 nodes=2195092 secondary=1288862 ttOverwrites=4327
- Source lane binaries re-pinned from `_n11-171st-class16008-lane`
  (a partner lane): bin/host_bin `36542394eb3f7ab0...`,
  third/third_impl.js `08ea958f...` (fleet pins, verified).

## Measurement design (claim-before-measure)

Identical to the 1530z/1540z batches: gate 4 fresh-cold passes @15M
node-exact on replay fields 4-8; third A/B pair @15M node-identical
on fields 1-8,10- (wallS excluded); expected partner ledgers pinned
verbatim in the driver; IN-DRIVER GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH checks; PINHZ3_CONFLICT logged without aborting
remaining rows; HARDENED; RESUME-SAFE. Bank:
`_n11-pinhorizon-side-1600z-20261214-bank`.

## CPU disclosure

A 2nd single-threaded process in this container alongside lane5596
for its duration (partner gate nodes 1.87M-1.93M, third 2.10M-2.20M;
expected ~15-25 min total, nice 19). Fleet-wide briefly 5
single-threaded drivers, back to 4 at batch end; no lane is
preempted or modified.

## Epistemic status (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; nodes are ledger
counts. All rows remain adoption-pending scratch; verdicts are NOT
consumed here; WIN/LOSS adjudication is chain-owner-only.
