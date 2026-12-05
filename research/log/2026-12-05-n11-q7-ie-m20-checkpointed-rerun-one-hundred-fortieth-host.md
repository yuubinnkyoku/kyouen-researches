# 2026-12-05 n11 q7 IE m=20 checkpointed rerun 140th host (kit 1)

Long-term lane, 140th host execution, first kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

The 139th host kit 2's carried-over item — "the m=20 fixed-IE rerun
needs a host with a longer command cap (or a split/checkpointed
runner)" — is closed with exactly the suggested tool: a
split/checkpointed runner derived byte-wise from the published
repaired script (139th kit 2's orders_allfull_repaired.js, git blob
56ae6e9d...). The runner strips the published script's trailing
main(); call and appends a checkpoint main whose side mode chunks the
outer row index a under a wall-clock budget, writing JSON partials
(additive BigInt counts, Number keys Smask*2^NC+packed) and resumable
state to the persistent knowledge mount; the ie mode merges partials
and runs the published IE loop verbatim. The generator (make_ckpt.py)
and the sha256 comparison are part of the kit, so the search core is
byte-derived from the published file by construction.

Live work on this host: m=17 direct re-run of the unchanged published
repaired script (58 s, byte-match); m=17 full checkpointed cycle with
10 s budgets (3 chunks per side, byte-match); m=19 checkpointed run
(sides 113.8 s / 112.2 s, single chunk each, byte-match); m=20 run 1
(sides 222.7 s / 220.1 s, single chunk each); m=20 run 2 with 150 s
budgets (2 chunks per side, different boundaries); ie merges for all
of the above; the published bonferroni_check.py re-run on the
assembled 14-line input.

## Verified facts (all gates PASS, verifier 2x byte-identical, 34 PASS / 0 FAIL)

- **The m=20 fixed-IE cell is second-host verified**: N(20,24) =
  2,222,301,771,651,513,197, S = [0, 34877912573088000,
  161597806080000, 178082887970, 127665157, 15990, 0...],
  subsets_used = 3606, dropped_orders = 0 — byte-identical to the
  published orders_m20_published.jsonl (blob 93786315..., publishing
  lane commit 979102fc), ms excluded.
- **Cross-algorithm**: the value equals the K1715 transfer-matrix
  value for m=20 (third algorithm). The two-algorithm determination
  of N(m,24) m=7..20 is now second-host verified end to end.
- **Determinism**: m=20 run 1 (1 chunk/side) == run 2 (2 chunks/side)
  byte-identical after ms/ckpt-field exclusion; chunk boundaries
  differ; the m=17 cycle re-run inside the verifier uses its own
  boundaries and still matches. BigInt/Number-key arithmetic makes
  the merge order-free by construction.
- **Published Bonferroni stack**: assembled input (published m=7..16,18
  lines byte-matched against the shipped published reference + this
  kit's m=17/19/20 lines) passes the unchanged published
  bonferroni_check.py: TOTAL 118 PASS, OVERALL PASS, including the
  m=20 closed form S_1 == (m-3)*V1cf(m) (V1cf(20) =
  2,051,641,916,064,000), the T-S_1 <= N <= T-S_1+S_2-S_3+S_4-S_5
  bracketing (all six partial sums verified), and the proved S_2
  bound.
- **Negative controls T1-T5** all fire. T1 was initially vacuous
  (the first partial entry belonged to a non-load-bearing Smask);
  fixed by choosing the first A-entry that provably pairs with a
  B-side entry under pa | pb == Smask, so the +1 corruption must
  change N. Disclosed as a verifier self-correction before
  publication.

## Hazards and honesty

- The verifier does not re-run the m=19/m=20 side enumerations live
  (~450 s at m=20 on this 1-core host); it re-runs the m=17 direct
  run and the full m=17 checkpointed cycle live, validates the
  shipped partials' tiling, and re-executes the complete IE merge
  arithmetic from the shipped partials. The raw partials for m=19
  and both m=20 runs are shipped so the merge is independently
  re-runnable in seconds; the sides re-run in ~8 minutes from the
  shipped runner if desired.
- The 139th host's finding F1 stands: the publishing lane's committed
  "fixed" orders_allfull.js remains non-executable (POW scoping
  bug); its in-place repair stays with the publishing lane/owner per
  AGENTS.md.
- Wall times (58 s m=17 direct; 113/112 s m=19 sides; 223/220 s m=20
  sides; ~450 s total m=20) are this host's bookkeeping only.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643,
13758, 14103, 16513 included) remain UNKNOWN at every point of this
kit. This kit audits reproducibility of a q=7 wall-counting IE
experiment only; no game-theoretic measurement was made and no
verdict was consumed.

## Next resume

- Second-host coverage still missing for the 138th host kits 1-5 and
  the 139th host kits 1-2; the closeout window is
  (2f90acb9, next HEAD].
- Re-fetch latest main before any push; hourly parallel-run caution.
