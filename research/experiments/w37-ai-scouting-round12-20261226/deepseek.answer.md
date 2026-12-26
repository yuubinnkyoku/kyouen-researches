1. **Spread-complement splice (c=3 XOR).** For a trivial-stabilizer m4 cover \(M\) and its m4 complement \(M^c\), solve two spreads: \(s_\ell\in\{0,1\}\) (\(\ell\in M\)), \(t_\ell\in\{0,1\}\) (\(\ell\in M^c\)), with \(\sum_{\ell\ni p}s_\ell=\sum_{\ell\ni p}t_\ell=1\) for every point \(p\). Solutions give spreads \(S\subset M,T\subset M^c\); \(N=(M\setminus S)\cup T\) is m4, \(M\cap N\) has 150 lines and load 3, and \(H=S\cup T\) is a 100-line 2-cover, a disjoint spread pair. First run: exact-cover SAT/ILP on 20 asymmetric \(M\); 200 variables and 400 equalities each, seconds–minutes. Certifies c=3 XOR and a new 2-cover. Pitfalls: no spread in \(M\) or \(M^c\); \(H\) may be symmetric/known. Odds: 35–55% across 20.

2. **E16 exact minimal repair.** For an E16 100-line half \(H_0\), let \(r_\ell\) (\(\ell\in H_0\)), \(a_\ell\) (\(\ell\notin H_0\)) be binary; impose
\[
L_0(p)-\sum_{\ell\ni p}r_\ell+\sum_{\ell\ni p}a_\ell=2
\]
for all 400 points; minimize \(\sum(r_\ell+a_\ell)\). Cardinalities match automatically. First run: CP-SAT/HiGHS on 10 NEW_ONLY \(H_0\), 600 s cap each; verify hits with a second exact solver. Positive certifies a 2-cover; test its stabilizer. Pitfalls: heuristic \(H_0\) may be far from feasible; timeout is not infeasibility; hits may lie in known orbit. Odds: 20–30%.

3. **Triple parity Boolean union.** Pick asymmetric m4 covers \(A,B\) with \(1\le r_p=|A_p\cap B_p|\le3\) at every point; \(E_p\) is the set of lines on which \(A,B\) agree. Solve \(c_\ell\in\{0,1\}\) over all 400 lines:
\[
\sum_{\ell\ni p}c_\ell=4,\qquad
\sum_{\ell\in E_p}c_\ell=r_p-1.
\]
Then \(C\) is m4, and \(H=A\triangle B\triangle C\) (odd membership types) has load exactly 2. First run: one eligible pair, 400-variable SAT/CP-SAT; minutes–one hour. Pitfalls: \(r_p=0\) makes parity impossible; \(C\) may not exist; \(H\) may be known/symmetric. Odds: 10–20%.

4. **Direct split into disjoint 2-covers.** For a split-untested trivial-stabilizer m4 \(M\), solve \(h_\ell\in\{0,1\}\) (\(\ell\in M\)):
\[
\sum_{\ell\ni p}h_\ell=2\quad\forall p.
\]
A hit gives disjoint 2-covers \(H,M\setminus H\) and a split m4. First run: exact solver on 20 such \(M\), minutes each. Pitfalls: existing unsplit evidence; hits may be symmetric/already known. Odds: ≤5%.
