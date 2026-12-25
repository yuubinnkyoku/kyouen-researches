# Fixed-$Y_0$ extension at $q=7$: new attack directions

Read-only assessment, based on the files listed. No computation was run for this
answer. I lean **against** existence of a disjoint mate $Z$ (roughly 65:35):
the $q=5$ calibration is non-extendable, no pair-type construction is known
on this side for prime $q$, and the local-search/SAT near-misses are exactly
what a dense UNSAT landscape produces. The strongest single audit finding is
that the provisional frame enumeration does **not** cover the $PGL$ orbit
(see Proposal 4).

Notation: $A_p$ is the $400\times300$ point–free-line incidence matrix,
${\rm rank}=225$, $\ker$ dimension $75$ over $\mathbf Q$ and over
$\mathbf F_2$ [recorded]. A solution is $x=\frac13\mathbf 1+v$,
$v\in\ker A_p$, $v_i\in\{-\frac13,\frac23\}$.

---

## Ranked proposals

### 1. Search for *any* disjoint pair, and split *non-Singer* hemisystems

**Core idea.** Replace the fixed-$Y_0$ problem by the unfixed pair problem:
variables $a_L,b_L\in\{0,1\}$, $L$ ranging over all 400 isotropic lines,
$a_L+b_L\le1$, and for every point $p$
$\sum_{L\ni p}a_L=\sum_{L\ni p}b_L=2$.
The union $A\cup B$ is a 4-cover (hemisystem) split into two 2-covers.
Companion: for a hemisystem $H$ found by the unfixed line-$m{=}4$ search
(with random objectives/seeds for diversity), search for a split
$H=A\sqcup B$ with exactly 2 of the 4 $H$-lines through each point in $A$.

**Why new.** Every recorded $m{=}4$ attempt fixes a generic $Y_0$ first.
Fixing a *symmetric* configuration is easy for SAT (unfixed line $m{=}2$:
18 s / 73k conflicts; unfixed point $m{=}4$: 3 s), fixing a random
$Y_0$ apparently destroys that (seed-2 generation alone took 980 s).
Symmetry breaking here is legitimate and large: $PSp(4,7)$ is transitive
on lines (verified in repo), so fix $a_{L_0}=1$ for one line $L_0$;
by Witt transitivity on flags $(p,L_0,L_1)$, $p\in L_0\cap L_1$ — to be
verified by an explicit orbit computation — also fix a second $A$-line
$L_1$ through a chosen $p_0\in L_0$. Encoding is small: 800 variables,
each point row is exactly-2-of-8 for $a$ and for $b$ (56 3-clauses +
8 7-clauses per row-label in CNF, or plain sums in CP-SAT).

**Exact computation / decisive outcomes.**
- CaDiCaL195 and CP-SAT (8 workers), 600 s each afterwards symmetry fixing.
- **SAT** $\Rightarrow$ explicit pair $(A,B)$, independently audited.
  If $A$ or $B$ equals $Y_0$ (overlap 100) — solved immediately.
  Otherwise compute $|A\cap Y_0|$, ${\rm Stab}(A)$ (Proposal 4 machinery),
  and the derived-graph spectrum of $A$ vs $Y_0$.
- **UNSAT with verified DRAT** $\Rightarrow$ *no pair exists at all*, hence
  decisively **no $Z$ for the fixed $Y_0$**. This is the only formulation
  whose UNSAT settles the fixed problem in the strong direction.
- Split-UNSAT (fast, say $<60$ s each) for $\ge20$ diverse hemisystems
  $\Rightarrow$ strong evidence hemisystems are indecomposable
  (not a proof for $Y_0$).

**Pilot (cheap calibration first).** Same encoding at $q=5$ (156 lines)
and $q=3$: minutes. If $q=5$ pair-UNSAT is fast (as fixed extension was,
475 conflicts) while $q=7$ times out, we learn the obstruction is
prime-$q$ global, not local. Do **not** redo the Singer split (teammate's
task); exploit it as follows.

**Singer-split exploitation (either outcome).**
- *Invariant* split is already impossible: K1708 census (line side)
  $m{=}2$ count $0$, $m{=}4$ count $12$ per class [VERIFIED IN REPO].
  So any split found must be non-invariant; if an "invariant split" is
  reported, suspect a transpose bug (400 points = 400 lines at $q=7$).
- *Split found* $(A,B)$ inside a Singer hemisystem: test all conjugates
  of $A$ under the Singer normaliser (order $\sim$100) against $Y_0$
  instantly; compute ${\rm Stab}(A)$ exactly; if $|{\rm Stab}(A)|\ge25$,
  the $PGSp$-orbit of $A$ has $\le 276{,}595{,}200/25\approx1.1\times10^7$
  images — exhaustively testable for disjointness from $Y_0$ (Proposal 4).
- *No split (UNSAT all 12)*: Singer hemisystems are indecomposable.
  Do not orbit them further; treat as evidence for the unfixed-pair
  UNSAT route and for SA2/lattice UNSAT attempts below.

**Cost / failure signal.** Pilot $\approx$10–20 min wall. Failure =
both engines time out and point-cube subcases (15 choices for the second
$B$-line pair through $p_0$) show no collapse — then unfixed pair is as
hard as fixed, and effort moves to Proposals 2–3.

### 2. Kernel-lattice coset enumeration (target norm 600)

**Core idea.** Let $z=3x-\mathbf1\in\ker_{\mathbf Z}A_p$ for a putative
solution. Then $z_i\equiv2\pmod3$ for all $i$, $\sum z_i=0$, and
$\|z\|^2=200\cdot1+100\cdot4=600$. Conversely this forces $z_i\in\{-1,2\}$:
for $t\equiv2\pmod3$, $t^2-(t+2)=(t-2)(t+1)\ge0$ with equality only at
$t=-1,2$; summing gives $\|z\|^2\ge\sum(z_i+2)=600$, equality iff
$z_i\in\{-1,2\}\ \forall i$. Hence:
> $Z$ exists $\iff$ the coset $\{z\in\ker_{\mathbf Z}A_p:z\equiv2\mathbf1\ (3)\}$
> contains a vector of norm$^2=600$ (its minimum possible norm).

This is a closest-vector problem in dimension 75 for the sublattice
$M=\{w\in\ker_{\mathbf Z}A_p:w\equiv0\ (3)\}$ (index $3^{75}$ in
$\ker_{\mathbf Z}A_p$). Eigenvalue estimates from the recorded spectrum
of $A_p^{T}A_p$ put $\det(\ker)^{1/75}$ in the tens and
$\det(M)^{1/75}\approx3\times$ that — Gaussian-heuristic shortest vectors
$\gg24.5=\sqrt{600}$. So a solution, if it exists, is an *exceptionally*
short coset vector, and enumeration to radius $\sqrt{600}$ may prune hard.

**Why new.** The ledger tried an SYMpy-style HNF kernel basis (entries
blowing up) plus float LLL. It did not: (a) use PARI/GP `Matkerint`
(or Sage/flint right kernel) for a saturated basis, (b) formulate the
$5$-mod-3 coset / norm-600 problem, (c) BKZ-reduce and enumerate with
pruning by radius.

**Exact computation.**
1. Export $A_p$ ($400\times300$, 0/1) to PARI/GP; compute integer kernel
   basis (75 vectors in $\mathbf Z^{300}$). Pilot gate: does this finish
   in $<10$ min with manageable entries?
2. Basis of $M$: reduce the kernel basis mod 3, take the mod-3 nullspace
   combinations giving $w\equiv0$, lift to integer basis of $M$; also one
   particular $z_0\in\ker_{\mathbf Z}A_p$, $z_0\equiv2\mathbf1\ (3)$
   ($A_p(2\mathbf1)\equiv0\ (3)$ since rows have weight 6).
3. LLL then BKZ-30/40 (`fpylll`, on the Gram matrix with high precision);
   report Hermite factor and Gram–Schmidt lengths.
4. Fincke–Pohst/Schnorr–Euchner enumeration of the coset $z_0+M$ to
   squared radius 600, node-capped pilot at $10^6$ nodes.
   - Vector found $\Rightarrow$ $Z=\{i:z_i=2\}$, audited directly. **Solved.**
   - Enumeration completes with none $\Rightarrow$ **no $Z$** (subject to
     exact-arithmetic verification of the enumeration; re-run with exact
     Gram–Schmidt rationals on the reduced basis if the tree is small).

**Cost / failure signal.** Basis+ BKZ pilot $\approx$30 min. Kill signal:
BKZ cannot get Gram–Schmidt lengths near $\det(M)^{1/75}$, or enumeration
node count explodes past $10^8$ — then 75-dimensional CVP is the same
exponential wall in lattice form; abandon. Honest risk: the whole
proposal stands or falls on step 1–3 quality, which is unknown.

### 3. Level-2 Sherali–Adams (LP pilot, then SDP / restricted level 3)

**Core idea.** Variables $x_i$ ($i$=300 free lines) and $X_{ij}=x_ix_j$.
For each point row $S_p$ ($|S_p|=6$) and each $i\in S_p$, the product of
$x_i$ with the row equation $\sum_{j\in S_p}x_j=2$ gives
$\sum_{j\in S_p,j\ne i}X_{ij}=x_i$ (with $X_{ii}:=x_i$); summing yields
$\sum_{i<j\in S_p}X_{ij}=1$. Add $X_{ii}=x_i$ and McCormick bounds
$\max(0,x_i+x_j-1)\le X_{ij}\le\min(x_i,x_j)$. Do the same for plane rows.

**Why new / why it can work where LP failed.** Level-1 LP is feasible
with 224 fractional variables, and K1696 proves any relaxation containing
the uniform point $x=\frac13\mathbf1$ is blind. Level 2 *excludes* it:
$x_i=\frac13$, $X_{ij}=\frac19$ gives $\sum_{j\ne i}X_{ij}=\frac59\ne\frac13$.
The ledger tried level-1 LP, mod-3/mod-4 row relaxations, and the single
spectral quadratic $x^T\!A_p^TA_px=1600$ — not the systematic degree-2
products. (Caveat: K1696 cites degree-2 SDP blindness for the *point-side*
problem in a separate item; that does not transfer automatically to this
fixed-$Y_0$ restriction, which has no symmetry. Testable, not assumed.)

**Exact computation.** SA2-LP: $300+44{,}850$ variables, $\approx$800 row
equations $+$ 2,400 per-index equations $+$ bounds; sparse; HiGHS via
`scipy.optimize.linprog`. Pilot goal: feasible or not, in $<2$ min.
- **Infeasible** $\Rightarrow$ extract the Farkas dual ray, rationalise
  (exact solve on its support with `fractions`), verify exactly.
  **Decisive UNSAT certificate.**
- Feasible $\Rightarrow$ SDP lift $M=\begin{pmatrix}1&x^T\\x&\tilde X\end{pmatrix}\succeq0$
  (Clarabel/SCS through cvxpy; heuristic evidence only unless the dual
  SOS certificate is rationalised), or restricted level 3 using only
  row-local triples: for $i\in S_p$,
  $\sum_{j<k\in S_p\setminus i}X_{ijk}=1-x_i$
  (from exactly-2 in the row), $\approx$8,000 triple variables — still LP.
- Feasible throughout $\Rightarrow$ use SA2 solutions for branching
  (branch on the most fractional $x_i$ in the SA2 optimum — a
  branch-and-cut strictly stronger than CP-SAT's level-1 LP).

**Failure signal.** SA2 (and row-local SA3) feasible with $x$ still
$\approx\frac13$ on most coordinates: level-2/3 blind, pseudo-moment
exists; stop relaxation route.

### 4. Corrected $PGL$-orbit enumeration + exact stabiliser of $Y_0$ (audit first)

**The flaw in `frame_min_overlap2.c` (provisional, unaudited).**
The code enumerates projective frames $Q$ (`cand=7,683,200`) and tests
*one* lift $M_{\rm can}=QP^{-1}$ per frame, using the canonical
representatives in `frame_data.txt`. But a $PGL$ element sending the
projective frame $P$ to $Q$ is determined only up to the diagonal torus
${\rm diag}(\lambda_1,\dots,\lambda_4)$, $216$ projective choices.
Checks that make this concrete:
- $|PGSp(4,7)|=276{,}595{,}200$. A similitude stabiliser of an ordered
  projective frame is the diagonal similitude group:
  $\lambda_1\lambda_4=\lambda_2\lambda_3=\mu$, $6^3/6=36$ elements
  (assuming the two diagonal Gram entries $B(p_1,p_4),B(p_2,p_3)$ of $P$
  are both nonzero). Orbit size $=276{,}595{,}200/36=7{,}683{,}200$ —
  *exactly* `cand`. So the projective frames are plausibly complete.
- For a random frame, the canonical lift is a similitude only when the
  normalised Gram ratio accidentally matches: probability $\approx1/6$.
  Observed `mappedok/cand` $=1{,}413{,}160/7{,}683{,}200\approx0.184$.
- Hence the program tested $\approx1.41$M of the $276$M similitude lifts
  ($\approx0.5\%$), and 1 of 216 $PGL$ lifts per frame. **The claimed
  $PGL$-orbit minimum overlap 3 is not established.**

**Corrected algorithm.** First compute $B(p_1,p_4),B(p_2,p_3)$ for the
code's $P$ (one line). If both are nonzero, a clean lemma applies:
for a $Y_0$-line $\ell$ with Plücker coordinates in the $P$-basis,
isotropy gives $B^{P}_{14}p_{14}(\ell)+B^{P}_{23}p_{23}(\ell)=0$ for all
$\ell\in Y_0$; under a lift $\lambda$ to $Q$ the condition is
$g_{14}\lambda_1\lambda_4p_{14}+g_{23}\lambda_2\lambda_3p_{23}=0$.
Picking one $\ell$ with $(p_{14},p_{23})\ne(0,0)$ (verify by computation)
forces $\lambda_1\lambda_4g_{14}/\lambda_2\lambda_3g_{23}
=B^P_{14}/B^P_{23}$ — i.e. **every $PGL$ lift mapping $Y_0$ to isotropic
lines is automatically a similitude**. Then per frame only the 36
similitude lifts need testing, with early exit at the first image line
landing in $Y_0$ (expected $\approx$4 lines checked per lift: $0.75^k$
survival). Total $276$M lifts $\times$ $\approx$8 point-maps — feasible
only in optimised C/OpenMP (tens of minutes), not Python.
Byproduct: exact ${\rm Stab}(Y_0)$ by restricting to $Y_0$-frames
($\le100\cdot56\cdot7\approx39$k frames $\times36$ lifts, trivial) —
the ledger's "1,000 random elements, 0 fix $Y_0$" only bounds
$|{\rm Stab}|\lesssim10^5$.

**Honest expected value.** For a random similitude, overlap with $Y_0$
has mean 25 and roughly Poisson tail; $P(\text{overlap }0)\approx
\prod_{i=0}^{99}\frac{300-i}{400-i}\approx e^{-28}\approx10^{-12}$;
expected disjoint images among $2.76\times10^8$ lifts $\approx10^{-3}$.
Full enumeration will almost certainly give minimum 1–3, no zero:
it decisively closes only the *orbit subcase* and corrects the record.
**Pilot (<2 min):** take 20 random similitudes $M_0$ (product of
transvections, as in the 34k search), compute $Q_0=M_0(P)$ and
$M_{\rm can}$; confirm $M_0$ is missed. Also compute ${\rm Stab}(Y_0)$.

### 5. Structured subcases: odd-order invariance and the flock bridge (gated)

**Odd-order invariant $Z$.** The random cyclic search (300 elements)
is structurally doomed: an invariant $Z$ is a union of $g$-cycles inside
the free lines; for order $\ge10$ a typical cycle lies in the free set
with probability $\approx0.75^{|{\rm cycle}|}$, giving $\ll100$ candidate
lines — most trials fail by counting before CP-SAT starts
(`best_num_candidate_cycles=1` confirms). Two ordered steps:
1. *Derive the $Q(4,7)$-side involution parity* (paper exercise, not in
   repo): for $\sigma\in PGO(5,7)$, eigenspace types $(1,4)$ and $(2,3)$
   in $\mathbf F_7^5$; determine which $m$ admit an involution-invariant
   $m$-ovoid of $Q(4,7)$. If $m=2$ is excluded in both types, then
   ${\rm Stab}(Z)$ has odd order and *all even-order invariance is dead*
   (this is a testable claim — the $W(3,q)$ proof in K1714 does not
   dualise verbatim because orthogonal involutions have types $(1,4),(2,3)$).
2. Exhaustively test all involutions (1,225 projective, as a *check* of
   step 1) and random-then-exhaustive elements of orders 3,5,7,9
   (order 25 is already excluded: Singer census $m{=}2$ count 0 on this
   side), each filtered by: candidate-cycle lines $\ge100$, per-point
   coverage $\ge2$ achievable, $100\bmod\gcd(\text{cycle sizes})$
   compatibility — before any CP-SAT call.

**Flock bridge — literature-gated, likely dead.** Testable claim
[MEMORY, UNVERIFIED]: "every hemisystem of $Q(4,7)$ arises from a flock
via BLT Thm 6.1 regulus switching." The repo report already records
*no classification of hemisystems of $Q(4,q)$ exists* (absence claim,
medium confidence) [VERIFIED IN REPO, as an absence claim]. So: spend
at most half a day checking BLT 2009 Thm 6.1's converse and the
Bamberg–Law–Penttila tight-set papers. *Only if* a classification with
$q=7$ scope is found: enumerate symplectic Desarguesian spreads of
$W(3,7)$ (regular spreads; $\approx|PGSp|/96\approx2.9$M by conjugacy,
stabiliser order to be computed exactly), and per flock test
switch-feasibility for $Y_0$ (25 opposite regulus pairs; $Y_0$ contained
in a switch choice iff the forced choices are consistent — most flocks
die on the first pairs). Pilot: 1,000 random conjugates of the standard
spread, measure survival rate per pair. Failure signal at step 0
(claim false/unknown): drop the direction at zero computational cost.

---

## Structural reformulations worth exploiting (concrete)

1. **Derived graph $H$ / matchings.** $H$: vertices = 100 $Y_0$-lines,
   edges = 400 points, 8-regular, triangle-free, nonbipartite.
   A free line $F$ meets 8 points whose $H$-edges are pairwise disjoint
   (two points of $F$ sharing a $Y_0$-line would force $F$ to be that
   line): $F\leftrightarrow$ matching of size 8 in $H$.
   $Z\leftrightarrow$ 100 such matchings covering every $H$-edge exactly
   twice (a 2-fold matching cover; equivalently an edge-colouring of $2H$
   whose colour classes lie in the 300-element matching family).
   This is the cleanest graph form for trade moves: symmetric difference
   of two matchings is a union of even cycles in $H$.
2. **Cross graph $Y_0$–$Z$.** Hypothetical bipartite graph, 16-regular
   on $100+100$ vertices, 1,600 edges ($y\sim z$ iff they intersect).
   The 400 points partition its edges into 400 $C_4$s
   $\{y_1,y_2\}\times\{z_1,z_2\}$ (the two $Y_0$- and two $Z$-lines at a
   point), each cross-edge in exactly one $C_4$.
3. **$K_6$ decomposition.** In the 300-vertex free-line intersection
   graph $\Delta$ (40-regular), each point gives a $K_6$ (its 6 free
   lines); 400 $K_6$s, each vertex in 8, each edge in exactly 1.
   $Z$ = a 100-set meeting every $K_6$ in exactly 2 vertices.
   Moreover $A_p^TA_p = 8I + A_\Delta$, so with $v=z-\frac13\mathbf1$:
   $A_\Delta v=-8v$ — $Z$ exists iff the $(-8)$-eigenspace of $\Delta$
   (dimension 75) contains a $\{-1/3,2/3\}$-vector. This is the spectral
   face of Proposal 2.
4. **Tight-set arithmetic (no obstruction, but a check).** In the $Q(4,7)$
   dictionary $Y_0^*,Z^*$ are disjoint 2-ovoids, $H^*=Y_0^*\cup Z^*$ a
   hemisystem ($|H^*|=200$, each line meets it in 4). Collinear pairs:
   ${\rm Beg}_H=2400$, inside $Y_0^*$: 400, inside $Z^*$: 400, cross: 1600
   (matches the cross graph). All consistent — the 3-class association
   scheme of $Q(4,7)$ gives no further obstruction; anything stronger
   must use $Y_0$-specific structure (e.g. $H$-spectrum, 4-cycle counts —
   cheap to compute, worth comparing against any $A$ from Proposal 1).

---

## Literature / short-answer check

- **Hemisystems of $Q(4,q)$ exist for all odd $q$; no congruence iff.**
  Cossidente–Penttila (via BLT §3) and Lansdown–Niemeyer Thm 1.1
  ($2^n$ hemisystems admitting $\Omega_3(q)\cong PSL_2(q)$).
  [VERIFIED IN REPO — LN full text read; CP via BLT summary.]
  At $q=7$ the hemisystem value is $m=4$, **not** 3.
- **BLT Table 1 is $m$-ovoids of $Q(4,q)$**: $q=7$ known $\{1,3,4,5,7\}$,
  unknown $\{2,6\}$ (2009); the repo's explicit 2-cover fills $m=2,6$
  computationally (K1717). [VERIFIED IN REPO.]
- **BLT Thm 5.1/Cor 5.2: $W(3,q)$ points partition into 2-ovoids**
  (hence even $m$ on the *point* side of $W$). [VERIFIED IN REPO.]
  Dual statement is about *lines of $Q$*, not points of $Q$; I know of
  **no theorem that every 2-ovoid of $Q(4,q)$ extends**, and no
  partition of $Q(4,q)$ points into 2-ovoids.
  [MEMORY, UNVERIFIED — testable by reading BLT Thm 5.1's exact scope.]
- **CCEM 2008**: exponentially many $(q{+}1)/2$-ovoids of $W_3(q)$
  (point side). [VERIFIED IN REPO — abstract only.]
- **FMX 2016**: explicit $(q{-}1)/2$-ovoid of $Q(4,q)$ for $q\equiv3\ (4)$;
  at $q=7$, $m=3$, recipe $a=1,d=3$ in the repo report (150 points).
  This is a 3-cover of $W(3,7)$ lines, **not** a hemisystem and not
  directly a mate for $Y_0$. [VERIFIED IN REPO.]
- **Ball–Govaerts–Storme**: $q$ prime $\Rightarrow$ ovoids of $Q(4,q)$
  are elliptic quadrics; spreads of $W_3(p)$ are regular; hence (repo's
  deduction, flagged as such) no two disjoint spreads for prime $q$.
  [VERIFIED IN REPO.] The pattern "prime $q$ $\Rightarrow$ no disjoint
  pair" for $m=2$ is [SPECULATION] — testable at $q=5$ by Proposal 1's
  calibration pilot.
- **Classification of hemisystems of $Q(4,q)$**: none found in repo
  literature search. [VERIFIED IN REPO as absence claim, medium confidence.]
  Hence no short literature answer to the fixed-$Y_0$ question is known
  to me; anyone claiming one must produce the theorem statement.

---

## Self-critique: where the record can be misread

1. **Timeouts are not evidence.** The same encodings time out on
   *known-SAT* instances (line $m{=}3$ at $q=7$: 900 s timeout, yet a
   3-cover exists by FMX/BLT). All $m{=}4$ fixed-$Y_0$ timeouts, LP/mod-$p$
   feasibility (explained by K1696's uniform-point theorem), and
   local-search residuals (best L1 96 vs $\approx$480 random) are
   consistent with both SAT and UNSAT.
2. **Frame enumeration coverage is broken** (Proposal 4): canonical
   lifts only, $\approx0.5\%$ of similitude lifts tested. The
   "minimum overlap 3, no disjoint $PGL$ image" claim must be withdrawn
   pending the corrected enumeration. The 34,000 random $PSp$ images
   (min overlap 7) are correctly sampled but purely statistical.
3. **$PSp$ vs $PGL$ scope.** Random searches sampled $PSp$; the frame
   program aimed at $PGL$. Proposal 4's lemma (to verify) would show
   the two orbits' isotropic images coincide — but that is a theorem
   to prove/check, not an assumption.
4. **Singer split.** An *invariant* split into two 2-covers is already
   refuted by the census ($m{=}2$: 0). Framing the teammate's test as
   invariant-split vs irreducible conflates two different questions;
   only non-invariant split is open.
5. **Cyclic search.** Most random orders tried are counting-doomed
   (candidate cycles $\ll100$ lines); even orders may be parity-dead
   pending the $Q$-side involution derivation. 300 random elements is
   not an exhaustive low-order search.
6. **$q=5$ calibration limits.** At $q=5$ everything is tiny
   (475 conflicts UNSAT); it does not imply $q=7$ UNSAT proofs are
   short, nor that the single tested $q=5$ 2-cover represents all.
7. **Side conflation.** This problem is line-side $m{=}4$ with fixed
   $Y_0$; it is not Q9.1 (point-side $m{=}3$, open, different solver
   history). BLT's partition theorem and CCEM's exponential family are
   point-side/$W$ statements; they must not be quoted as evidence here.

**Most informative cheap experiments, in order:** (i) the 20-random-
similitude frame-miss test (minutes; corrects the record);
(ii) $q=5$ unfixed-pair calibration (minutes);
(iii) SA2-LP pilot ($<2$ min once coded);
(iv) exact ${\rm Stab}(Y_0)$ via $Y_0$-frames (minutes).

---

## Recommendation

**Run Proposal 1 first: the unfixed disjoint-pair search with symmetry
fixing ($a_{L_0}=a_{L_1}=1$), CaDiCaL + CP-SAT, 10-minute pilot each.**
Why this single direction: it is the only one whose *positive* outcome
immediately produces an extendable pair to analyse (stabiliser, orbit,
trades back toward $Y_0$), whose *negative* outcome (verified UNSAT)
decides the fixed-$Y_0$ problem in its strongest form (no pair at all),
and whose pilot cost is minutes against calibrations showing unfixed
$q=7$ searches succeeding in seconds-to-minutes when solutions exist.
SA2-LP (Proposal 3) should be coded as a $<2$-minute side pilot in the
same session, and the lattice-basis feasibility check (Proposal 2) is
the follow-up if both pilots are inconclusive — but allocate the queue
to the unfixed pair first.
