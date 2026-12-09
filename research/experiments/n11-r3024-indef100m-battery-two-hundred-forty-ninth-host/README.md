# n11 249th host kit: r3024 indef-100M battery closed (31423a99 prereg, single clean generation) - r3024 = WIN(1) two-impl

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class are UNKNOWN at all
times. No verdict is consumed by this experiment; the row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this closes

r3024 (class-34197, key 1152921505680719873:67108864, legal 98) was
the 34197 lane's second full-INDET row: gate 15M 4/4 INDET -> 30M
4/4 node-exact INDET (lane r3024.done "0 30000000 30000000 indef"),
third A runlimit:cap at both 15M and 30M. The 100M battery script was
staged by the 17:40Z Dec-8 session (owner lineage, re-reclaim
7dc465af) but NEVER RAN and was never preregistered; this session
(the ~02:10Z long-term-lane session, claim 526dd133) preregistered it
(31423a99, 02:25:31Z) and ran it start-to-end in a single clean
generation (BATTERY_START 02:25:34Z, ALL_COMPLETE 02:44:32Z).

**r3024 = WIN(1) two-impl:**
- gate: 4 independent fresh-cold passes @100M, node-exact
  [98,0,100000000,1,31775130] - **WIN(1) @31,775,130 @100M** (the
  proof needs 31.77M nodes, above the 30M lane cap and below 100M;
  the row is decisively resolved, not runlimit).
- third: pinned third_impl.js A/B pair @100M, node-identical on
  fields 1-8,10- - **WIN(1) @37,968,773 @100M clean** (walls
  254.39/247.60 excluded, ttOverwrites 33,774,469 both sides).
- two-impl agreement: gate WIN(1) == third WIN(1). No dupkey partner
  (0 cross-lane duplicate keys in the 02:20Z third-party preverify
  dup scan, kit 9706a627).

## 34197 unresolved set after this kit

Before: {r3024 (full INDET), r3029 (gate-only WIN)}. The owner
session closed r3029 with the 248th host kit (9faa4328, third WIN(1)
@35,618,404 @60M). With this kit, **34197 has NO unresolved
INDET/gate-only rows**; the remaining unknowns are the pending
worklist rows (r3050+ at kit time) still being measured by the owner
session (reclaim bf55f70a). Closeout path is clear of INDET
blockers.

## Kit contents and verification

- `output/`: battery.log (single generation), k18cal chain files
  (gate 2 passes [88,0,15000000,2,2794769] + third prefix OK), gate
  pp1-4 raws (+ empty .err), r3024.done, third A/B raws, third.done.
- `scripts/`: battery100m_r3024.sh (unchanged from the 17:40Z
  staging, bash -n OK), third_impl.js (fleet pin 08ea958f...).
- host_bin: 14MB, NOT included; fleet pin 36542394eb3f7ab0...
  sha-verified on the battery mount by the verify script (V1).
- `verify-indef100m-249th.py`: V1-V7 independent verification from
  primary files only. Local run: **VERIFY_249TH_OK=15
  VERIFY_249TH_BAD=0, 2 runs byte-identical.**
- `MANIFEST-sha256`: 20 kit files pinned byte-exact (verified V7).

## Provenance and non-consumption

The battery wrote only to its own knowledge mount
(_n11-r3024-indef100m-battery-20261208/output); the 34197 lane
directory was not touched by the battery. The lane raws still show
the 30M INDET state (correct: the lane's own caps are 15M/30M; the
100M resolution lives in this kit, 232nd-kit precedent for r3005).
Verdicts NOT consumed; chain-owner adjudication only. Host ordinal
249th re-checked against main immediately before push (248th =
9faa4328, r3029). check.py / build.py not run (no repo checkout;
customary disclosure). User's computer unreachable (scheduled task
run).
