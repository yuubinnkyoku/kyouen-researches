# n11 14171 closeout preverify kit: second-session re-parse (2026-12-09)

Independent third-party re-parse of the 14171 closeout preverify kit (main
commit `b9e44c92`; LANE14171_DONE 07:49:27Z, 56/56 rows r2724-r2779).
Executed by a different session with a fresh implementation
(`reparse_14171.py`, P1-P5) that does not reuse preverify_14171.py logic;
the pinned preverify was additionally re-executed twice as a subprocess.
Same session as the r5796 (07335f59) and 15601 (87b001a1) kit re-parses.

## Result

**REPARSE_OK=12 / REPARSE_BAD=0, two runs byte-identical**
(`output/reparse-output.txt`, `output/reparse-output-run2.txt`).

The 14171 lane's closeout state is confirmed end-to-end by a second
session: **56/56 rows two-impl closed from primary raws** (52 in-lane
resolved rows with 0 two-impl conflicts + 4 third-INDET rows r2746/r2770/
r2773/r2774 closed by published external battery kits, all four re-derived
here from the mount battery raws). This strengthens the census 0800Z
edition's row-secured accounting for class 14171 (one of the 45).

## What was checked (P1-P5)

- P1 transport: all 8 kit-dir files fetched from main a second time,
  git-blob-SHA1-verified byte-exact.
- P2 pinned-preverify rerun x2: exit 0 both times, outputs byte-identical
  to each other AND to the kit's published preverify-output.txt; the
  regenerated snapshot.txt / hashes-manifest.txt are byte-identical to the
  published ones (lane output dir unchanged since closeout).
- P3 independent in-lane re-derivation (fresh implementation):
  - pinned probe-worklist sha 202992f5...; class-14171 rows = 56
    (r2724-r2779);
  - 55 resolved gate rows: 4/4 pp replay node-exact at the done cap,
    key/legal == worklist;
  - 1 INDET gate row (r2770): 4/4 runlimit node-exact at BOTH 15M and 30M,
    marker indef;
  - 52 resolved third rows: A/B node-identical (fields 1-8,10-), clean,
    nodes < cap, marker pair-identical, facts == worklist;
  - 4 INDET third rows: A-side runlimit:cap at every A cap, third.done
    indef;
  - two-impl agreement 52/52, 0 conflicts;
  - distributions: gate 13W/42L/1I, third 12W/40L/4I;
  - single LANE14171_DONE line at 07:49:27.
- P4 external closure re-derivation from the mount battery raws:
  - r2746: gate LOSS(2) @28,655,829 @30M (in-lane, 4/4) + third A/B @60M
    node-identical LOSS(2) @33,906,560 (`_r2746-third60m-battery/`, flat
    layout);
  - r2770: indef-100M battery gate 4/4 LOSS(2) @32,144,573 + third A/B
    @100M LOSS(2) @38,214,942;
  - r2773: gate WIN(1) @25,271,613 @30M (in-lane, 4/4) + third A/B @60M
    node-identical WIN(1) @30,197,281;
  - r2774: gate LOSS(2) @26,832,817 @30M (in-lane, 4/4) + third A/B @60M
    node-identical LOSS(2) @31,625,655;
  - all four: two-impl agreement, battery-log lines consistent with raws
    (three known log formats accepted); matches the published kits
    61be95ec / 302e4d70 / 250th replication kit / 51fd8f71, each of which
    already has its own second-session verification (4ede4f46 / 1a46c279 /
    e3063395 / b068bc91).
- P5 lane log: 62 START lines for worklist rows, all key/legal agree
  (independent regex).

## Checker-bug disclosure

The first run had 1 FAIL, checker-side (no kit defect): P4's battery-log
consistency check only knew the per-side summary formats and missed the
r2770 indef-100M battery's pair-line format ("r2770 third pair
node-identical cap=... result=... nodes=..."). Fixed to accept all three
known formats; kits and raws untouched.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third-move
{100,108}, S2, and all closure classes (14171 included) remain UNKNOWN at
all times; verdicts not consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping, not game outcomes or distances; check.py / build.py not run
(no repo checkout, customary disclosure); computer unreachable
(scheduled-task run).
