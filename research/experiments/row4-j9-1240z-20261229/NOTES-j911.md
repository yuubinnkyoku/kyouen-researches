# NOTES-j911 - Row_4 master classification EXTENSION to k<=11 via the MASTER FORMULA (1115z fast lane, session 2)

Date: 2026-12-29 (~12:45-13:00Z). Continuation of the 1115z declaration
(01388d42, kit row4-j7-1115z-20261229 planned). Engine scope: pinned engine
model 447f639d semantics. 11x11 empty board out of scope (UNKNOWN
invariant). No verdicts consumed.

## 0. What this addendum does

Three things, in one lineage:

1. CROSS-DERIVATION of K3774 (the independent re-derivation the 1020z lane
   invited): the master formula below reproduces the published second-order
   (w,th) table EXACTLY - law49 == law48 on ALL 40,597 k in {7,8} comps
   s <= 40 (the K3774 census range), 0 mismatches.
2. EXTENSION to k <= 11: the same theorem-form holds at k = 9, 10, 11 with
   the master Lambda formula, resolving K3774's stated limitation
   ("j=9 unresolved, richer parameter needed").
3. UNIFICATION: K3771's generic chain (21-6j), K3774's (w,th) table, and
   the new j = 9, 10, 11 structure are three views of ONE closed formula.

## 1. The master formula (law49.py)

For a core c_1 >= ... >= c_j (values >= 2) with j >= 7:

    Lambda(core) = h(j) + sum_i max(0, 2*(i - 4 - c_i)),
    h(j) = -j^2 + 5j - 9.

A core value c at position i contributes 2(i-4-c) iff c <= i-5. Since the
core is sorted descending, the contributing values are exactly the small
values in late positions: the "shortage substitution hierarchy" continues
uniformly in j:

  j=7 : 2s contribute (positions 7+)          -> {-23, -21}
  j=8 : + 3s (position 8+)                   -> {-33, -31, -29, -27}
  j=9 : + 4s (position 9+)                   -> {-45, -43, -41, -39, -35, -33}
  j=10: + 5s (position 10+)                   -> {-59, -57, -55, -53, -51, -49, -47, -45, -41, ...}
  j=11: + 6s (position 11+)                   -> {-75, -73, -69, -67, -63, -61, -57, ...}

(All corrections are even, so Lambda always keeps the parity of h(j);
the lists show the small-correction end, "..." = deeper combinations.)

Checks: h(5) = -9 and h(6) = -15 equal the K3771 chain 21-6j, and the
correction vanishes identically for j <= 6 (i <= 6, c >= 2), so the formula
is a strict extension of the K3771 chain. For j in {7,8} it reproduces the
K3774 (w,th) table: at j=7 only the LAST 2 (position 7) contributes +2
(w>=1 -> -21); at j=8 a 3 at position 8 contributes +2 (th>=1 -> -31),
the single 2 sits at position 8 (+4 -> -29), two 2s at positions 7,8
(+2+4 -> -27). th is irrelevant at j=7 because 3s contribute only from
position 8. This also explains WHY the 3-for-2 substitution "starts at
j=8" (K3774's reading): position i = 8 is the first where a 3 can satisfy
3 <= i-5.

All other rules are inherited unchanged from law4 (K3771): k<=3 form rules
and exceptions, all-ones AS, all-2s core j>=5 AS (the formula itself
yields tau < 0 there for j >= 6; j=5 remains load-bearing), and the family
band tau = Lambda(core) - 4*o - t, P(tau) iff tau >= 0 else AS.

## 2. Cross-derivation vs K3774 (independent check, output/out_cross.txt)

- LamF vs Lam2 (published table): all j in {7,8} cores over the alphabet
  {2..6} (complete: values >= 5 never contribute at j <= 8 and Lam2 reads
  only (w,th)) + 20,000 random cores with parts up to 97: 20,825 cores,
  0 mismatches.
- law49 vs law48 (published, verbatim copy at law48_table.py): ALL k in
  {7,8} comps s <= 40: 40,597 comps, 0 mismatches.

The two derivations are independent: K3774's table was mined from a
k=7,8 census (group dump per (k,j,o,w,th)); the master formula was derived
from k=9,10,11 magnitude probes (position-weighted corrections) and then
specialized DOWN to j=7,8.

## 3. Proof (k <= 11)

Identical framework to K3771/K3774 (lex induction on (s, -y); closure.py
machinery with child forms from law49; z=0 base cells definitional; tail
lemma unchanged). Children of k in {9,10,11} comps have k-1 or k parts:
k-1 <= 10 children are covered by K3774 (k <= 8, and law49 == law48
verified) plus this session's k=9,10 batteries (run in that order), and
same-k children have smaller s (induction).

Coverage battery (closure49.py; the signature memo dedups identical
checks - for k >= 7 the base cell y = 4-B is always negative, so the
check is a pure function of (sigma, form_X, children forms); per-comp
semantics unchanged):

- RUN1 exhaustive: ALL k in {9,10,11} comps s <= 36: 27,597, 0 fail.
- RUN2 balanced families (a x M, rest over {1..5}; {1..6} for k=11 -
  the j=11 contributing alphabet), M 1..60: 670,736, 0 fail.
- RUN3 near-max sweep ({M-1,M} U {1..5}; U {1..6} for k=11), M 6..60:
  2,084,720, 0 fail. The value sets contain the FULL contributing
  alphabet {2..j-5} at every j <= 11, which is what the substitution
  hierarchy requires (the K3774 rationale "generic values >= 4 affect
  the closure only through j and the (2,3)-counts" generalizes to
  "generic values >= j-4 affect the closure only through j and the
  small-value counts n_2..n_6, whose position-weights are fixed by
  sortedness").
- RUN4 fuzz 3,000 (k in {9,10,11}, piles <= 60, seed 20261229): 0 fail.
- TOTAL: 2,786,053 induction steps, 0 failures.

Same residual gap as K3771/K3774: class-taxonomy completeness is argued
+ machine-stabilized, not formalized (Lean open).

## 4. Verification (all numbers from this session's single deterministic runs)

- law49 == engine (verify49_engine.py, full window: tau+4 for P, 14 for
  AS; cache cleared per s):
  k=9 s in [9,40]: 21,704 comps, 0 bad
  k=10 s in [10,40]: 20,545 comps, 0 bad
  k=11 s in [11,40]: 18,477 comps, 0 bad
  TOTAL 60,726 comps, 0 bad. (For k >= 9 the s <= 40 range is all-AS - the
  P band starts at larger s, e.g. (6^9) P(5) at s=54 - so the P evidence
  is carried by the magnitude battery below.)
- P-band magnitude (verify49_mag.py, window = tau+12, per-comp cache
  clear, stratified one+ rep per (family, a, o, small-counts, tau-bucket)
  class over balanced M in 6..12 / near-max M in 8..12, tau <= 24, plus
  the (m^k) entry ladder): k=9: 260, k=10: 260, k=11: 260; 0 bad.
- Prediction-free Lambda mining (mine_j911.py; engine-derived tau, implied
  Lambda = tau + 4o + t, compared to LamF): 40 probes across
  (m^k) ladders and small-tail mixes, 0 mismatches. Mined values include
  j=9: -45, -43, -41, -39, -35; j=10: -59, -55, -53, -51, -45;
  j=11: -69, -67, -63, -61, -57 - the substitution hierarchy of section 1
  is directly visible in the engine data.

## 5. j >= 12 boundary (out of scope, computed)

The formula is conjectured for ALL j >= 7 (it is uniform in j), but the
k <= 11 claim is what the battery covers: at j=12 the contributing
alphabet grows to {2..7} (7 at position 12 contributes +2), which the
k=11 value sets do not realize. Probes: (6^12) and (7^12) are AS as
predicted (output/out_mine.txt). Extending the battery to k=12,13,...
needs value sets {1..j-5} in RUN2/RUN3 (and the census/magnitude
ladders); left open.

## 6. Provenance

- The pre-publication session (~11:15-12:45Z) was interrupted by a
  context compaction, and /home/user/work had been wiped by an
  environment reset (~12:40Z); the workdir was rebuilt from the published
  kits and all evidence re-derived fresh in this session. Base kit files
  (engine.py, rowengine.py, law4.py) are byte-exact copies of the
  published row4-master-1020z-20261229 kit (SHAs in MANIFEST-sha256 match
  the published MANIFEST). All addendum scripts were written fresh; all
  runs in output/ are this session's single deterministic runs.
- K3774's k=7,8 published verification was also re-run with the rebuilt
  kit post-reset (law48==engine: k=7 s<=33 6,019 comps 0 bad; k=8 s<=36
  10,660 comps 0 bad; window 90), reproducing their counts.

pinned engine model 447f639d semantics only. 11x11 empty board out of
scope (UNKNOWN invariant). No verdicts consumed. All rows adoption-pending
scratch. WIN/LOSS decisions are the chain owner's prerogative. check.py /
build.py not run (PC unreachable, scheduled task).
