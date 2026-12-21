# n11 staged-lane pin-obligation refresh (2026-12-08 ~18:10Z)

## Why

Every staged-unstarted lane's README records its dup-key partner
obligations **as of its staging time**. Partner classes keep closing
(5535 / 6040 / 14338 / 16686 / 16901 / 19749 are all row+key-secured
now), so "UNMEASURED at staging" entries go stale and a future
reclaimer could launch a lane without knowing it carries node-exact
pin obligations. This experiment re-derives the CURRENT status of
every dup partner of all 12 staged lanes, machine-checked, read-only.

## Method

`scripts/derive_staged_pins.py` (read-only; no lane dir modified):
- dup partners re-derived from the fleet-pinned worklist
  (sha256 202992f5434aeeaa...) by s5_index equality, per staged
  segment (12 lanes, incl. the just-claimed 8583);
- partner measurement status taken as the UNION of the 1730Z census
  raw-done snapshot (1,766 rows with lane .done files) and the
  1730Z census ledger-measured-rows (1,259 verdict rows);
  1,766 + 1,259 - 567 = 2,458 = the census "measured rows" headline
  (the union identity is itself a machine check);
- status classes: LANE_BATTERY_PIN (gate+third .done -> node-exact
  pin), GATE_ONLY_PIN (gate .done only), LEDGER_VERDICT (published
  CSV verdict, no lane .done), CACHE_VERDICT (r544end.cache only -
  no node-exact pin possible), UNMEASURED.

Output: `output/staged-lane-pin-refresh.csv` (61 partner pairs,
62 lines CRLF incl. header; sha256 see MANIFEST below).

## Headline results

61 dup-partner pairs across the 12 staged lanes:
- **24 LANE_BATTERY_PIN + 1 GATE_ONLY_PIN = 25 node-exact pin
  obligations now live**;
- 3 CACHE_VERDICT (r2317=r350, r2377=r363 both WIN(1) via
  r544end.cache; r2653=r128 LOSS(2)) - verdict-agreement check only;
- 33 UNMEASURED (r1717 mechanism).

**16 of the 25 pins are NEW relative to the staging READMEs** (the
partner was measured by its own lane AFTER staging). 3 of those 16
were already published in the 8583 claim log earlier this session
(commit 3e320974); the other **13 are first documented here**:

| lane | pair | pin (gate @cap + third @cap) |
|---|---|---|
| 18683 | r6675=r1964 (16686) | LOSS gate 2 @4,808,485 @15M + third 2 @5,578,960 @15M |
| 19299 | r6791=r1973 (16686) | LOSS gate 2 @4,408,264 @15M + third 2 @5,058,506 @15M |
| 20417 | r6851=r1995 (16686) | LOSS gate 2 @4,159,179 @15M + third 2 @4,778,031 @15M |
| 20423 | r6909=r1994 (16686) | LOSS gate 2 @5,181,462 @15M + third 2 @5,984,537 @15M |
| 9001 | r7666=r1748 (6040) | **WIN** gate 1 @5,235,335 @15M + third 1 @6,066,105 @15M |
| 9001 | r7667=r1709 (5535) | **WIN** gate 1 @9,724,252 @15M + third 1 @11,514,405 @15M |
| 9001 | r7673=r1896 (14338) | LOSS gate 2 @3,262,828 @15M + third 2 @3,772,538 @15M |
| 11426 | r7783=r1682 (5535) | LOSS gate 2 @15,410,484 **@30M** + third 2 @17,725,822 @30M |
| 11426 | r7785=r1779 (6040) | LOSS gate 2 @5,507,293 @15M + third 2 @6,252,973 @15M |
| 11426 | r7819=r1901 (14338) | **WIN** gate 1 @4,103,300 @15M + third 1 @4,729,846 @15M |
| 11779 | r7901=r1738 (6040) | LOSS gate 2 @6,015,947 @15M + third 2 @7,117,839 @15M |
| 11779 | r7903=r1697 (5535) | LOSS gate 2 @3,089,328 @15M + third 2 @3,550,888 @15M |
| 11779 | r7911=r1899 (14338) | LOSS gate 2 @2,922,363 @15M + third 2 @3,323,757 @15M |

WIN-keyed pins (r7666, r7667, r7819, and 8583's r6378/r6409): a
gate/third disagreement on the lane side is a two-implementation
conflict on a WIN row and must be flagged immediately. The
11426 r7783 pin resolved at 30M, so the lane's r7783 must escalate
to 30M and match @15,410,484 (gate) / @17,725,822 (third).

The 9 pins already documented at staging (18683: r6677/r6706;
19299: r6793/r6822; 20417: r6849/r6884; 20423: r6907/r6942;
14102: r3338=r634 gate-only @7,230,832 @15M) were re-verified and
all match the staging values. The 3 cache-verdict disclosures
(4137 r2317=r350, 4725 r2377=r363, 8816 r2653=r128) are unchanged.

## Operational rule going forward

A lane claim must re-derive partner status at claim time (the
8583 claim 3e320974 did this; this refresh does it for the whole
staged inventory). Staging READMEs are provenance, not current
state.

## Epistemic state

Coverage/verification bookkeeping only: no verdict consumed, no
new search run, no lane touched. Standard 11x11 empty board
UNKNOWN; 19 roots, two-stone root {60,27}, third move {100,108},
S2 and every closure class UNKNOWN at all times; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. check.py/build.py not run (no repo checkout; n11-lane
convention). Computer unreachable (scheduled task).
