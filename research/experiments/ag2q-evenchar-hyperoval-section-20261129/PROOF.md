# PROOF.md — The hyperoval section: complete q+2 caps covering all directions in AG(2,2^e)

All proofs are self-contained. q = 2^h, h >= 2. PG = PG(2,q) with homogeneous
coordinates (X:Y:Z); AG(2,q) arises from PG by deleting a line (the line at
infinity) whose q+1 points are the affine directions. A *direction* of an
affine line is its unique common point with the line at infinity; a point set
S in AG *determines* direction d if some line of direction d is a secant of S
(meets S in >= 2 points).

## 0. Setup and the hyperoval

Let C = {(t : t^2 : 1) : t in GF(q)} ∪ {(0:1:0)} — the conic X^2 = YZ. (Check:
(t, t^2, 1) satisfies X^2 = t^2 = Y·1 ✓; (0:1:0) satisfies 0 = YZ = 0 ✓.)
Let N = (1:0:0) be its nucleus: the tangent to C at (t, t^2, 1) is the line
Y + t^2 Z = 0 (the affine horizontal line y = t^2), and all these tangents
pass through (1:0:0), as does the tangent Z = 0 at (0:1:0). Set
H = C ∪ {N}, |H| = q + 2.

## 1. Lemma A (no three collinear; secant inventory) — PROVEN

**Lemma A.** All C(q+2, 2) lines spanned by pairs of points of H are pairwise
distinct, and each meets H in exactly its two defining points. Consequently
H has no three collinear points, H has no tangent (every line through a point
of H is a secant of H), and every line of PG meets H in 0 or 2 points.

*Proof.* We inventory the q^2+q+1 lines by four families and show each meets
H in exactly 0 or 2 points, with the 2-point lines being precisely the pairs.

(1) The q horizontal lines Y + cZ = 0 (all tangents to C at its affine
points; they all pass through N = (1:0:0)). It meets the parabola part where
t^2 = c: exactly one point (squaring is bijective in characteristic 2), plus
N itself: exactly 2 points of H.

(2) The line at infinity Z = 0: it contains (0:1:0) and N and no affine
point of C: exactly 2 points of H.

(3) The q vertical lines X = cZ (c ∈ GF(q)): substituting X = cZ into
X^2 = YZ gives Z(c^2 Z + Y) = 0, i.e. the two points (c, c^2, 1) and (0:1:0)
(each vertical line passes through the conic's point at infinity (0:1:0));
N is not on them: exactly 2 points of H.

(4) The q^2 affine non-vertical lines Y + mX + bZ = 0 (m, b ∈ GF(q)): N is
not on them (the X-coefficient is nonzero at N), and their parabola points
solve t^2 + m t + b = 0; for m ≠ 0 substituting t = mu gives
φ(u) = u^2 + u = b/m^2, and φ is a homomorphism with kernel {0,1}, so each
value is taken 0 or exactly 2 times; for m = 0 this is family (1). So 0 or 2
points of H.

Families (1)–(4) are disjoint and total q + 1 + q + q^2 = q^2 + q + 1 lines.
So every line meets H in 0 or 2 points. If two pairs of points of H spanned
the same line, that line would meet H in >= 3 points — excluded; so all
C(q+2,2) secant lines are distinct. Finally fix h ∈ H: the q+1 lines through
h each carry a second point of H (no line meets H in exactly 1 point), and
the pairs (h, h') give q+1 distinct secant lines through h, hence exhaust all
q+1 lines through h: H has no tangent. ∎

## 2. Lemma B (external lines) — PROVEN

**Lemma B.** The lines of PG meeting H in 0 points ("external lines") are
exactly q(q−1)/2 in number; an explicit external line is
L_inf = Y + X + bZ = 0, i.e. (1:1:b), where b is any element of absolute
trace Tr(b) = 1 (such b exists since the absolute trace GF(q) → GF(2) is a
surjective GF(2)-linear functional; h >= 2 guarantees a nonzero kernel, and
Tr ≠ 0 means some b has Tr(b) = 1).

*Proof.* By Lemma A every line meets H in 0 or 2 points; the 2-point lines
are exactly the C(q+2,2) distinct secants. Counting lines:
q^2 + q + 1 − (q+2)(q+1)/2 = (2q^2 + 2q + 2 − q^2 − 3q − 2)/2 = q(q−1)/2
external lines. For the explicit one: the affine line y = x + b meets the
parabola y = t^2 where t^2 + t + b = 0, i.e. t^2 + t = b; the image of
φ(t) = t^2 + t is the trace-zero subspace, so Tr(b) = 1 means no solution.
It contains neither (0:1:0) (Y coefficient: 1 ≠ 0) nor N = (1:0:0)
(X + Y·0 + b·0 = 1 ≠ 0). Hence it meets H in 0 points. ∎

## 3. Lemma C (secants through a point) — PROVEN

**Lemma C.** Every point P of PG off H lies on exactly (q+2)/2 secants of H.

*Proof.* The q+2 lines through P each meet H in 0 or 2 points (Lemma A); the
incidences (P', P) with P' ∈ H are counted once per line through P and total
q + 2 (each point of H lies on exactly one line with P). So if s secants pass
through P, then 2s = q + 2, s = (q+2)/2. ∎

## 4. Theorem (hyperoval section) — PROVEN

**Theorem.** Let L_inf be any external line (Lemma B) and AG = PG \ L_inf the
affine plane it defines. Then S = H (entirely contained in AG, since L_inf is
external) is:

1. a cap of size q + 2 in AG(2,q);
2. complete: every point of AG off S lies on an AG secant of S;
3. all-directions: S determines all q + 1 directions of AG;
4. uniform: every direction carries exactly (q+2)/2 secants of S.

*Proof.* (1) is Lemma A restricted to AG (S has no three collinear points in
PG, hence none in AG; |S| = q+2).

(2) Let P ∈ AG, P ∉ S. By Lemma C, P lies on (q+2)/2 secants of H. None of
them is L_inf: L_inf meets H in 0 points and is not a secant at all. So all
(q+2)/2 >= 3 secants through P are lines of AG, and each is a secant of S
through P: P is attacked. Since "addable ⟺ unattacked" (a point can be added
to a cap iff it lies on no secant), no point of AG \ S is addable: S is a
complete cap. ∎ (completeness only needed >= 1 secant; the count is exact.)

(3)+(4) Fix a direction d, a point of L_inf. The lines of direction d are
the q lines through d other than L_inf; they partition the q^2 points of AG.
All q + 2 points of S lie on them (S ∩ L_inf = ∅). Since q + 2 > q, some line
of direction d contains >= 2 points of S (pigeonhole): d is determined.
Moreover each line of direction d meets S in 0 or 2 points (Lemma A), so the
number of secants of direction d equals the number of S-points counted with
multiplicity 1/2: (q+2)/2 secants, exactly. ∎

## 5. Corollary — PROVEN

**Corollary.** For every q = 2^h, h >= 2: AG(2,q) has a complete cap of size
q + 2 covering all q+1 directions. Hence k_all(q) <= q+2 and
min-complete-cap(q) <= q+2. This resolves open problem 4 of the K1418
direction-coverage study (PROOF.md §6 there) affirmatively, for all even q.

*Remark (not a claim).* For small q this is far from sharp (k_all(4)=6=q+2
exactly, k_all(8)=6 < 10, k_all(16)=9 < 18); the value of the corollary is
universality. For q >= 64 published verified witnesses are much smaller than
q+2 (e.g. 24 at q=64, 38 at q=128), but those are witnesses, not
constructions with a proof of all-direction coverage at every even q.

*Remark.* The theorem also gives, for every even q, a complete cap of size
q+2 with the extremal secant-uniformity (q+2)/2 per direction — a candidate
"most regular" complete cap family, cf. the parabola (size q, D = q−1, with
C(q,2)/(q−1) = q/2 secants per nonzero-slope direction, the same
uniformity (q+2)/2 = q/2 + 1 up to the two extra points).

## 6. Consistency with published censuses (no new claims)

- K1418 exhaustive AG(2,4)/AG(2,8) censuses: all complete caps of size q+2
  are all-direction there (q=4: 48 complete 6-caps, D=5; q=8: 12,544 complete
  10-caps, D=9), consistent with (and predicted by) the theorem.
- K1409 published odd complete caps (AG(2,16): 9,11,13; AG(2,32): 15,17,19):
  independent topic, no conflict; note the theorem's caps have even size
  q+2, and the q=16,32 hyperoval-section caps (18, 34) sit above the known
  odd/even complete-cap size spectrum there.

## 7. Machine verification

- `scripts/verify_hyperoval.py` — independent log/exp-table GF(2^e)
  implementation (K1418 verify_independent.py design, same moduli): PG-level
  checks of H0 (all secants distinct, each meeting H in exactly 2 points),
  H1 (external-line count arithmetic; explicit L_inf verified external and
  non-secant), H2 (every PG point off H on exactly (q+2)/2 secants, by full
  incidence accumulation), H3 (direction census: all q+1 directions, exactly
  (q+2)/2 secants each; completeness). e = 2..7. ALL: PASS.
- `scripts/gen_witness.py` — explicit collineation (matrix rows (1,0,0),
  (0,1,0),(1,1,b)) carrying the L_inf-chart to standard AG coordinates;
  emits `out/hyperoval_section_witnesses.json` (ids i = y*Q + x, the gfcap
  convention).
- `scripts/verify_ag_independent.py` — second, fully independent AG-level
  implementation: digit-wise GF(2)[t]/(mod) polynomial arithmetic (no
  log/exp), brute cap check over all point triples, full line-marking
  completeness, direction census. e = 2..7. ALL: PASS.
- Third implementation cross-check: the published, calibrated K1414 tool
  `gfcap census` (C source copied verbatim to `third_party/gfcap.c`, with a
  two-line cast adaptation in `third_party/gfcap.cc` for C++ compilation):
  cap=yes complete=yes all_dirs=yes for e = 2..6. **Disclosed limitation:
  gfcap census buffers k <= 96 points, so e=7 (k=130) cannot be run through
  it**; q=128 is covered by the two independent Python implementations.
- All outputs deterministic; `scripts/fresh_run.sh` regenerates them and
  byte-compares against the published MANIFEST-sha256.txt.
