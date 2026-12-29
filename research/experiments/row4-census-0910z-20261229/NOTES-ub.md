# NOTES-ub: Row_4 UB-region (k>=5, t<0, tau2>=0) P-band law - addendum to K3772

Engine: pinned model 447f639d semantics, Row_4(X,y)=H(y+B-4,X,y), row
recursion form (dual-verified against raw H in the K3772 kit).

## Census (fit set)

All UB comps s<=30, y<=60: 20,960 comps. Forms: AS (17,002) or P(tau)
(3,958). ZERO other shapes -> the K3772 claim "no SPEC in UB" is
reconfirmed at s<=30 with the window extended, and extended to s<=36
(57,667 more comps, y<=70, 0 OTHER; total 78,627).

## The law (CONJECTURE, law_ub.py)

tau = tau2 - 4(k-4) + 2*m, form = P(tau) if tau>=0 else AS, where
tau2 = s-k-2n+4 and m = effective count of 1s:

  bulk:   m = min(ones, k-4)
  ones==0:                     m = min(twos, k-6) - (k-6)   (2-shortage)
  twos==0, 1<=ones<=k-7:       m = ones-1                    (no-2s shortage)

Exceptions (exact, complete at s<=30):
  k=5 all-{1,2} table: (2^j,1^(5-j)) -> AS except j=4 -> P(0)
  k=5 family (n, n+tau2-2, 1,1,1), n>=4, tau2<=2 -> P(tau2)
  k=6 family (n, n, 1,1,1,1), n>=4, tau2==2 -> P(0)
  k=6 (2^4,1^2) -> AS

Equivalently tau = tau4 - 2*d with tau4 = tau2-2(k-4) and d = (k-4)-m
the "1-shortage" (d can exceed k-4 when 2s are also scarce).

## Verification

A (fit set, s<=30, y<=60): 20,960 comps, 0 mismatches, 0 OTHER.
B (fresh stress, 31<=s<=36, y<=70): 57,667 comps, 43 mismatches
   (k=9: 35, k=8: 6, k=10: 2), 0 OTHER. All 43 are in the
   1s-and-2s-scarce boundary (ones+twos<=2 with k>=8, or ones=0,twos=0
   at deep tau2), where the shortage correction deepens further than
   the k<=9-fitted offsets. Full dump: output/ub_stress_mismatches.txt.

## Interpretation for the proof lane (K3771)

- The P-band position is governed by the 1-count with saturation at
  k-4; 2s substitute for missing 1s only above a per-k floor (k-6),
  and 3s appear to substitute when 2s are absent (k=9, twos=0,
  ones<=k-7 -> m=ones-1). The stress mismatches show this substitution
  hierarchy continues (deeper parts, deeper tau2), so the closed form
  likely needs the full "small-part supply" recursion; the boundary
  data is dumped for that work.
- k=5 and k=6 are FULLY classified (0 mismatch at s<=30 and 0 in the
  stress range): combined with law_row4.py (k<=4) and C-class AS,
  Row_4 is now completely classified for k<=6 by closed-form
  conjectures + the k>=7 bulk.

## Files

law_ub.py       the law; verify_ub.py  fit+stress verifier (writes
verify_ub.txt); ub_band.py census generator (per-comp dump);
ub_summary.py  cross-tab + stress-mismatch generator; output/
ub_xtab_s30.txt (k,tau2,ones,twos)->(form,tau) evidence table;
output/ub_stress_mismatches.txt all 43 stress failures.

pinned engine model 447f639d semantics only. 11x11 empty board out of
scope (UNKNOWN invariant). No verdicts consumed. All rows
adoption-pending scratch. WIN/LOSS decisions are the chain owner's
prerogative. check.py/build.py not run (PC unreachable, scheduled task).
