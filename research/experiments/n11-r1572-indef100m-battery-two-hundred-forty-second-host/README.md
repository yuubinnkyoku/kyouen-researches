# 242nd host kit: r1572 indef-100M battery (class-15453 gate-indef-30m row)

The class-15453 lane's only INDET row, r1572 (key
1153202979583557896:16777216, legal 94), is resolved by this
pinned 100M battery: **r1572 = WIN(1) two-impl @100M**.

- gate: 4 fresh-cold passes @100M, node-exact on replay fields 4-8:
  `94,0,100000000,1,32567492` - WIN(1) @32,567,492.
- third: pinned third_impl.js A/B pair @100M, node-identical on
  fields 1-8,10- (wallS excluded): WIN(1) @38,920,541, clean.
- two-impl agreement: gate result == third result == 1.
- verify-indef100m-242nd.py: V1-V7 ALL PASS, VERIFY_242ND_BAD=0.

## Generation lineage (honestly disclosed; encoded in V7)

- gen-1 17:13:41Z (original pre-registered session): k18cal chain
  complete, gate started, died mid gate with its env.
- gen-2 17:48:50Z (17:48Z takeover session): gate 4/4 node-exact
  WIN @17:57:17Z, third.A complete, died mid third.B ~18:0xZ
  (already disclosed as in-flight in the 1730Z census integrity
  note).
- gen-3 21:16:44Z (this session's takeover, claim 9aa57cd1 pushed
  BEFORE relaunch): gate SKIP (done), third.B re-run, killed by an
  env reset of this session's bash mid third.B.
- gen-4 21:24:49Z (this session's resume): third.B complete
  21:36:18Z, A/B pair node-identical, BATTERY100M_R1572_ALL_COMPLETE.

No completed pass was ever re-run (SKIP guards verified in the
log).

## Kit contents

- `input/`: r1572.input.csv (sha256 f132badf..., byte-identical to
  the 15453 lane-segment copy), k18.input.csv (fleet pin 40a6aa78...).
- `output/`: battery100m.log (full 4-generation log), the 4 gate
  pass .out files @100M, r1572.done, third.A/third.B @100M,
  r1572.third.done, k18cal chain (pp1/pp2/third.txt/gate.ok).
- `scripts/`: battery100m_r1572.sh (the driver, single-row case),
  verify-indef100m-242nd.py (independent verifier, V1-V7).

## Epistemic state

Standard 11x11 empty board UNKNOWN. This row's verdict is NOT
consumed; r1572 remains adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn bookkeeping, not
win/loss distance. check.py / build.py not run (no repo checkout;
customary disclosure). User's computer unreachable (scheduled task
run).
