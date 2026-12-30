# Terminal parity with one pivotal site; saturation on intersecting rich carriers

Normal play. A move irreversibly adds one labeled point; all subsets of a legal position are legal. A maximal legal set is a facet. P/N means loss/win for the player to move. The reference solver enumerates tiny games; the certificate rules below do not need to enumerate all facets.

## 1. Pivotal parity shortcut

Let S be a position. Suppose every reachable terminal T satisfies
\[
 |T| \bmod 2 = b \mathbin{\mathrm{xor}} [z\in T].
\]
The certificate may also have no pivotal label (then remove the indicator). Crucially, this is a statement about *all* completions, not one simulated path.

Write p = b xor (|S| mod 2), the remaining-length parity if z never appears. When z is already chosen or cannot be added, every remaining path has the same parity p xor [z in S]; this is the exact SG value (backward induction, one parity for all children). Otherwise:

* p=0: play z. The child's remaining-length parity is (p xor 1) xor 1 = 0, hence this wins.
* p=1: taking z loses. Any other move keeping z live leads to p'=0 and a winning position for the opponent by the preceding case. An ordinary move killing z leads instead to uniform even remaining length, and wins. Thus the position is N iff an immediate killer exists.

Heredity makes a disabled label permanently unavailable. If an ordinary move and z are both individually legal, the former kills z iff the pair is forbidden in the current residual game (i.e. some current residual edge equals that pair, after shrinking by S). Therefore the killer test in a reduced clutter is just whether z has a neighbor in the current pair graph; not a game-tree expansion. For raw planar geometry with an already known legal-move list, checking candidate v amounts to testing z,v and two distinct occupied points, taking O(N |S|²) determinant tests in the brute implementation of this check (or use an index). Getting that list / recognizing a certificate is extra. With a live z this proposition gives P/N, not the full nimber. It applies also when the two terminal parities both occur. A passed certificate at root applies to all descendants.

### A polynomial, incomplete recognition test on a supplied residual clutter

Use a local subset of the exact maximality constraints from K8040. If u is isolated, x_u=1 in every facet. If every edge incident to u contains v, then x_u+x_v>=1 in every facet: a missing u would need a blocking edge, hence v would be present. Use either orientation for the pair. For any forbidden edge e in which every pair has such a certificate, at most one member of e can be absent. Safety forces at least one absent. Thus sum_{v in e} x_v=|e|-1. Take these equalities modulo 2. Look for all-ones or all-ones XOR unit_z in their row span by exact bit elimination; the same combination of right-hand sides supplies b. This does not require terminal enumeration. Rejecting means unknown, not mixed parity or a loss. The new decision step is for a nonconstant terminal parity with one marked coordinate; uniform-parity reasoning and the basic lower/upper equalities are not new.

## 2. Geometric source of the certificate

Input: a finite point set covered by m distinct known generalized circles C_i (circles or lines). A point can belong to several of them, with multiplicity d_x. A private point belongs to exactly one. The game forbids *every* geometric concyclic/collinear quartet, including on carriers outside this cover. No cap-only assumption. Every safe position S has s_i=|S intersect C_i|<=3.

Set t=m-1, and let
\[
 L(m)=3+2 {3t\choose 2}+2\bigl({3t\choose 3}-t\bigr).
\]
If every carrier has at least L(m) private board points, every maximal safe set has exactly three points on each carrier.

**Proof.** If s_i<=2, assign each selected point outside C_i to any one containing carrier j other than i. Each bin has size a_j<=3, total b<=3t. A new private point of C_i can be blocked only by a generalized circle through three existing points. A triple with >=2 already on C_i cannot forbid a new private point: either its carrier is C_i (impossible with s_i<=2), or it has used both possible intersections. A triple with exactly one on C_i forbids at most one extra C_i point, over at most 2 C(b,2) triples. An all-outside triple in one assigned bin lies on C_j, excluding no *private* C_i point. All remaining outside triples forbid at most two new points each. Their number is bounded by C(3t,3)-t: pad each bin to three formal slots and count triples not wholly within one bin. At most two private points are already occupied. The number of occupied or blocked private points is therefore at most L(m)-1. A private move exists, contradicting maximality. This argument doesn't assume disjoint carrier point sets.

For each terminal T, double count selected incidences:
\[
 |T|=3m-\sum_{x\in T}(d_x-1).
\]
Only *even*-multiplicity junctions affect terminal parity. With no such sites every SG is (3m-|S|) mod 2, even if terminal lengths differ. With one such site z the preceding exact P/N rule applies with b=3m mod 2. More locally, if all other even-multiplicity junctions are already chosen or individually illegal, xor their already-chosen indicators into b and apply the same rule. This is merely a sufficient rich-cover recognizer; no necessity or sharpness for m>=3 is claimed. Given the cover, checking membership/private counts is O(Nm) exact incidence tests (not a bound for finding an unprovided cover or for bit complexity). For m=2 the private threshold is nine; this is consistent with K0069's known strong solution of the unmarked parallel two-row board. The marked, intersecting case is different.

## 3. Infinite concrete families and independent audits

*Two tangent circles with a common board point.* Invert two rows (x,1),(x,2), x=0,...,n-1 in the unit circle about the origin, and adjoin its center (image of infinity). Multiplying all coordinates by the LCM of x²+y² gives integer sites. The origin is the sole joint (multiplicity two); each transformed row has n private sites. Generalized circles are preserved: substituting inversion into a circle/line equation interchanges constant and quadratic coefficients. At the center, a transformed equation holds exactly when the original was a line. For n>=9, geometric saturation certifies the no-z baseline b=0; from empty the first player wins by taking the center, leaving even remaining length. In fact every opening wins: after one private move z cannot be killed by the very next private move (no forbidden triple), and the one-defect rule applies. There are Omega(n^6) labeled legal subsets already: choose 3 x coordinates in the first third for row 1 and 3 in the last third for row 2. A mixed 2+2 quartet would require equal pair sums, impossible for these ranges (same x-center); 3+1 is impossible. This is a separation from enumerating safe subsets, not a lower bound on other exact decision methods. Unlike the two-capacity-only K0586/K0587 setup, many mixed circles actually forbid moves. No claim of a faster solver for an unrestricted square board.

At n=9 the verifier uses BigInt integer determinants on all four-subsets of the inverted geometry, checks every forbidden bit against the original geometry including the infinity/collinearity rule, and computes SG independently by direct labeled mex. There are 104 mixed private forbidden quartets among 524 total; all 13,142 safe positions satisfy the formula. The 19 openings all win; terminal sizes 5 and 6 both occur. The finite SG=1 at root comes from direct mex, not from a general SG assertion for a live pivot.

*Three carriers and a triple junction.* Invert three parallel rows with L(3)=69 private points each, adding the center. This single shared point has multiplicity 3: picking it decreases terminal size by two, not by one. All terminals have 7 or 9 points (both attainable by taking center first / by playing three points on one row first). Every SG is parity 9-|S|. The verifier also samples 60 full greedy plays with fixed seed using exact small preimage integer determinants, including the collinearity test at infinity; this is not all-subset enumeration.

*Small clutters and frozen fixture audit.* `verify.js` tests all 114 antichains of rank >=2 on four labels (including empty), and 600 seeded rank-2/3/4 small examples. It computes exact reachable nimbers by labeled mex. For every pivot and the constant case where a separate terminal-list oracle finds the parity property, it checks the P/N formula at **every** safe state. For every local recognition it checks the oracle equality as well. Geometric fixture identities are checked separately, not assumed from equality of counts.

Two frozen real-game residual lists are byte-for-byte copies from commit 915f0158a254a9d6bf29eb211ea75a889007cc36:
* fixed27.txt: research/experiments/packed-dispatch-20261230/output/cases.txt (Git blob c22c52e69517a1c8b216816c95f03649225de154).
* holdout36.txt: research/experiments/static-order-lazy-mask-20261230/holdout.txt (Git blob 001d46c2ea8c834a03210b175fb7dabce9206676).

For each root and its one-move residuals independently, discard dead labels / subsumed edges. The cheap local equations with the new target certify zero roots on **both** collections. At children, constants alone cover 32/323 and 75/426. One live pivot additionally covers 28/323 and 16/426 (all 44 truly mixed terminal parities). Oracle reach using complete terminal lists is 1 constant + 2 genuinely mixed one-mark roots in fixed27, and 3+7 in holdout36. Oracle reach is *not* an efficient recognizer. Counts on children are per labeled child, not claims of globally distinct games. Neither actual geometry of a rich-cover recognition on these roots nor any measured end-to-end speedup is asserted. The 11×11 empty-board outcome remains open here.

## Replay

`gate.js` is the stand-alone polynomial certificate generator/checker, with BigInt bitsets and no game search. Supply a reduced residual with individually playable labels; it returns null on non-recognition, or an explicit parity-equation combination plus a winning move when the pivot rule supplies one. For example, `echo '{"n":3,"edges":[[0,1],[1,2]]}' | node gate.js`. The separate test harness checks every produced certificate and witness move against the raw mex oracle at the root of each audited clutter and its separately audited fixture children; flipping the certificate's parity bit must be rejected.

Node.js 18+; standard library only. In this directory:
```sh
node verify.js > /tmp/phase50-replay.json
cmp audit.json /tmp/phase50-replay.json
sha256sum -c MANIFEST.sha256
```
The exponential raw mex/terminal tables are validation only, not part of the certified decision algorithm. Floating deltas and timings are not used as correctness evidence.
