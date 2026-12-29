# 2026-12-29 0830z fast lane - second row (c=2) closed form (K3763): d>=2 threshold PROVED

## Selection

Continuing the 0745z session's open thread: the Row_c (c>=2) structure and
the missing d(X) values (d = number of leading all-sigma rows; empirical
distribution {0,1,2,4,5} with 3 and everything >= 6 absent at s<=12).
Checked latest main (tip 4623ad93, 07:53Z, n11 long-term lane active):
K3763-K3766 free; searched for row2/c=2 work - only K1314 (November,
"belowband row2", a different object: collapse identities for a restricted
family, not the c=2 diagonal closed form) and an unrelated Hecke verifier.
Selected the Row_2 closed form as the highest-value completable target:
Row_2 is the first failing row for 172/912 of compositions (the dominant
d=1 class) and the d>=2 threshold lives exactly there.

## Discovery sequence

1. Structure census (s<=14, c<=8): failing rows are NOT always P-forms
   for c>=3 (e.g. Row_5(1,1,1) = [0,2,0,2,1,...] has two 2s; (3,) rows
   are shifted), but Row_2 looked like a P-form or all-sigma everywhere.
   Classification at s<=16: 624 P-forms, 288 all-sigma, only 2 "other"
   - and both are X=(1,), X=(2,) (B(X)<=2, base cells inside the row).
2. tau_2 tabulation suggested the law tau2 = s - k - 2*max + 4:
   (n^m): (m-2)(n-1)+2; (2,1^j): 1; (1^k): 2; (n,1^j): 3-n. Verified on
   every single data point in the s<=12 table, then 4,505 comps
   (s<=22, y<=80): 0 failures. Also tau2 = 5 - 2k - t (t = corner
   surplus), i.e. tau2 depends only on (t, k).
3. The d>=2 law crystallized: d>=2 <=> t<0 AND tau2<0 (0 mismatches,
   s<=16, 912 comps). Since t+tau2 = 5-2k, d>=2 forces k>=4.
4. Proof found by MIRRORING the K3762 corner proof: the child parameter
   laws are the corner laws with the two sides swapped (unique-max split
   tau+1 instead of t-1, other splits and removal at delta=-1 instead of
   +1). Realizability mirrors too: dm=0 => tau2>=2 (corner: dm=0 =>
   t<=-1). The whole proof (base s<=4 + strong induction, tails T1/T2,
   windows G1/G2 with a tau-independence bridge for tau2>=1) went
   through with 17 machine layers, all PASS.
5. Two checker bugs found and fixed during hardening (documented as
   lessons): (a) identifying the split pile by sum-difference is wrong
   (always 1) - must compare against the expected um-split composition;
   (b) combo_of misclassified all-ones as dp=1 (m>=2) although all-ones
   has no splittable pile - the all-ones combo (0,0,1) was silently
   missing from the window checks until the definition was fixed to
   "a pile >=2 that is not the unique max exists". Also the T2/T1
   tau-independence references must anchor at the first tau with a valid
   cell (y>=0), not at tau=2 blindly.

## The (3,) exception

X=(3,) has tau2 = 0 but an all-sigma second row. Mechanism: its only
child is the exceptional (2,) (B=2, base cell at y=0 makes its row
[0,2,0,...] - sigma at y=0 instead of 1-sigma), and the mex chain locks
to sigma. No s>=5 composition has (3,) as a child, so the exception stays
a base case and never contaminates the induction.

## What remains open (next fast-lane candidates)

- d=3 hole: no composition with d=3 exists at s<=12 while d=4,5 do.
  With K3763, d in {0,1,2} is completely closed by (t, tau2) signs; the
  hole is now precisely a Row_3/Row_4 question. Row_c for c>=3 is NOT a
  P-form in general (multiple 2s, shifted patterns), so a direct
  extension of the K3762/K3763 method needs a new shape invariant.
  Observed structures worth mining: X=(1,1): rows c>=3 are single-2 at
  y=c-2; X=(2,1): rows c>=4 are [sigma*(c-4), 0,2,0,2, sigma...];
  X=(3,3): row 4 and row 6 both single-2 at y=6. A "delayed toggle"
  frame (row c = corner recursion with the toggle option only from
  z >= c in shifted coordinates) is the cleanest lens found so far.
- Y(X,c) closed form for c>=3 (K3759 remains open beyond c=2).

## Publication

Kit research/experiments/row2-closedform-0830z-20261229/ (engine.py pin
447f639d sha256 952fcdae..., rowengine.py, verify_row2.py, NOTES.md with
the full proof, MANIFEST-sha256, output/verify_row2.txt with all 17
layers PASS). K3763 item (status: proved). This log. Pushed to main
directly per AGENTS.md (no branch/PR), fetch-back verified byte-exact.

## Epistemic boilerplate

Pinned engine model 447f639d semantics only. 11x11 empty board out of
jurisdiction (UNKNOWN invariant); verdicts not consumed; all n11 rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right. check.py / build.py NOT run (no PC access from this
sandbox). The universal claims are proved within the machine-audited
proof structure; finite layers are evidence and coverage, not the proof.

## Post-push incident (resolved same session)

The first push (3ecd6b52) placed the six kit files at the repo ROOT
(row2-closedform-0830z-20261229/...) instead of research/experiments/,
because the push script derived remote paths from local paths with a
replace() that dropped the research/experiments/ prefix. Detected by the
fetch-back check (2/8 OK). Fixed in ba520b45 (correct-path push, 6/6
byte-exact) and six cleanup commits removing the stray root copies.
LESSON for the next lane: build the remote path list explicitly per
destination (kit / item / log), never by string-replacing local paths;
and always run the fetch-back before declaring publication done.
