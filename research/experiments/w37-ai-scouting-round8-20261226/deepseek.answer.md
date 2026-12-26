**No tools used.** Ranked; none is a CP-SAT forced-side rerun.

**1. Partition the trade union \(U=A\cup R\) — find a third partial spread or smaller trade.**
- **Core:** Any third 24-line partial spread \(T\) partitioning the same 192-point union \(U\) gives a new trade side. If \(0<|T\cap A|<24\), cancelling common lines yields a smaller partial-spread trade of size \(a=24-|T\cap A|\).
- **First computation:** Screen all 400 lines for \(L\subseteq U\) (typically ~50–60 survive). Exact-cover \(U\) by 24 lines with DLX or CP-SAT: Bool \(x_L\), 192 equations \(\sum_{L\ni p}x_L=1\), block each solution. Budget 5 min. Signal: count solutions; only \(A,R\) means \(U\) is rigid. If \(T\) appears, compute \(k=|T\cap A|\); verify \(a=24-k\ge14\), then test whether any catalogue \(m4\) cover contains \(A\setminus T\) and avoids \(T\setminus A\).
- **Cost:** Tiny Python/C++ DLX; **under 5 min, likely seconds**.
- **Pitfalls/closedness:** Finds only trades supported inside \(U\); general trades need not be partial spreads. A smaller trade only helps catalogue switching if its side size ≤21. **Odds:** 10–20% of a third spread; if \(k\ge3\), good chance of new \(m4\)/smaller trade; otherwise useful negative/rigidity proof.

**2. Automorphic trade-switching sweep over existing catalogues.**
- **Core:** The fixed \(A,R\) is only one image of the move. Every symplectic image \((R^g,A^g)\) is a legal switch for any cover containing \(R^g\) and avoiding \(A^g\).
- **First computation:** Represent each line set as a 400-bit mask. Generate \(N=20{,}000\) random \(\mathrm{Sp}(4,7)\) matrices (or subgroup orbit), map \(A,R\), and scan the 27,426 \(m4\) covers plus ≥8,894 2-covers for \((C\ \&\ R^g)=R^g\) and \((C\ \&\ A^g)=0\). On hit, toggle \(C\mapsto C\triangle R^g\triangle A^g\), hash against the catalogue. Also record max overlap \(|C\cap R^g|\). Size: \(27k\times20k\approx5.4\times10^8\) mask tests. Budget 5 min. Signal: hits; zero hits only says this sample is switch-closed.
- **Cost:** C++ bit masks; **under 5 min**.
- **Pitfalls/closedness:** Random sampling of an orbit of size ~\(2.8\times10^8\) is sparse; stabilizer makes images correlated. Catalogue may already be automorphism-closed. **Odds:** low (~1–5%) for a new \(m4\); lower for a new 2-cover; direct yield is a new cover (or disjoint pair if a new 2-cover is disjoint from an old one).

**3. Trade-anchored residual 2-cover, then disjoint partner.**
- **Core:** A 2-cover has degree 2, so fixing \(R\) leaves only residual degree 1 on \(U\) and 2 outside—far smaller than the \(m4\) residual. A solution gives a twin via \(D\mapsto D\triangle R\triangle A\).
- **First computation:** Variables \(x_l\in\{0,1\}\) for the 352 lines outside \(R\cup A\). Constraints: \(\sum_{l\ni p}x_l=1\) for 192 points of \(U\), \(=2\) for 208 outside. Solve with CP-SAT or HiGHS. Budget 5–15 min. Signal: SAT gives \(D\); compare profiles/catalogue after toggling. If SAT, stage B: fix \(D\), use 276 remaining lines outside \(D\cup A\), solve degree-2 exact cover for a disjoint 2-cover \(E\). Budget 15–60 min. UNSAT at stage A proves no 2-cover contains \(R\) and avoids \(A\).
- **Cost:** CP-SAT/HiGHS, 352 then 276 binaries; **stage A is a 5-min candidate, not guaranteed**.
- **Pitfalls:** Exact cover remains NP-hard; direct two-color CP-SAT was UNKNOWN, so stage B may time out; anchoring \(R/A\) may exclude all disjoint pairs. **Odds:** 10–25% SAT for \(D\) (new/asymmetric 2-cover); <5% disjoint partner; UNSAT is a clean negative.

**4. Low-weight codeword classification of trades.**
- **Core:** Every trade/cover satisfies \(Wc=0\pmod 2\), where \(W\) is the point–line incidence matrix. The \(a=24\) trade is a weight-48 codeword with point-degree 2 and bipartite line-intersection graph. Searching weights \(28,\dots,46\) targets \(a=14,\dots,23\) directly.
- **First computation:** Form the 400×400 \(F_2\) matrix, Gaussian-eliminate to a kernel basis \(K\). Run low-weight search (information-set/Stern or CryptoMiniSat/CaDiCaL encoding XOR equations plus cardinality \(\le46\)); filter for point-degree 2 or 4 and bipartite/orientable support. Budget 2–6 CPU-hours. Signal: explicit lower-weight codeword, or exhaustive no-codeword bound up to weight 46.
- **Cost:** C++/SAT solver, high CPU; **not under 5 min**.
- **Pitfalls:** Kernel dimension may make exhaustive search infeasible; a mod-2 codeword may not lift to an integer trade; degree-4 supports need orientation. **Odds:** 10–25% find a smaller trade if one exists; proving minimum distance 48 in hours is unlikely. Yield: new trade (feed to 1/2) or structural negative.

**Dead-end status:** \(a=24\) is **not certified dead** for extensions. Certification requires an UNSAT proof log—not UNKNOWN—for the residual \(m4\) exact cover (352 variables, \(R\) fixed, \(A\) excluded, demands 3 on \(U\)/4 outside) and the Idea 3 residual 2-cover; Idea 1 additionally certifies rigidity inside \(U\). Any other image could still extend via Idea 2.