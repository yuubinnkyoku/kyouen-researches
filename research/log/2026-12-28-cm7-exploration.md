# 2026-12-28 c=j-7 exploration (K3705) - fast lane 2026z

## Session context

Same session as K3703 (c=j-6 master theorem) and K3704 (c=j-5 master
theorem). After both master theorems were published and fetch-back
verified, the session continued to the next target: the c=j-7 probe, to
test the s-parity alternation pattern (predict: collapse, slope -1).

## Work

1. **K3703 published** (commit 1050995d): prove_cm6.py 321,880 checks
   ALL PASS; K3701/K3702 promoted; fetch-back verified (all sha256 match).
2. **K3704 published** (commit cc61274c0): prove_cm5.py 250,915 checks
   ALL PASS; K3697 promoted; fetch-back verified (all sha256 match).
3. **c=j-7 probe** (new, kit cm7-exploration-2026z-20261228):
   - probe_cm7.py: row classification FIT/ECHO/PURE, b=1..4, m<=22,
     j<=12, z<=40: OTHER count 0 in every file.
   - Findings: 3rd collapse line (alive band m in [max(b,2), b+8]);
     right-band z0 = (b+7)-|m-7| with 2-slope w-decay (cm6-type, no
     j-plateau); (z0,P)-universality BREAKS (same-z0 rows with different
     j_max - first break in the series); slices A9 (k>=5 pure parity,
     earliest all-ones death) and S8 (m>=9 pure parity, echo chains to
     length 4).
   - Published as K3705 (empirical exploration).

## Notes for the next session

- K3705 was free at push time. If a collision occurred, renumber per
  AGENTS.md (late-comer renumbers) and note it in the item.
- Next fast-lane targets, in value order:
  1. prove_slices7.py (A9/S8) - both slices have constant tails and finite
     supports; K3700-style proof, easy.
  2. Death-condition analysis for the c=j-7 band (the (z0,P)-break):
     tabulate j_max over (b,m) in the band, look for the third parameter
     or an inductive child-transition rule.
  3. prove_cm7.py once the law is clean.
  4. Series-level: after c=j-7, the "collapse iff s odd" law has 5 points;
     c=j-8 probe would be the 6th (predict: alive, slope +1).
- The 2-slope decay on an odd-s line (first seen here) suggests the
  j-plateau (c=j-5) and the 2-slope (c=j-6, c=j-7) are both generic and
  the crossover position (j=5, j=6/7) drifts with s.

## Epistemic boilerplate

11x11 root status UNKNOWN, unchanged. This lane consumes no verdicts.
All rows adoption-pending scratch. WIN/LOSS judgments are the chain
owner's sole prerogative. check.py/build.py not run.
