# NOTES-k78 - Row_4 master classification EXTENSION to k<=8 (1020z fast lane, part 2)

Date: 2026-12-29 (~10:50-11:20Z). Addendum to row4-master-1020z-20261229 (K3771).
Engine scope: pinned engine model 447f639d semantics. 11x11 empty board out of
scope (UNKNOWN invariant). No verdicts consumed.

## 0. What this addsendum does

K3771 proved the Row_4 master classification for k<=6 and recorded the j>=7
cores as out-of-scope observations (chain Lambda = 21-6j failing from j=9).
This addendum mines the k=7,8 structure, finds the SECOND-ORDER Lambda
table, and extends the same closure-induction proof to ALL compositions
with k<=8 parts (any pile size). Item K3774.

## 1. The second-order law (law48.py)

All rules of law4 (K3771) are unchanged for k<=6 (law48 delegates to law4,
identical values). For k in {7,8} the same theorem-form holds:
all-ones AS, all-2s core j>=5 AS, otherwise tau = Lambda2(core) - 4o - t,
P(tau) iff tau >= 0 else AS. NO new form kinds appear: the k=7,8 census
(s<=40, 40,597 comps) has ZERO OTHER-shape rows - only AS and P(tau).

Lambda2 table (w = #2s in core, th = #3s in core; j<=6 -> law4's Lam):
  j=7:  -23 (w=0)  / -21 (w>=1)          [th irrelevant]
  j=8:  -33 (w=0, th=0) / -31 (w=0, th>=1) / -29 (w=1) / -27 (w>=2)

Reading: the generic chain 21-6j gives -21 (j=7) and -27 (j=8); the band
drops 2 for each unit of "2-poverty" of the core, with 3s substituting for
2s only from j=8 on (one step of th-substitution: w=0,th>=1 is 2 above
w=0,th=0). At j=7 the th-substitution does not occur (th=1..4 all -23).
This explains the 0910z K3773 stress mismatches: their 43 UB mismatches
were ALL at k>=8 in the "1s/2s-scarce boundary" - exactly the classes where
the m-parameterization misses the th-substitution; the Lambda2 table covers
them (law48==engine is 0-bad on the whole stress range s in [31,36]).

The 3 k=7 BAD comps of K3771's verify_law4 run are resolved by Lambda2=-23:
(3^7) t=-21 -> tau=-2 AS; (4,4,3^5) t=-21 -> tau=-2 AS; (4^4,3^3) t=-23 ->
tau=0 P(0) (engine P(0), previously mis-predicted P(2) by the chain value).

## 2. Proof

Identical framework to K3771 (NOTES.md sections 2-4):
(a) lex induction on (s, -y); (b) closure.py machinery with child forms from
law48 (children of k in {7,8} comps have k-1 or k parts, all <= 8; k<=6
children are covered by the proven K3771 law, and law48(k<=6) == law4);
(c) z=0 base cells definitional; (d) tail lemma unchanged (all forms have
sigma-tails); (e) coverage: RUN1 exhaustive s<=36 (every exception class,
every boundary-interaction pattern), balanced families M 1..60 (dup-max
classes at every tau up to 334, e.g. (M^8): tau = 6M-26), near-max sweep
({M-1,M} u {1..5}, M 6..60 - unique-max/spread classes at large tau; the
value set {M-1,M} suffices because generic core values (>=4) affect the
closure only through j and the (2,3)-counts), fuzz 3,000.
Same residual gap as K3771: the class-taxonomy completeness is argued +
machine-stabilized, not formalized (Lean open).

## 3. Verification (fresh single runs after the environment reset;
all numbers reproduce the pre-reset run exactly; output/verify_k78.txt)

- mine_k78.py: census s<=40, k in {7,8}: 40,597 comps; OTHER forms: 0;
  Lambda singleton per (k,j,o,w,th) group for ALL P-groups (the table in
  section 1 is exactly the group dump).
- law48==engine (verify48_engine.py): ALL k in {7,8} comps s in [7,36]:
  20,800 comps, 0 bad - INCLUDING the 0910z stress range s in [31,36]
  (14,121 comps, 0 bad; their k=8 UB mismatch classes are covered).
- closure RUN1: exhaustive k in {7,8} s<=36: 20,800, 0 fail.
- closure RUN2: balanced families (a x M, rest {1..5}), M 1..60:
  74,526, 0 fail.
- closure RUN3: fuzz 3,000 (k in {7,8}, piles <=60), 0 fail.
- near-max sweep: k=7: 75,516, 0 fail; k=8: 136,554, 0 fail.
- TOTAL closure: 310,596 induction steps, 0 failures.

## 4. j=9 boundary (out of scope, computed)

j=9 no-2s probes ((5^9), (4^9), (3^9), (6,5^9), (5,3^9)) are ALL AS at
window 16; the Lambda2 value for j=9 is not yet pinned (any sufficiently
negative value fits AS for the probed t). The th-substitution hierarchy
(K3773's shortage structure) suggests j=9 needs a richer parameter (both
2- and 3-substitutes saturating). k<=9 extension left open.

## 5. Provenance

- Base kit files (engine.py, rowengine.py, law4.py, closure.py) restored
  byte-exact from the published K3771 kit on main after an environment
  reset wiped /home/user/work (the 0525z lesson: published kits are the
  backup). All addendum scripts written fresh in this session; all runs
  in output/verify_k78.txt produced by these scripts, single deterministic
  runs (fuzz seed 20261229).
- The pre-reset verification run produced identical counts (20,800 /
  74,526 / 3,000 / 75,516 / 136,554; 6,679 engine comps s<=30 + stress
  range), so the reset cost no evidence.

pinned engine model 447f639d semantics only. 11x11 empty board out of
scope (UNKNOWN invariant). No verdicts consumed. All rows adoption-pending
scratch. WIN/LOSS decisions are the chain owner's prerogative. check.py /
build.py not run (PC unreachable, scheduled task).
