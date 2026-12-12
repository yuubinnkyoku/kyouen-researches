# n11 coverage census post-drain 0415Z: the closeout-queue drain officially complete — fresh class-planner, drain_check 4/4 DRAIN_STAGE_COMPLETE, stage-4 row 12/12, next queue head class 18683

The official post-drain census: the tenth census edition (1140Z /
1530Z / 1730Z / 2100Z(12-08) / 2345Z / 0545Z / 0800Z / 1130Z / 1445Z /
2100Z(12-09) lineage). This is the publication the 11779 completion kit
explicitly left to "a future census session": a FRESH class-planner
over the full post-drain measured set plus the published
drain_check.py stage attribution, run by a session that owns no lane,
no battery and no verdict.

Session context: the closeout-queue drain 1016 -> 9001 -> 11426 ->
11779 completed on the lane side with LANE11779_DONE 03:23:57Z on
2026-12-12 (owner completion kit 182e16e4 + repo-only rerun 4629de1d;
independent third-party final census audit c5788472, OK=1407 BAD=0;
lane-side obligations xcheck e074d52a, OK=199 BAD=0). This census
edition re-derives the global coverage state from primary raws with
the pinned census pipeline and confirms the drain end-to-end.

## Pre-gather integrity (both drain lanes byte-verified FIRST)

Before the gather, both drain lane output dirs were reconstructed
into the published gather format and sha256-verified against the
published pins:

- `_n11-187th-class11426-lane/output`: 760 files, 129,784 bytes,
  sha256 8bcee31558d56fcbd1a437635ef9e9f89f171d1c6fe90b96ab77e9c88446b08a
  (pin from the 11426 final-census kit, commit 1d6ca6df) — MATCH.
- `_n11-188th-class11779-lane/output`: 721 files, 223,995 bytes,
  sha256 ce769fc67aef7e053b1dedcb163e4ada9a3e5321f481bcfe7b99e7788e16b9be
  (pin from the 11779 completion kit, commit 182e16e4) — MATCH.
- `_n11-186th-class9001-lane/output` (already in the DIRS baseline):
  raw-done blob reconstruction 5,886 bytes, sha256
  021edbebf32e80ec4060727037e3a62326139de97b1feedf84916e548681069d
  (pin from the 11779 final-census audit input) — MATCH.

So the knowledge-mount lane dirs this census read are byte-identical
to what the completion kits published; the census does not depend on
unverified local state.

## Pipeline (all pinned, all deterministic)

- Gather v3 (atomic per-directory sections, resume-safe), DIRS = the
  2100Z edition PLUS the two drain lane outputs it excluded by design
  (85 DIRS entries; 62 marker-carrying sections). Fresh snapshot:
  14,262 lines / 62 sections / 4,906 marker headers — exactly the
  2100Z snapshot (13,554 / 60 / 4,518) plus the two drain sections
  (+708 lines, +388 marker headers = 2 x 194: 59 gate + 59 third
  markers each).
- Parser scripts byte-identical to the repo pins (git blob SHA-1):
  dupkey_ledger_v4.py f585362b86d0ebd2004b3e800c5087589980a06d,
  class_planner_v4.py 585e4b0b89d1cf5fec81eb8dd1ad3db540f02e21.
- Pinned inputs (external, sha256-pinned, NOT republished here —
  published in the 1445Z census kit / 1810Z kit): probe-worklist.csv
  202992f5..., ledger-measured-rows.csv parts d0d611de.../26ea737b...,
  results-170th-kit.md 868320c3..., results-180th-shv.md 1776dd87...
- Snapshot integrity: 62/62 sections byte-match the live lane dirs,
  bad=0 (verify/integrity-run.log).
- Determinism: parsers run twice, all 7 output/ files byte-identical;
  drain_check run twice, byte-identical (verify/determinism-check.txt).

## Results: the pre-registered stage-4 row matched 12/12

- raw gate rows 2,418 / raw third rows 2,285 / ledger-only 674 /
  measured rows (union) 3,092 / measured keys 2,882 of 59,962 /
  row-secured classes 55 / key-secured classes 55 / closed dup groups
  64 (63 PASS node-exact + 1 PASS verdict-only, 0 FAIL) / same-row
  gate true conflicts 0 / dup groups 3,597 / csv-format gate markers
  11 (unchanged). All equal the stage-4 row pre-registered at 1810Z
  on 2026-12-09 (commit b1818757 + 2100Z erratum b3666a6a). See
  verify/stage4-column-check.txt (OK=8 BAD=0) and the drain_check D5
  new-rows/new-keys checks.
- **drain_check.py (published pin 5fe0b1c3..., byte-verified before
  use) on the fresh class-planner: 1016 / 9001 / 11426 / 11779 ALL
  DRAIN_STAGE_COMPLETE, TOTAL OK=23 BAD=0 PARTIAL=0, exit 0**
  (verify/drain-check-run.txt). **The closeout-queue drain is
  officially machine-confirmed complete.**
- Newly closed dup groups vs the 2100Z census: 11 (53 -> 64), all
  PASS node-exact gate+third, zero WIN/LOSS conflicts:
  - 11426's +5: r7783==r1682 (gate 2 @15,410,484 / third 2
    @17,725,822 @30M escalation), r7785==r1779, r7786==r6389,
    r7819==r1901 (backward dups), r7788==r7721 (cross-pair B).
  - 11779's +6: r7901==r1738, r7903==r1697, r7906==r6416,
    r7911==r1899 (backward dups), r7904==r7679 (cross-pair A),
    r7931==r7822 (cross-pair C).
  Every value matches the pre-registered obligations (prereg kit
  abe53e12) and the third-party audit's S3.

## The next closeout queue (the strategic output)

Fresh closeout-queue.csv (ranked by remaining unmeasured keys):

1. class 18683 — rows 6666-6723 (58 rows), 2 measured, 55 remaining
2. class 19299 — 58 rows, 2 measured, 55 remaining
3. class 20417 — 58 rows, 2 measured, 55 remaining
4. class 20423 — 58 rows, 2 measured, 55 remaining
5. class 4137, 4725, 6239, 8247, 8816, 10237, 14102 (56-row classes,
   55 remaining each) ...

11426 and 11779 left the queue (fully measured, secured). The four
58-row head classes interlock: each carries 5 unmeasured rows whose
keys are shared with one of the other three (or 16686/20418), so
measuring them in sequence harvests the shared keys
(output/queue-head-shared-keys.txt).

**Next-lane brief for the queue head, class 18683**
(output/next-lane-brief-18683.txt):

- rows 6666-6723, FULL CLASS, 56 rows to measure (58 minus 2 already
  covered cross-class).
- Backward-dup obligations already measurable (partners measured in
  earlier lanes): r6677 == r860 (class 16901, key
  1152922054362664960:288), r6706 == r888 (class 19749, key
  1152922123082141696:32). A fresh 18683 lane must reproduce both
  node-exact; both groups would then close.
- Forward pairs (partner rows unmeasured; measuring first sides
  registers expectations for future lanes, closes nothing now):
  r6675 -> r1964 (16686), r6701 -> r6810 (19299), r6715 -> r8225
  (20418), r6717 -> r6927 (20423), r6723 -> r6869 (20417).

## Reproduce

```
bash scripts/gather_snapshot_v3.sh        # from the kit root, next to
                                          # the knowledge mount
bash scripts/run_parsers_0415z.sh         # x2, diff output/ byte-exact
python3 verify/snapshot-integrity.py
python3 verify/drain/drain_check.py output/class-planner.csv \
  verify/drain/queue-drain-expectations.corrected.csv
```

(drain_check.py is the published 1810Z ADDENDUM 2 checker, sha256
5fe0b1c3f3cd02df911cc7cb84c572e9018c7a240e559de721da4a3abf3452e7,
byte-verified; the corrected expectations CSV is the published erratum
copy, sha256 ff447325b7e0f1e7e6e281156b75cbf01fa7f02e5e28f7a348fdd74e138d5628.)

## Relation to the other drain publications

This kit is the OFFICIAL post-drain census (fresh planner + drain
attribution) that the completion kit's "standing division of duty"
reserved for a census session. It is NOT a closeout of any verdict:
no verdict is consumed anywhere; every row remains adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. The 11426 lane's
own closeout kit remains a chain-owner publication item (not blocking
here: this census is marker-based and the 11426 lane's primary raws
are byte-pinned by the 1d6ca6df gather).

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class remain
UNKNOWN; the 160th ledger's verdict column is used coverage-only.
Nodes are df-pn bookkeeping, not distances. check.py / build.py not
run (no repo checkout; standing convention disclosure). The user's
computer (mount) was reachable read-only through the knowledge-root
sync this session; both drain lane dirs were byte-verified against
published pins before any read (see Pre-gather integrity above).
