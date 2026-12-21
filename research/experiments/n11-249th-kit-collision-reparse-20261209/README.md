# n11 249th-kit ordinal-collision re-parse (second host, from-scratch): BOTH "249th host kit"s re-derived REPARSE_BAD=0 + erratum E1 (ordinal collision)

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 34197 and 15601) are
UNKNOWN at all times. No verdict is consumed by this re-parse; both rows
remain adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this is

Read-only second-host re-parse of the TWO kits that both claim the "249th
host kit" ordinal on main (the collision itself is erratum E1 below):

- **kit-A** `research/experiments/n11-r3024-indef100m-battery-two-hundred-forty-ninth-host/`
  (commit a6be80bb, 2026-12-09T02:46:44Z; r3024 class-34197 indef-100M
  battery, prereg 31423a99 02:25:31Z BEFORE launch 02:25:34Z).
- **kit-B** `research/experiments/n11-r2795-indef100m-battery-two-hundred-forty-ninth-host/`
  (commit 53ea773e, 2026-12-09T03:20:36Z; r2795 class-15601 indef-100M
  battery, prereg dc4b7a33 02:31:55Z BEFORE launch 02:31:58Z).

This session is NOT the publisher of either kit and owns no lane; nothing
was re-run on any engine. Neither kit's own verify-indef100m-249th.py was
executed; the from-scratch parser shares no code with either kit.

## Result

`reparse_249th.py` (R1-R13): **REPARSE_OK=147, REPARSE_BAD=0, 2 runs
byte-identical** (`output/reparse-output.txt`). All facts re-derived from
primary sources only:

- **38/38 MANIFEST pins verified** (kit-A 20, kit-B 18) against the
  byte-exact API-fetched kit copies, and every output/input pin additionally
  against the knowledge-mount battery primaries (two-transport byte-exact).
- **r3024 = WIN(1) two-impl re-derived**: gate 4/4 fresh-cold node-exact
  WIN(1) @31,775,130 @100M (walls 141/141/140/148); third A/B node-identical
  WIN(1) @37,968,773 (second 19,152,926, clean, quads=95670,
  ttOverwrites=33,774,469); done markers; two-impl agreement.
- **r2795 = WIN(1) two-impl re-derived**: gate 4/4 fresh-cold node-exact
  WIN(1) @52,449,892 @100M (walls 257/270/252/269); third A/B node-identical
  WIN(1) @62,742,681 (second 30,941,849, clean, quads=95670,
  ttOverwrites=58,548,377); done markers; two-impl agreement.
- **k18cal cross-kit node-identity** (deterministic engine evidence): the
  k18 calibration rows are node-identical across BOTH batteries (gate
  LOSS(2) @2,794,769 @15M, 4 rows; third LOSS(2) @3,206,199, second
  1,825,665, ttOverwrites=66,792).
- **Engine pins**: host_bin 36542394eb3f7ab0... and third_impl.js
  08ea958ff59c3234... (fleet) verified on both battery mounts;
  host_bin and third_impl.js byte-identical across the two batteries;
  k18.input.csv fleet pin 40a6aa78aa4eb769... on both.
- **Generation structure**: kit-A single clean generation (START 02:25:34
  pid 2393 -> ALL_COMPLETE 02:44:32). kit-B two generations honestly
  encoded (gen-1 02:31:58 pid 3969: k18cal + gate pp1, killed by env-death
  wave 6; gen-2 02:50:38 pid 492: pp2-4 + third pair; ALL_COMPLETE
  03:18:31), with mount mtime evidence confirming the boundary (pp1 02:37
  < gen-2 START 02:50:38 <= pp2 02:55, third B 03:18).
- **Full-INDET lineage confirmed from lane raws** (read-only): r3024 and
  r2795 lane done markers "0 30000000 30000000 indef"; 30M gates 4/4
  node-exact INDET @cap; third A @30M runlimit:cap @30,000,001 nodes
  (r3024 second 15,181,309; r2795 second 15,045,722 == prereg quote).
- **Prereg consistency**: 31423a99 (02:25:31Z) and dc4b7a33 (02:31:55Z)
  both pushed BEFORE their launches (02:25:34Z / 02:31:58Z); row facts,
  lineage quotes and staged-asset pre-checks all match the raws.
- **Worklist**: probe-worklist.csv pin 202992f5434a... verified; rows 3024
  (key 1152921505680719873:67108864, legal 98, class 34197) and 2795 (key
  1154056200606711809:64, legal 98, class 15601) match the kit inputs and
  every raw row.

## Erratum E1 (ordinal collision, machine-established)

Both kits are titled "249th host kit" and both directories are named
`...-two-hundred-forty-ninth-host`; each carries its own
`verify-indef100m-249th.py`. Commit order: kit-A a6be80bb (02:46:44Z)
precedes kit-B 53ea773e (03:20:36Z) by ~34 minutes. kit-B's README states
"no 249th kit exists on main at push time" (its list_commits re-check
missed kit-A), so the later claim is the erroneous one. Per the AGENTS.md
renumbering convention (existing main identifiers stay; the colliding NEW
item renumbers), **kit-B (r2795) is the renumber candidate: effective
250th host kit**. No directory on main is renamed by this re-parse; the
chain owner / census adjudicates at integration. Both kits' verdict
content is unaffected (REPARSE_BAD=0 for both).

## Method note

Kit files were fetched from latest main via the GitHub API and written
byte-exact locally (all 38 pins re-verified here, which also validates the
transport). Empty .err sidecars (sha e3b0c442...) cannot be fetched via the
API and were created locally as empty files, then pin-verified. The parser
was developed without executing either kit's verifier; 4 initial checker
string-matching false positives (prereg line-wrap, README pin-prefix
abbreviation) were fixed in the checker, not the kits — the published run is
the clean 147/0.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 34197, 15601)
UNKNOWN at all times. No verdict consumed; r3024 and r2795 remain
adoption-pending scratch; WIN/LOSS adjudication chain-owner only. nodes/
wall_s are df-pn bookkeeping, not win/loss distance. check.py / build.py
not run (no repo checkout; customary disclosure). Computer unreachable
(scheduled task run).
