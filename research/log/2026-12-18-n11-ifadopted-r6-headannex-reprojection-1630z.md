# 2026-12-18 n11 ifadopted r6 head-annex re-projection (1630z long-lane session)

## Context

- Resume: the 1600z session log named "full frontier re-projection with
  the November head as a fifth source" as the natural next kit. This
  session built and ran it: `n11-ifadopted-r6-headannex-reprojection-1630z-20261218`
  (9 variants, whole 19-root frontier, fail-closed, with the 1500z 8816
  WIN child as a further conditional layer r6w).
- Session-start HEAD moved during the session (1600z kit + log
  publication, 20421 claim closure, n9 ge19 lane declaration); all 18
  pinned inputs were staged from main and sha256-verified (A0 18/18).
- Epistemic: 11x11 empty board UNKNOWN; everything below is
  adoption-pending projection; verdicts NOT consumed; WIN/LOSS
  adjudication is chain-owner only.

## What was done

**Item 1: reproduce-then-extend kit construction.** Graph rebuilt from
the published builder unmodified (53 s, counts exact: 34,949 S4 classes /
962,525-key S5 cost universe / 20 roots). The published r5 script was
dry-run end-to-end FIRST (4m22s, 19/19 PASS, all published r5 headline
values reproduced), then patched mechanically and additively
(A10-A15 ingestion, 9-variant spec, X8-X11 audits, r6 outputs); the r5
code path up to the variant machinery is unchanged.

**Item 2: r6 run + determinism.** 3-slice checkpointed run plus a 2-slice
rerun from an independent checkpoint: audit 30/30 PASS, 8/8 output files
byte-identical across different slicings.

**Item 3: headline results (all PROJECTIONS, adoption-pending).**

- ifadopted_r5 -> ifadopted_r6 (head annex): free 39 -> 46 (new: 8730,
  8784, 10324, 10661, 10687, 12457, 23963), excluded_now 1,403 -> 1,528
  (+125), worklist 60,125 -> 58,791 (-1,334), viable 634 -> 619 rows,
  new viable head **5343@46**, +24 free thirds per root (root16 +6,
  root38 +5, root5 +4, root24 +4, root14 +2, root2 +2, root26 +1).
- joint greedy 32,733 -> 35,816 (+3,083) disclosed as-is: shared-key
  cascade re-selection (unique_groups 2,116 -> 2,092) because 132 classes
  changed status at once; planning heuristic, not a proof metric.
- ifhead (head alone): free 32 -> 39 with EXACTLY the same 7 classes --
  fully disjoint from the 7 ledger/residual5-driven free classes
  (1016/10237/10968/11779/19299/20417/23482). Head and ledger are
  complementary independent free sources; head alone is NOT a ledger
  substitute (joint greedy 43,163, excluded_now 186).
- ifadopted_r6w: the 1500z 8816 WIN cost child excludes **three** viable
  classes (8816, 8820, 9030), broader than the 1500z single-class
  declaration -- new information for the chain owner.
- A13 (global): head vs update8 receipts share **0 indices at all**
  (1,084 head keys in universe, 5,844 outside) -- the 1600z kit's
  disclosed non-bracket theoretical hole is closed unconditionally.
- X10: the 1600z bracket-scoped projection is reproduced **32/32
  classes** by this independent full fail-closed re-projection. X8: the
  published 1300z r5 values reproduced exactly. X11: 8816 unknown@55
  under r6, excluded_now under r6w.

**Item 4: publication + fetch-back.** Kit pushed in 4 commits (12 files,
~382KB): 6e45ae0b (docs+scripts), e8afab63 (outputs front), 06e96a8f
(outputs back), a01969da (MANIFEST). Fetch-back verification 12/12
byte-exact via git blob SHA: local blob shas computed with
`printf "blob %d\0" size | cat - file | sha1sum` matched the
connector-reported SHA for every file, including the 84KB unknown-delta.

## Own-bug disclosure

- The r5 dry-run overwrote the staged published 1300z r5 summary
  (efbf8f8c) with its own output; caught by the sha pin check,
  re-fetched from main and restored before the r6 run. No effect on
  final results (A0 re-verified all 18 pins at run start).
- The first MANIFEST-sha256 generation included
  `scripts/__pycache__/*.pyc`; removed and regenerated before push.

## Parallel activity recorded

- 1615z claim (16757) and 1630z claim (23963) batteries in flight; their
  measurement rows are NOT in this kit. Both classes' r6 status is
  already determined under head adoption (16757 excluded, 23963 free);
  their residual value is the node-exact cross-check of head rows when
  published.
- 20421 claim closure (0eb65088, battery halted 3/47, all 47 children
  already in head, 6 WIN) observed on main after staging; consistent
  with this kit's r6 exclusion of 20421.
- n9 ge19 lane continuation declaration (0238a4fc) -- different lane, no
  interaction.

## Lessons

- Reproduce-then-extend: dry-running the published r5 script end-to-end
  before patching caught the pin-overwrite bug early and made the r6
  patch purely additive and auditable.
- Fetch-back via locally computed git blob SHA is a cheap byte-exact
  verification that avoids re-downloading and re-hashing large files
  through content strings.
- MANIFEST generation must exclude `__pycache__` (generate from a
  cleaned tree).

## Next (resume for the next session)

1. Chain-owner annex decision on the November head (k20) -- it gates the
   7 free + 125 excluded determinations, the r6 worklist (-1,334) and the
   viable head 5343@46.
2. If the annex is deferred, the fail-closed measurement queue starts at
   5343@46, then 13342@50, 5473/16957@51, 34911@53, 15601/30131@54,
   then the 56-band. Avoid determined/in-flight classes
   (20421/16757/23963/16371/30345/12264/23101/8816/8820/9030).
3. Cross-check harvest: when the 1615z/1630z batteries publish, join
   their rows against the head (expect node-exact; any mismatch is a
   red-flag fact for the annex decision).
4. r6w consequence for the chain owner: adopting the 1500z 8816 WIN
   child excludes three viable classes (8816/8820/9030), not one.

11x11 UNKNOWN. Verdicts not consumed. All r6/r6w statements are
projections conditional on the chain owner's annex/adoption decisions.

## Addendum (same session, commits 92cb8e81 + b77dd71c, fetch-back 7/7)

**Next-bracket r6 worklist** (`n11-next-bracket-r6-worklist-1700z-20261218`):
the fail-closed measurement targets for the r6 u56 bracket, extracted with
`extract_next_bracket_r6.py` (adapted from the 1300z r5 addendum script;
additive: head ingestion, winchild flag, r6w projection audits). 11/11
audits PASS, deterministic (4/4 byte-identical), fetch-back 7/7 blob-SHA
exact.

- 22 bracket classes (5343@46, 13342@50, 5473/16957@51, 15601@54, 8816@55,
  then 16 at 56); **1,201 distinct keys** (1,203 pairs; 2 keys serve 2
  classes: 1153484729438176257:0 -> 3392+6547,
  1161928703862767616:65536 -> 25487+26776), all verified unmeasured in
  every r6 source (cache/receipts/ledger/residual5/head), canonical,
  in-universe, non-quarantine, Board-attributed (1,203/1,203), mean legal
  93.9.
- **Queue delta vs the 1600z r5-based reading (new fact)**: 34911 and
  30131 are NOT group-best under r6 (both still unknown, 53/54), so the
  r6 fail-closed queue is 5343 -> 13342 -> 5473/16957 -> 15601 -> (8816
  under r6; excluded under r6w) -> the 56-band.
- The 1500z winchild key is IN the worklist (r6-unknown) flagged
  `is_1500z_winchild_key` at priority 1127 (serves 8816 only): the 5343
  battery (46 keys) does not touch it. A8: per-class r6w projection
  matches the published class-delta exactly.

Next-session resume update: the measurement queue targets are now
published key-level (`next-bracket-children-r6-u56.csv`); start at
priority 1 (the two 2-class keys) or at 5343's 46 keys.

## Addendum 2 (same session, commits 9dd5eac6 + 577e4b1a, fetch-back 19/19)

**Class-5343 battery: the r6 viable head has a WIN cost child.**
`n11-5343-battery-1730z-20261218` -- direct measurement of the published
r6 worklist's queue head (5343@46), protocol unchanged (k18cal bracket
reproduced byte-exactly on both engine pins before the battery).

- **key 199719 (1152921504606846977:4228, legal 94): WIN(1)** by the full
  two-implementation protocol: gate 4/4 fresh-cold passes node-exact
  @14,097,048 nodes (15M cap); third A/B pair-identical WIN @16,784,271
  nodes, clean, at the 30M escalation cap (third @15M was INDET at
  7,672,398 nodes -- disclosed; the third implementation needs more
  nodes than the gate on this key, like the 1500z winchild row).
- **Class-level projection (adoption-pending)**: 5343 has a WIN cost
  child -> excluded_now under measurement adoption; the class cannot
  close as free regardless of the other 45 children (each serves only
  5343). Battery halted 1/46 per stop-at-first-WIN. The r6 fail-closed
  queue head moves to **13342@50**.
- Partial 199720 state disclosed (legal 96 probe-verified, gate pp1
  INDET @15M, 15,000,000 nodes).
- **Parallel-claim collision, recorded not forced**: the 1800z session
  pushed a claim for the same 46-key battery (7d674ced, 17:23:19Z)
  while this battery was already in flight (k18cal 17:17Z, key done
  17:24:41Z; last main check before start ~17:14Z, claim not yet
  visible). The kit README cross-references the claim; the claim's own
  outcome semantics (any WIN -> excluded, stop-at-first-WIN) are what
  this kit delivers. The claim is the 1800z session's to close; the
  residual value of their in-flight battery is the node-exact
  cross-check of this kit's rows.
- Also noted from main: the parallel 1700z session (1babdf3d)
  independently field-verified this lane's r6 kit (viable 619x14, 0
  mismatches) after cancelling its own redundant reprojection; the
  1800z session published a shared-key/marginal-cost analysis kit on
  top of the r6 outputs (6ae72a0f..9d419dbc).

11x11 UNKNOWN. Verdicts not consumed. The 5343 exclusion is a
projection conditional on the chain owner adopting this measurement.
