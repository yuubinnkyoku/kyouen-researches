# n11-18683 prereg third-party rerun (0500z, 2026-12-12)

Third-party (fresh long-term-lane session, ~04:45Z start) byte-exact
reproduction of the 18683 prereg obligations kit
(`research/experiments/n11-18683-prereg-obligations-0450z-20261212`,
published 04:44:38Z, commit 86cccf90) from repo bytes only, in a fresh
container. This is the pre-launch reproducibility leg of the kit that
the 0450z session's lane launch claim
(`research/log/2026-12-12-n11-18683-lane-launch-claim-0500z.md`)
relies on, in the same pattern as the 11779 prereg third-party rerun
(`research/experiments/n11-11779-prereg-thirdparty-rerun-0210z-20261212`).

## What was done

1. Fetched all 13 published kit files from main via the GitHub
   connector; every file's sha256 == the kit's own MANIFEST pin
   (12/12 checked, MANIFEST self-excluded) — transport integrity,
   byte-exact.
2. Reran `scripts/verify_18683_obligations.py` twice WITHOUT the
   knowledge mount: **OK=21 BAD=0 NOTES=1, exit 0, stderr empty,
   run1==run2 byte-identical**. The 21 OK lines are byte-identical to
   the corresponding lines of the published `output/run1.log`; the
   only difference is the 4 mount-dependent S6 lines (replaced by one
   NOTE: mount not present) and the final counter line. S1-S5 all
   reproduce from repo bytes alone: gather integrity (24 files,
   per-file sha256 == pins), the three partner batteries node-exact
   and key-exact (OB1 r1964 / OB2 r860 / OB3 r888, gate 4/4 + third
   A/B pair-identical), the 65-row worklist cross-checks (58 class
   rows 6666..6723, 58 distinct keys, 7 pairings consistent), no
   premature forward values, and the census-expectations arithmetic
   against the 0415z stage-4 baseline.
3. Reran once WITH the live staged lane on the knowledge mount
   (read-only; sibling symlink to `_n11-180th-class18683-lane`): the
   three staged-lane S6 content checks PASS independently (OB2/OB3
   values == the staged README pins carried there since 2026-12-08;
   `probe-worklist.csv` sha256 == pin 202992f5...; facts file 58/58
   == worklist extract keys+legals). The fourth S6 check (output/
   EMPTY pre-launch guard) correctly reports BAD — the lane driver
   had already started (launch claim pushed 04:44:38Z; 45 output
   entries at 04:52:32Z, r6666/r6667 gate+third done, r6668 in 30M
   escalation). This BAD is the guard working as designed
   post-launch, not a kit defect; the pre-launch empty state is
   pinned by the owner's published run1.log (25 OK / 0 BAD /
   0 NOTES, pre-launch).

## Files

- `output/rerun1.log`, `output/rerun2.log` — no-mount runs
  (byte-identical pair, OK=21 BAD=0 NOTES=1)
- `output/determinism.txt` — cmp result of the pair
- `output/mount-run.log` — mount run (24 OK / 1 BAD / 0 NOTES; the
  single BAD is the post-launch output-empty guard, expected)

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention).
