# n11-31157 907132/908550 cross-host xcheck (0900z session, 2026-12-22)

Independent fresh cold-start re-measure of the two class-31157 keys that the
0750z session measured in its slice1b resume and published as rck1
(commit 6aea038165, 09:24:57Z):

- 907132 (prio 28, single-service, legal 94): WIN(1) two-impl via 30M
  battery - NEW WIN discovery, first cold-start, STOP_FIRST_WIN terminal
  of the 31157 battery.
- 908550 (prio 29, single-service, legal 103): LOSS(2) two-impl via 30M
  battery.

## Why this xcheck exists

The 0900z long-term-lane session staged the 31157 kit from published main
(wipe-recovery verified: kit sha256 MANIFEST 12/12 content files OK,
engines jsreplay.js 845856175d3c... / third_impl.js 08ea958ff59c... and
input/k18.csv ece228430fce... byte-exact against the published kit at
f593848c), ran a k18cal RR bracket on its own host instance (gate
pp1/pp2 node-exact 2794769 res=2 @15M, third 3206199/1825665
ttOverwrites=66792, pins fail-closed), and launched its own slice
(slice1c, 09:14:43Z, budget 3000s, maxpar 2, STOP_AT_WIN=1) over the same
published priority order - before the 0750z session's rck1 existed
(rck1 landed 09:24:57Z). The two sessions were therefore measuring the
same two keys concurrently on two different host instances, both as fresh
cold-starts from the same sha-pinned engines.

On observing rck1 at ~09:30Z, the 0900z session stopped its launcher (no
further keys launched; the two in-flight workers were allowed to run to
completion) and converted its duplicate measurement into this disclosed
cross-host reproduction xcheck. The 31157 battery remains entirely the
0750z session's: no closure, verdict, claim or battery-state action was
taken by the 0900z session. The 0750z session closed the battery while
the 0900z workers were still running (closure fc050b8fb2, 09:32:27Z:
STOP_AT_WIN terminal 8/60, WIN child 907132, verdict 8 rows 0 mismatch,
audit 6 PASS + 2 expected signatures), so this xcheck is a post-closure
independent reproduction of the closed battery's WIN child and one LOSS
child.

## Pre-registration disclosure (honest timeline)

- 0900z slice1c launch: 09:14:43Z (both keys).
- 0750z rck1 publication: 09:24:57Z.
- 0900z 15M gate stage fixed on disk: pp1 ~09:19Z, pp2 ~09:23Z,
  pp3/pp4 by 09:28:01Z (BATTERY30M start) - all 8 rows (4 per key,
  4/4 INDET, nodes=15000000 each) were fixed before the 0900z session
  first saw rck1's values (~09:30-09:32Z, commit listing then raw fetch).
- 0900z 30M battery + third A/B stage: computed 09:28Z onward, i.e.
  after the primary's values were knowable to the second operator. No
  steering is possible (fixed sha-pinned engines, fixed caps, fresh
  cold-start, deterministic search), but the 30M/third rows are
  post-observation reproductions, not pre-registered ones. The
  pre-registered part of this xcheck is the full 15M stage.

## Result

compare_xcheck.py compares every gate replay row and third row of both
keys on all replay fields (result, nodes; third also nodes2, legal,
quads, ttOverwrites, memoPower), excluding wall_s only.

- 907132: 15M pp1..pp4 4/4 INDET nodes=15000000 (matches primary);
  30M b1..b4 res=1 nodes=16458712 node-exact (matches primary);
  third A/B pair-identical WIN(1) 19612104/10061232 ttOverwrites=15417800
  @30M (matches primary) - the NEW WIN reproduces node-exact on a second
  host instance, fresh cold-start.
- 908550: 15M pp1..pp4 4/4 INDET nodes=15000000 (matches primary);
  30M b1..b4 res=2 nodes=18401316 node-exact (matches primary);
  third A/B pair-identical LOSS(2) 22270918/11109786 ttOverwrites=18076614
  @30M (matches primary).

(Exact row-level output: output/compare-out.txt; the verdict lines above
are filled from the machine comparison.)

## Epistemic state

- 11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed; every
  row is adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's only. This xcheck adds a cross-host determinism reproduction
  (second host instance, fresh cold-start) for one WIN(1) row and one
  LOSS(2) row of the 31157 battery; it does not adjudicate anything.
- Cross-battery/cross-host reproduction record of the u60 band: this adds
  907132 WIN-side and 908550 LOSS-side to the earlier reproductions
  (265100 WIN vs 7397 kit, 350122 LOSS vs 12213 kit, 799986/815927 LOSS
  vs 25487/26776/26060 kits, 273233 WIN pre-reset vs fresh re-measure).

## Files

- output/: the 0900z session's per-key raws (gate/third/legal/done/slice
  logs for 907132 and 908550) plus compare-out.txt and the k18cal RR
  bracket rows from the 0900z host instance.
- compare_xcheck.py: the machine comparison (exit 1 on any mismatch).
- The primary raws compared against are the published rck1 files at
  commit 6aea038165 (research/experiments/n11-31157-battery-0750z-20261222/
  output/raw/), not modified here.
