# n11 published-winchild registry addendum-8 (1050z, 2026-12-23)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Canonical addendum-8 to the published winchild registry: the
6653-battery closure delta since addendum-7 (2350z, post-state 2,182
pair-unique rows / 2,132 unique kids / 101 WIN / 110 kits),
reconstructed from byte-exact copies of the published sources.

Delta: **62 rows = 6653 closure 62/62 (all LOSS(2), no WIN child;
battery CLOSED 11:25:53Z by the 1050z takeover session, kit
n11-6653-battery-0310z-20261223, closure commit 9bcb6d1158)**. 61 keys
resolved @15M first cold-start (gate 4/4 node-exact, third A/B
pair-identical, third==gate); 230029 is the 30M battery type (res15=0
INDET @15M 4/4 node-exact, b1-b4 4/4 node-exact 15,244,448 @30M,
third A/B pair-identical 18,428,516 @30M; the closure CSV carries the
30M block per the 2200z ck2 precedent). The closure's fixed audit is
62/62 PASS and its verdict CSV has 0 gate==third mismatches; the
registry rows are a direct transform of that CSV (row_raw = the CSV
line). 0 overlapping (kid,kit_class) pairs with the baseline union,
0 dual-service kids, 0 verdict disagreements (machine-checked, hard
gates in build_addendum8.py).

**Scope disclosure (non-completeness):** in-flight rows of the other
active batteries published after the addendum-7 sweep (4933, 6126,
6536, 6538, 7626, 7118, 7710, and post-addendum-7 progress of
4508/34337/32892/34138) are NOT in this delta and are deferred to
addendum-9. The addendum-9 builder reconstructs the union from all
published chain files, so no row can be lost or double-counted. This
addendum is taken by the 6653 closure per the queue (the first u62
full battery closure); the 6126 closure plan's "addendum-8" reference
becomes addendum-9+.

Post-state: **2,244 pair-unique rows / 2,194 unique kids / 101 WIN
rows (all adoption-pending scratch) / 111 distinct kit names**. New
kids: 62 (every delta kid is new to the registry). 0 verdict conflicts
across the full published chain (re-verified in-session from the 10
published chain files + this delta, stage-2 hard gates).

## Verification

- build_addendum8.py (stage 1, self-contained): 11/11 input git blob
  sha1 verified byte-exact (CRLF restored where git stores CRLF);
  baseline reproduces 2,182/2,132/101/110 with 10 in-chain dups and 0
  conflicts; delta gates 62 rows / 0 dup pairs / 0 baseline overlap /
  62 new kids / 0 dual-service conflicts; 2-run byte-identical
  determinism.
- stage2_verify_addendum8.py (stage 2, in-repo): full-chain re-derivation
  against the published file paths, all assertions hard-gated; PASS on
  byte-exact local copies (git blob-SHA verified) this session:
  baseline 2,182/2,132/101/110 -> post-state 2,244/2,194/101/111.

## Kit

research/experiments/n11-published-winchild-registry-addendum8-1050z-20261223/
- input/: byte-exact copies (git blob-SHA verified) of the published
  chain: published-verdict-rows.csv (0900z baseline), new-verdict-rows
  addendum 1/2/3-1650z/3-1720z/4/5/6/7, costchild-verdict-16246.csv,
  and the 6653 closure costchild-verdict-6653.csv.
- scripts/build_addendum8.py, scripts/stage2_verify_addendum8.py.
- output/: new-verdict-rows-addendum8.csv (62 rows, sha256
  aa70a47a79f7fd724ab2f2de41e584dd1f49b950e29155c6afed936d7f4ed6bd),
  checks.txt.
- MANIFEST-sha256: 17 lines, self-line true-empty-hash convention.

## Session context (1050z)

This session took the orphaned 6653 battery (sibling silent 69 min
after ck56), rebuilt the kit (MANIFEST 12/12 sha256 OK, 287 published
raws fetched), ran k18cal START PASS + fixed audit 57/57, resumed the
runner (r5), closed the battery 62/62 (ck57-ck61), and published the
closure (verdict CSV + fixed audit 62/62 + k18cal START/END + docs).
This addendum registers the closure. Lane state at publication:
4933 12/62, 6126 8/62, 6536 34/62, 6538 4/62, 7626 19/62, 7118
19/62, 7710 3/62 all in flight on other hosts (their rows are
addendum-9 scope). 11x11 empty board UNKNOWN (unchanged).
