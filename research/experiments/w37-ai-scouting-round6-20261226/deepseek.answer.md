**Rank 1 — Overlap-5 exact-repair large-neighborhood search for a 2-cover disjoint from Y0**
- **Idea:** Use an explicit overlap-5 cover from the logged Sp images, but replace whole neighborhoods exactly rather than doing single-line hill-climbing.
- **Algorithm:** Start from a 2-cover \(Z_0\) with \(|Z_0\cap Y_0|=5\). Choose a destroy set \(D\subset Z_0\) containing all five Y0 lines plus \(k\) other lines (\(k\approx 25\)–\(60\)); fixed set \(F=Z_0\setminus D\). For each point \(p\), compute residual \(r_p=2-\deg_F(p)\). Solve the 0/1 PB/SAT instance for \(R\subset L\setminus(Y_0\cup F)\):
  \[
  \sum_{L\ni p}x_L=r_p\ \ (p\in P),\qquad \sum_L x_L=|D|.
  \]
  If SAT, \(Z'=F\cup R\) is a 2-cover disjoint from Y0. On UNSAT, extract a cardinality core, enlarge or shift \(D\), and use tabu memory over destroy neighborhoods. Also try neighborhood destroy sets around the five conflicting lines and random \(k\)-line subsets.
- **Why it escapes basins:** It performs coordinated 20–60-line exchanges, unlike adaptive hill-climbing that stalls at overlap 5; no symmetry condition is imposed.
- **Cost/evidence:** Thousands of sparse exact subproblems, roughly hours. SAT gives an explicit disjoint 2-cover (hence trivial stabilizer) and a likely new profile; UNSAT is only local barrier evidence. *[Speculation: the overlap-5 seeds may lie in a different repair basin from overlap 0.]*

**Rank 2 — Mine minimal incidence trades of sizes \(a=8,\dots,24\)**
- **Idea:** The first undecided trade sizes are the most economical route to new covers; a single trade breaks the parent’s symmetry and avoids the exhausted \(a\le7\) cases and p5 \(a=25\) transports.
- **Algorithm:** Fix representative known covers \(C\): one H_A, one H_B, one pseudo Y0-type 2-cover, and several non-p5 4-covers (p3/p5 families). For each \(a=8,\dots,24\), solve a PB/SAT instance with variables \(x_L\) for \(L\in C\), \(y_L\) for \(L\in L\setminus C\):
  \[
  \sum x_L=\sum y_L=a,\qquad
  \sum_{L\ni p}x_L=\sum_{L\ni p}y_L\quad\forall p,
  \]
  plus symmetry breaking fixing one chosen line in \(A\). Each solution gives \(C'=(C\setminus A)\cup R\), another \(m\)-cover. For \(m=4\), test splitting by solving \(\sum_{L\ni p}s_L=0\) with \(s_L\in\{\pm1\}\) over the 200 selected lines. Check line-disjointness, graph profile, and stabilizer by canonical labeling.
- **Why it escapes:** Arbitrary trades are coordinated moves invisible to small-trade searches; applying a trade to a symmetric parent can destroy all symmetry, and \(a<25\) avoids the known p5 family.
- **Cost/evidence:** Perhaps 17 sizes \(\times\) 6–10 covers, each with ~800 Boolean variables and 400 sparse PB equalities; incremental SAT, hours to days. SAT yields a new 2-cover or 4-cover; a split 4-cover solves target (c). *[Speculation: a trade may exist in the open range 8–24.]*

**Rank 3 — Pack four pairwise disjoint line spreads**
- **Idea:** A 1-cover/spread has 50 lines; four pairwise disjoint spreads form a 4-cover splittable into two disjoint 2-covers.
- **Recipe:** Find spreads \(T_1,T_2,T_3,T_4\) with variables \(x_{i,L}\in\{0,1\}\) (\(i=1,\dots,4\), \(L\in L\)):
  \[
  \sum_{L\ni p}x_{i,L}=1\quad\forall i,p,\qquad
  \sum_i x_{i,L}\le1\quad\forall L.
  \]
  Break color symmetry by ordering the first line of each spread, solve with CP-SAT/SAT, and generate several solutions. Then \(C=\bigcup_iT_i\) is a 4-cover, and \((T_1\cup T_2)\sqcup(T_3\cup T_4)\) is an explicit split into disjoint 2-covers. Test stabilizer and compare with the closed catalogue.
- **Why it escapes:** It uses 1-covers, not prime-invariant m2/m4 quotients, and generic solutions need not inherit any spread stabilizer.
- **Cost/evidence:** A single packing instance has 1600 Boolean variables, 1600 equalities and 400 inequalities; likely minutes to hours with strong exact cover, though spread packing may be tight. SAT gives target (c) immediately; trivial stabilizer makes the container asymmetric. *[Speculation: four disjoint spreads may or may not exist; if all spreads are classical, solutions may be symmetric or absent.]*

**Rank 4 — Two-color hybrid search for an arbitrary disjoint pair of 2-covers**
- **Idea:** Do not anchor either half to Y0 or to spreads; search jointly for disjoint 2-covers \(X,Y\).
- **Model:** Keep \(|X|=|Y|=100\), \(X\cap Y=\varnothing\), energy
  \[
  E(X,Y)=\sum_p\big[(\deg_X(p)-2)^2+(\deg_Y(p)-2)^2\big],
  \]
  with \(E=0\) exactly two disjoint 2-covers. Use simulated annealing/tabu with balanced swaps and recoloring, initialized from overlaid known 2-covers and random states. When \(E\) is small, run exact cluster repair: remove \(k\approx30\)–\(50\) lines from \(X\cup Y\) and solve a two-color PB/SAT residual problem on the freed lines and unused lines.
- **Why it escapes:** The two-color landscape couples two covers; a move need not preserve either cover separately, and exact cluster repair crosses barriers inaccessible to single-cover local search.
- **Cost/evidence:** Moderate heuristic plus small exact subproblems; \(E=0\) yields a splittable 4-cover and may give the first asymmetric one. *[Speculation: zero-energy basins may be sparse, but this is the broadest unconstrained attack on (c).]*
