# Addendum (2225z): obligation recount vs the 2245z batch-29 claim - independent convergence on the cheapest six

The obligation recount (361b4dde, published 22:59:56Z) stated "no
batch-29 claim exists yet" against HEAD c5ff7f5d; that line was
STALE at publication: the 2245z session's batch-29 claim
(593d2bd659, 22:58:10Z) landed while the recount was being pushed.
Correction and the substantive finding:

## Convergence (two-context confirmation)

The 2245z batch-29 claim selected, as the next cheapest after
batch 28 per its own fresh 22:44-22:50Z whole-mount re-derivation:

  r37537==r2224, r49758==r2224, r46165==r739, r46243==r739,
  r20928==r1052, r3508==r1183

The 2225z recount (marker-based semantics, independent derivation
in a different container) ranked the SAME six rows as its cheapest
six, in the same order:

  r37537/r49758 @7,119,610 (r2224 group, 3-member, both open rows
  taken), r46165/r46243 @7,279,786 (r739 group, 3-member, both
  open rows taken), r20928 @7,302,418, r3508 @7,480,822.

Both sessions also closed the two exactly-3-member groups wholesale
(b15 r718 / b19 r2260 precedent) and both continue exactly above
the batch-28 ceiling (r45102 @7,087,749). This is the same kind of
two-context selection convergence previously recorded for batch 21
(2010z claim vs 2050z independent re-derivation) and batch 28
(2139z vs 2115z).

## Remaining disclosed discrepancy (does not affect near-term selection)

The 2245z re-derivation counted 43 qualifying groups / 47 open
rows; the 2225z recount counted 52 groups / 59 rows with stricter
marker-based semantics (complete = done AND third.done anywhere in
_n11*; unmeasured = no r<N>.done anywhere). The 9-group / 12-row
difference sits entirely in the more expensive tail: the cheapest
SIX rows are identical under both derivations. Likely cause
(hypothesis, not resolved): the 2115z-lineage semantics do not
count some of the recount's complete partners (treatment of
side-bank vs lane partners, or cap/cross-check requirements);
their walk scripts are not published, so the gap stays disclosed
rather than resolved. Neither count affects the batch-29 selection
or anything cheaper than ~7.5M partner nodes.

## Epistemic state (disclosed)

Unchanged: verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner-only; result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
