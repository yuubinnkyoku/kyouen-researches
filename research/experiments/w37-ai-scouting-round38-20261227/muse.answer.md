Ranked proposals; no computed results claimed.

1. **Mass-formula certificate (exact; highest value).**
Object: \(G=\mathrm{PSp}(4,7)\), \(|G|=138{,}297{,}600\) (reverify). Orbit \(i\) has PSp-stabiliser \(G_i\) (not full Aut), \(s_i\) C5s/cover, \(c_i\) C4s/cover. For fixed \(C5_0/C4_0\) (\(|\mathrm{Stab}|=5/144\)), predicted labelled completions \(t_i^5=5s_i/|G_i|\), \(t_i^4=144c_i/|G_i|\).
First: GAP stabilisers from explicit generators/edge-sets; integrality and sums \(T_5,T_4\); record \(H\)-orbit sizes.
Certificate: fixed-\(C5_0\) enumeration finding exactly \(T_5\) labelled completions, all known, excludes a seventh C4-free orbit (would contribute \(5s/|G_{\rm new}|>0\); \(s>0\) by Moore).
Pitfall: PSp-vs-PGSp stabiliser, esp. O4/O6. Odds/value: high.

2. **Moore-layer Hall sieve (exact; cheap).**
Object: \(A_v=N_W(v)\setminus C5_0\), \(v\in C5_0\). Triangle/C4-free \(\Rightarrow\) chosen six external neighbours from each \(A_v\) pairwise disjoint (adjacent vertices→triangle; distance-2→C4), 30 distinct outside \(C5_0\).
First: \(|A_v|\), intersections, unions; backtrack disjoint choices modulo \(C5\) rotation. Zero \(\Rightarrow\) elementary impossibility for all C4-free covers by transitivity. Nonzero \(\Rightarrow\) exact layer-2 branching/pruning data.
Pitfall: verify cover edges \(\subseteq W\). Odds: \(\sim15\%\) immediate kill, else cheap sieve.

3. **Common-neighbour AMO encoding (exact encoding; heuristic gain).**
Object: fixed \(C5_0\); for all \(x,z\), \(\sum_{y\in N(x)\cap N(z)}(e_{xy}\land e_{yz})\le1\), product auxiliaries for ANDs. Propagates after two edges of a potential square are set, unlike width-4 clauses alone.
First: count pairs/products in \(W\); abort if auxiliaries \(\gtrsim2\times10^6\), else add to active SAT portfolio.
Certificate: DRAT UNSAT + one-orbit transitivity.
Pitfall/odds: blowup/no-gain possible; medium chance of speedup, proof exact if UNSAT.

4. **Outer-involution quotient (exact computation; partial).**
Object: \(\tau=\) explicit K3569 pairing element (identify generator/order first; do not assume involution). Compute \(\tau\)-fixed C5s, cycles on 100 points, and—if \(\tau\) fixes \(C5_0\)—its fixed anchored completions.
First: \(\tau\)-invariant quotient SAT, paired variables, side lane only. If involutive, check fixed-count parity against \(T_5\) from (1).
Value/pitfall: solution \(\Rightarrow\) new orbit; UNSAT \(\Rightarrow\) only no \(\tau\)-fixed cover. Odds low (\(\sim5\)–\(10\%\)), cheap if quotient halves variables.
