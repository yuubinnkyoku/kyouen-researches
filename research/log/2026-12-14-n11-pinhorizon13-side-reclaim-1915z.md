# Reclaim (1915z): pin-horizon forward side batch 13 kit publication - orphan-reclaim of the finished 1808z bank

## Situation

The 1808z session claimed batch 13 (claim a02af213e, published
19:04:29Z, strictly before PINHZ13_START 19:04:56Z; claim-before-
measure holds) and completed the full measurement
(PINHZ13_DONE 19:10:59Z, 6/6 GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH, PINHZ13_CONFLICT 0, all raws durable in the
bank `_n11-pinhorizon13-side-1808z-20261214-bank` on the knowledge
mount), but died before publishing the kit. As of 19:56Z (more than
45 minutes after DONE) no batch-13 kit commit existed on main and no
new batch-13 activity was visible. Precedent: batch 7 reclaim by the
1744z session (claim 765beff53). Per the 45-minute orphan threshold,
the 1915z session reclaimed the finished bank and published the kit.

## Pre-publication independent audit (139 checks, BAD=0)

Before publishing, the reclaim session re-verified every raw against
BOTH the claim-pinned expected ledgers AND the partner lane outputs
on the knowledge mount (r2052 210th-class22637, r1666
171st-class16008, r2130 215th-class23966, r1850 199th-class14295,
r2228 173rd-class6203, r1304 165th-class8956):

- gate 4/4 node-exact per row (replay fields 4-8, fresh-cold passes,
  key fields string-compared), identical to the partner lane pp raws
- third A/B pair-identical (fields 1-8,10-, wallS excluded), fields
  3-8,10- identical to the partner lane third raws and to the
  claim-pinned values
- done/gate/third marker files consistent with the raws; all pp
  stderr files empty
- group memberships re-derived by exact string grep on the pinned
  worklist (sha256 202992f5434a...): five exactly-2-member groups +
  the exactly-3-member r1850 group (r1850 + r32205 + r44101),
  matching the claim disclosure

Result: PINHZ13_RECLAIM checks=139 BAD=0. The raws are the 1808z
bank files untouched; `output/` in the kit is a byte-exact copy
including the original measure.log.

## Driver reconstruction (disclosed)

The 1808z driver was not persisted to the mount. The shipped
`scripts/measure_pinhz13.sh` is a reconstruction by the reclaim
session from the batch-12/14/15 driver template with the batch-13
rows and the claim-pinned ledgers (stale-token grep clean before
launch). The reconstruction was re-run once against the finished
bank: every row SKIPped (resume-safe), nothing re-measured, no
append loss; the re-run tail (six SKIP lines + a second
PINHZ13_DONE, 19:58:10-19:58:11Z) is disclosed in the verifier S6.

## Outcome

- Kit published: `research/experiments/n11-pinhorizon13-side-1808z-20261214/`
  (101 files), commits 31c54de6a (part 1/2, output raws) +
  1ee1bc095 (part 2/2, input + scripts + README + MANIFEST-sha256).
- Verifier `PINHZ13_OK checks=437 BAD=0`, two runs byte-identical.
- Fetch-back: 101/101 files verified (99 by git blob SHA + size,
  README.md and MANIFEST-sha256 byte-exact).
- Rows discharged: r40548==r2052, r21289==r1666 (WIN-form, result=1),
  r40264==r2130, r32205==r1850, r18382==r2228, r7845==r1304. Five
  LOSS-form, one WIN-form, all matching their partners. 0 conflicts.
- The r1850 3-member group is now fully cross-checked (r32205 here +
  r44101 by batch 14 + partner r1850), closing the open obligation
  the 1808z claim had disclosed.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).