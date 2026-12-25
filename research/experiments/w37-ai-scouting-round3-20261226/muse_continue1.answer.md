# Ranked constructive menu for W(3,7) / Q(4,7), q=7

Target side: line-side $m$-covers of $W(3,7)$ = point $m$-ovoids of $Q(4,7)$; $m=4$: 200 points, $m=2$: 100 points. I use only the stated frontier; literature not in the prompt is marked **unverified memory**.

## Derivable facts used below

- **(D1)** A $Y_0$-disjoint 2-cover $Z$ exists iff an $m4$-cover $S\supset Y_0$ exists: take $S=Y_0\cup Z$, resp. $S\setminus Y_0$. So (2) is exactly the divisor problem for $Y_0$.
- **(D2)** Such an $S$ cannot be invariant under any nontrivial $H\le \mathrm{Stab}(Y_0)$: otherwise $S\setminus Y_0$ would be an $H$-invariant disjoint 2-cover, contradicting K3293 (trivial stabilizer). It *may* be invariant under $H\not\le\mathrm{Stab}(Y_0)$; then the complement need not be $H$-invariant. This loophole is Pilot 1.
- **(D3)** Hypersurface sections of degree $\le3$ cannot give constant $4$: a cubic on a $Q$-line $\cong PG_1(7)$ with 4 zeros is identically zero on that line, for every line, forcing $S=Q$. Degree $4$ is the first possible algebraic ansatz.
- **(D4)** The LN pair reversed is impossible: for $B=\Omega_3(7)$, $A=\langle B,\tau\rangle$ orbits merge on $Q$-points and split on $Q$-lines (given), the exact opposite of reversed AB. Naive Klein/polarity dualisation of the LN point-side $W$ hemisystem gives planes in $PG_3(7)$, not $W$-lines: wrong type.
- **(D5)** No $Q^+(3,7)$ regulus trade: with $V=A\oplus B$ Lagrangian, $B\cong A$ via $\psi$, ruling 1 = graphs of $t\psi$ is Lagrangian iff $\langle a,\psi a'\rangle$ is symmetric; ruling 2 lines $A_0\oplus\psi(A_0)$ are Lagrangian iff $\langle a_0,\psi a_0\rangle=0$. A binary symmetric form over $\mathbf F_7$ cannot vanish on all 8 directions $a_0$. So the tempting $a=8$ grid trade does not exist.

## Pilot-worthy routes

### 1. Prime-order-symmetric $m4$ extension of $Y_0$ — PILOT-WORTHY #1
- **Mechanism:** Fix $h\in PGSp(4,7)$ of prime order, $h\notin\mathrm{Stab}(Y_0)$. Seek $h$-invariant $S$, $|S|=200$, $Ax_S=4\mathbf1$, $S\supset Y_0$. Then $S\setminus Y_0$ is the sought disjoint 2-cover, and $S$ is non-Singer (K3291 unsplittable, with that interpretation).
- **Why open:** K3293/K3294 kill invariant *2-covers*; by (D2) invariant *extensions* are a different, untested problem. Teammate's LN computation is untouched.
- **Pilot:** Reuse K3293's 14 prime-order class reps (orders 2,3,5,7). GAP/Sage permutation action on 400 $W$-lines; $h$-orbits (size $\le$ order). Binary orbit variables ($\approx$200 for involutions, $\approx$140 for order 3), 400 equations $Ax=4$, force $x_O=1$ if $O\cap Y_0\ne\varnothing$. Pre-filter: closure $C_h=\bigcup_{O\cap Y_0\ne\varnothing}O$ must have $|C_h|\le200$ and point-degrees $\le4$ (for involutions $C_h=Y_0\cup hY_0$, degrees $4-d_{Y_0\cap hY_0}$, deficit exactly the intersection profile). CP-SAT, 10 min/rep cap. **Pass:** SAT model, verified directly. **Fail:** UNSAT certificates for all reps.
- **Cost/weakness:** Minutes–1 hour total. Closure often $>200$ for order $\ge5$; involution case is the real shot. Success probability $\approx$5–15%. UNSAT is informative (no prime-symmetric extension), not a nonexistence proof.
- **Generalises:** any odd $q$, any seed 2-cover.

### 2. Volume-8 trade hunt, then switching — PILOT-WORTHY #2
- **Mechanism:** Find disjoint $T^+,T^-$, $|T^+|=|T^-|=8$, $A\mathbf1_{T^+}=A\mathbf1_{T^-}$ (first untested volume, K3296). Switch inside a Singer $m4$ ($T^+\subset S$, $T^-\cap S=\varnothing$) to get a new $m4$; optionally walk with objective $|S\cap Y_0|\to100$ (D1).
- **Why open:** $a\le7$ excluded, $a=8$ open; by (D5) any such trade is exotic, not a regulus.
- **Pilot:** Binary $p_i,n_i$, $p_i+n_i\le1$, $\sum p=\sum n=8$, $A(p-n)=0$. Symmetry-fix: $p_{\ell_0}=1$ ($\ell_0$ fixed, $PGSp$ transitive on lines); $\ell_1$ = representative of each $\mathrm{Stab}(\ell_0)$-orbit (intersecting vs skew types, GAP-computed); $\ell_2$ similarly under $\mathrm{Stab}(\ell_0,\ell_1)$. CP-SAT per case. If a trade appears: sample $g\in PGSp(4,7)$ by random words in generators applied to the 8 lines only, test $T^{+g}\subset S_{\rm Singer}$, $T^{-g}\cap S=\varnothing$ (bitsets; hit rate $\sim2^{-16}$/sample if the trade orbit is full, so $10^6$ samples $\approx$15 hits). Classify switched $S'$ vs the 12 Singer covers by nauty canonical form of the coloured point-line incidence graph. **Pass:** trade + switched $S'$ inequivalent to all 12. **Fail:** UNSAT in all fixed cases = proof no $a=8$ trade.
- **Cost/weakness:** GAP fixing minutes; ILP cases minutes–hours, some may return UNKNOWN (then fix $\ell_3$). $P(\text{trade exists})\approx$20%, conditional novelty $\approx$30%.
- **Generalises:** volume $q+1$ trades in $W(3,q)$.

### 3. Cyclotomic scan in the $\mathbf F_{49}$ model — PILOT-WORTHY #3
- **Mechanism:** Algebraic (degree-4-flavoured) family, plausibly the shape of Feng–Momihara–Xiang (**unverified memory** of that paper's method; side assignment also unverified). Model $Q(4,7)$ as $[u:v:w:z]$, $u\in\mathbf F_{49}=\mathbf F_7(\theta)$, $\theta^2=3$, $Q=N(u)+vw+z^2$ (Witt index 1, 400 points).
- **Pilot:** Scale-invariant data per point: $\gamma(u)=u^6\in\mu_8$ (well-defined under $\mathbf F_7^*$-scaling since $\lambda^6=1$; also try $u^{12},u^{24}$) and $\eta=N(u)/z^2\in\mathbf F_7\cup\{\infty\}$ (special classes for $u=0$). Scan all $A\subseteq\mu_8$ (256) $\times$ $B\subseteq\mathbf F_7\cup\{\infty\}$ (256) $=65\,536$ sets $S_{A,B}$, via the $9\times9$ class-count matrix (numpy, minutes). Keep $|S|=200$; test exactly on the 400 lines (8 points each). Variant: replace $u$ by $\alpha=u+\theta z$, $\eta'=N(\alpha)/w^2$. **Pass:** constant line-count 4, then nauty-classify vs Singer. **Fail:** no survivors kills this two-character ansatz only.
- **Weakness:** FMX may need $q\equiv1\bmod4$ or finer characters (chart-normalised $d\mid48$ is phase 2); $7\equiv3\bmod4$ may obstruct. $P\approx$5–10%, but cost is $\approx$1 hour and negative result is clean for the ansatz.
- **Generalises:** odd $q$ via $\mathbf F_{q^2}$, $d\mid2(q-1)$.

### 4. Lexleader CP-SAT for a $Y_0$-disjoint 2-cover — PILOT-WORTHY #4
- **Mechanism:** Direct search for $Z$: variables on the 300 lines outside $Y_0$, $Az=2\mathbf1$, plus lex-leader symmetry breaking under $\mathrm{Stab}(Y_0)$ (order 16, GAP generators as permutations).
- **Pilot:** Standard auxiliary-variable lex encoding per generator ($\approx$300 vars, 400 equations). CP-SAT, 8 workers, 4 h cap. **Pass:** SAT gives $Z$; UNSAT gives a nonexistence proof. UNKNOWN is inconclusive (K3296's unfixed run stayed UNKNOWN; lexleader is the only new ingredient).
- **Weakness:** 16-fold symmetry reduction may not suffice. $P(\text{decisive})\approx$15%. Generalises to any seed cover.

### 5. Section of the $d=3$ LN hemisystem to a tangent $Q(4,7)$ — SPECULATIVE
- **Mechanism:** LN also gives hemisystems of $Q(6,q)$ lines ($B=\Omega_3(q)$ on $W_3\perp U_4$). For $p\in Q(6,7)$, lines through $p$ are points of the tangent $Q(4,7)$; singular planes through $p$ are its lines. Restrict the hemisystem to lines through $p$.
- **Pilot (cheap, orbit trick):** Never enumerate the 980,400 lines of $Q(6,7)$. Membership of a line $\ell\ni p$ in an LN hemisystem depends only on its $A$-orbit ($\le336$ lines under $\langle B,\tau\rangle$) and a choice bit per orbit. Enumerate the 400 lines $\ni p$ and 400 planes $\ni p$ as subspaces of $\mathbf F_7^7$; compute each line's global $A$-orbit id and side by BFS with $B,\tau$ generators (reuse teammate's LN matrices, embedded block-diagonally). ILP/CP-SAT over choice bits: each plane count $=4$. Try reps of $A$-orbits on $Q(6,7)$-points. **Pass:** feasible bits $\Rightarrow$ 4-ovoid of tangent $Q(4,7)$. **Fail:** UNSAT = no LN hemisystem sections at $p$. Test at $q=3$ first (364 points, 3,640 lines) in minutes.
- **Weakness:** plane counts are probably forced unbalanced by orbit sizes. $P\approx$3–5%. The Cossidente–Pavese $PSL_2(q^2)$ $Q(6,q)$ variant is **unverified memory** in detail and its orbits are too large at $q=7$; only a $q=3$ test is realistic.

### 6. Reversed AB with a genuinely new pair — SPECULATIVE
- **Mechanism:** Search pairs $(A',B')$, $B'\triangleleft A'$ index 2, with $A',B'$ same orbits on $Q$-**lines** but split orbits on $Q$-**points**; AB then yields a $B'$-invariant 4-ovoid automatically (each line stabiliser meets the odd coset, so exactly half of its 8 points are chosen).
- **Pilot:** In GAP, for $A'$ = stabiliser of an anisotropic point ($\cong O^-_4(7)$-type), $2{+}2{+}1$ decomposition stabiliser, and hyperbolic-point (Levi $GL_1\times O_3$) stabiliser in $GO_5(7)$: for each index-2 character (spinor/determinant), $B'=\ker\chi$; compute orbit partitions on 400 points/400 lines and test the merge/split criterion exactly. LN's pair is excluded by (D4).
- **Weakness:** Any success is a $B'$-invariant cover, so $B'$ may already be in tested orbital lists — novelty cannot be certified from the frontier. $P\approx$2–3%, cost half a day.

### 7. Q9.1 as trade support (not as invariance group) — SPECULATIVE
- **Mechanism:** Whatever subconfiguration Q9.1 denotes in previous files, use it as the *support* of a trade (Pilot 2 restricted to its lines), rather than as a symmetry group. **Pilot:** extract its line set $L$ from the repo, ILP for $T^\pm\subseteq L$, $|T^\pm|=8$ or $16$, $A\mathbf1_{T^+}=A\mathbf1_{T^-}$, then switch in Singer/$Y_0$. **Pass/fail** as in Pilot 2. **Verdict:** invariant-Q9.1 route is **KILL** (already done, per frontier); support route is speculative pending the actual embedding data.

## Explicit kills

- **LN dualisation / same-pair reversed AB:** type mismatch and opposite splitting (D4). **KILL.**
- **Regulus $Q^+(3,7)$ trade, quadric/cubic sections:** (D5), (D3). **KILL.**
- **Union of 4 disjoint classical ovoids:** classical ovoids are non-tangent hyperplane sections; two meet in a plane section ($\ge1$ point, generically a conic), never disjoint. Non-classical ovoids of $Q(4,7)$: I recall a classification theorem making all ovoids elliptic quadrics — **unverified memory**; unless a non-classical ovoid is exhibited, **KILL**.
- **Singer images containing $Y_0$, splitting Singer covers, any prime-order-invariant disjoint 2-cover, LN-$B$ orbital ILP:** closed by K3291/K3293 or being done by a teammate. **KILL.**
- **Unfixed global search / annealing / "more compute":** K3296 UNKNOWN, K3292 excludes repair within 40 edits of the best seed. **KILL** as a standalone route.
- **Bent-function/SRG recipes without coordinates:** not implementable; their concrete content is already Pilot 3. **KILL** in slogan form.

## Top 3, first steps

1. **Pilot 1 (extension ILP):** `gap` — build $PGSp(4,7)$ action on 400 lines, load K3293 prime-order reps, print $|C_h|$ and degree defects; then CP-SAT per surviving rep.
2. **Pilot 2 ($a=8$ trade):** GAP `Stabilizer` orbit lists for $\ell_0,\ell_1$; CP-SAT model $\sum p=\sum n=8$, $A(p-n)=0$ per fixed case.
3. **Pilot 3 (cyclotomic):** 30-line numpy script: enumerate 400 points of $N(u)+vw+z^2=0$ over $\mathbf F_{49}$, class-count matrix, filter $|S|=200$, exact line test.

## What failure teaches

Pilot 1 UNSAT $\Rightarrow$ no prime-symmetric $m4$ extension: a disjoint cover, if any, is fully asymmetric over $Y_0$. Pilot 2 UNSAT $\Rightarrow$ minimum trade volume $\ge9$ (likely 16), so Singer covers are isolated under small switches. Pilot 3 empty $\Rightarrow$ the two-character $\mathbf F_{49}$ ansatz is dead and any FMX-type family needs finer characters or another congruence. Pilot 4 UNSAT would *prove* no disjoint 2-cover exists — the most valuable negative outcome available.