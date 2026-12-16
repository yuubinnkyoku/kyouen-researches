# Round 117 audit brief

Two reviewers were used: a subagent with web access (literature and proof referee) and the
standing opencode route. This file records what was asked and what came back, because the
round's main theorem came **out of** the audit rather than preceding it.

## What was sent

The claims, as stated before the audit (numbers already measured):

- **A1.** `A A^T = (t+1) I + Adj(Gamma_p)` and `A^T A = (s+1) I + Adj(Gamma_l)` entry for
  entry, for `A` the point–line incidence matrix of `GQ(s,t)`.
- **A2.** Hence `rank_Q(A) = v − g` with `g = s^2(st+1)/(s+t)`, the multiplicity of the
  eigenvalue `−(t+1)` of the point graph.
- **A3.** On the doily, `GQ(2,4)`, `W(3,3)` and `H(3,4)` every nonzero invariant factor of
  `A` is 1 (`coker` free). Controls: `PG(2,q)` for `q = 2,3,5` do carry nontrivial factors.
- **A4.** Consequently `rank_p(A) = rank_Q(A)` for **every** prime `p`, on every board.
- **A5.** `SNF(A) = SNF(A^T)`, so the Smith group is duality-invariant and cannot separate
  `W(3,3)` from `Q(4,3)`.
- **A6.** The Laplacian of the same point graph carries large torsion (`2^81 · 5^23`), while
  the incidence matrix carries none, so torsion belongs to the operator, not the geometry.

Asked: is any of this published; is the `PG(2,q)` control fair; where is it wrong, circular
or vacuous; and the single most important warning.

## What came back

**A1 — the identities are right, my *definition* was wrong.** The referee rebuilt every
board independently and confirmed both identities entrywise (standard: Payne–Thas,
*Finite Generalized Quadrangles*; Brouwer–Van Maldeghem, *Strongly Regular Graphs*, CUP 2022).
But the brief's axiom — "every two points on exactly one line" — is the **linear-space**
axiom. Under it `A A^T = tI + J`, which forces `s = t` and `s = 0`. The quadrangles refute
their own definition. The correct axiom is "**at most** one line". The brief was fixed; no
code or claim depended on the wrong wording, but `PG(2,q)` would have qualified as a
quadrangle under it, which would have destroyed the control.

**A2 — true but empty.** `rank(AA^T) = rank(A)` over the reals (PSD, and
`ker AA^T = ker A^T`), and the multiplicity `s^2(st+1)/(s+t)` is the standard SRG formula.
Two lines of linear algebra, not a finding. Demoted to a lemma; the sentence "so the nullity
equals that multiplicity" restated its own premise and was cut.

**A3 — reproduced exactly, but the calibration was not mine.** The referee computed
`1^10`, `1^21`, `1^25`, `1^21` independently, and added `Q(4,3)` and the grids `GQ(1,t)`.
Two hard facts: trivial SNF is *equivalent* to "no `p`-rank drop for any prime", and the
`p`-ranks of `W(3,q)` are **published** — Sastry–Sin (Proc. Sympos. Pure Math. 63, 1998) for
even `q`, Chandler–Sin–Xiang, *J. Algebra* 318 (2007), arXiv:math/0603100 for odd `q`. The
`PG(2,q)` SNFs are also published: Chandler–Sin–Xiang, *Trans. AMS* 358 (2006),
arXiv:math/0312506, whose `n = 2` case gives exactly the trailing factors `6, 12, 30` this
round measured. So the three `PG(2,q)` values are a reproduction, not a calibration I
invented — which is better for the round, and had to be said.

**A4 — refuted as stated; this is the claim a referee kills.** "Every board, every prime"
is not a consequence of four samples, and P. Sin, "Smith normal forms of incidence matrices",
*Sci. China Math.* 56 (2013), arXiv:1401.8210 lists the SNF of generalized-quadrangle
incidence matrices as **open** ("no cases solved"). Four boards cannot carry a universal
quantifier.

**A4's replacement — the round's actual theorem.** The referee supplied the missing step,
which this round then verified exactly. `A A^T` has exactly three eigenvalues —
`alpha = (s+1)(t+1)` once, `beta = s+t` with multiplicity `v−1−g`, and `0` with multiplicity
`g` — so its minimal polynomial divides `x(x−alpha)(x−beta)`. If a prime divides none of
`alpha`, `beta`, `alpha − beta`, the three roots stay distinct mod `p`, the matrix is
diagonalisable over `F_p` with the same multiplicities, so `rank_p(AA^T) = 1 + (v−1−g) =
rank_Q(A)`; and since `im(AA^T) ⊆ im(A)`, `rank_p(A)` is squeezed to that same value. Hence
**only primes dividing `alpha beta (alpha − beta) = (s+1)(t+1)(s+t)(st+1)` can appear**. That
is five primes or fewer on every board measured, all of which were already in the scan — so
the census closes into a proof instead of a sample, and `W(3,5)` and `W(3,7)` (400 × 400) go
from "`p`-rank evidence only" to proved.

**A5 — refuted, and vacuous.** `SNF(A) = SNF(A^T)` holds for any matrix, so "transpose
invariant therefore duality invariant" is a tautology, and the conclusion is empty: the
Smith group is *trivial* on every board, and a trivial group detects nothing. Deleted. The
referee also corrected the surrounding fact: `|K|` is *identical* for `W(3,3)` and `Q(4,3)`
(forced by the shared `srg(40,12,2,4)` spectrum); only the group structure separates them.

**A6 — the moral was self-defeating.** "Torsion is a property of the operator" is the same
argument that demotes the round's own headline, and the contrast as stated is false:
`PG(2,q)` *and* `AG(2,q)` both carry incidence torsion. Cut to one sentence.

**The control was unfair, and the fix was cheap.** A projective-plane incidence matrix is
square and nonsingular with `|det| = q^{(v−1)/2}(q+1) > 1`, so **no** 0/1 matrix of that shape
can have all invariants 1 — the "failure" is forced by invertibility, whereas a quadrangle's
incidence matrix is never invertible (`g > 0` always). The fair control is `AG(2,q)`: wide
(`q^2 × q(q+1)`), full row rank, so trivial invariants were not excluded, and yet
`AG(2,2) = 1^3·2`, `AG(2,3) = 1^6·3^3`, `AG(2,5) = 1^15·5^10` all carry torsion. Both were
added; the `PG(2,q)` numbers are kept and labelled as forced by invertibility.

## What the round did with it

- Deleted A5 and the gate on it (`transpose_snf_equal`), which could never fail.
- Removed A4's universal quantifier; replaced it with the critical-prime criterion, proved
  and gated. `rank_p` is still measured at all 18 primes, and the criterion's claim is that
  only the critical subset is *needed*.
- Added `AG(2,q)` as the fair control, and a test that `AG(2,q)` really is a linear space
  (every pair on exactly one line), so the control differs from a quadrangle in the axiom
  and not in a parameter.
- Added the exact certificate `(AA^T)(AA^T − alpha)(AA^T − beta) = 0` over `Z`, plus a
  negative test that the certificate *can* fail — without it the certificate was untestable.
- Added a parameter-matched scramble: partial linear spaces with the doily's `v, b, k, r` and
  `lambda <= 1`, reached by random two-line trades. 32 of 40 carry torsion, 0 of 40 for
  `GQ(2,4)`'s parameters, so freeness is geometric rather than parametric. The shelling test
  refuted the round's own earlier hypothesis that deleting a point would break freeness.

Not fixed: the reviewer did not hand-check the `H(3,4)` `s = 4, t = 2` orientation, which
this round takes from the corpus board module (`K2476`) rather than deriving.
