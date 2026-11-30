# W(3,5) K(1): closing the partial-ovoid number

**Result: K(1) = 18, proved (computer-assisted).**

Board: 156 isotropic points of F_5^4 under B(x,y)=x0y1-x1y0+x2y3-x3y2;
156 totally isotropic lines, 6 points per line, 6 lines through each point;
collinearity graph srg(156,30,4,6) (verified).  Partial ovoid = independent set.

## 1. LP relaxation (line constraints) — optimum 26

max sum x_p s.t. sum_{p in L} x_p <= 1 for all 156 lines, 0 <= x <= 1.

* primal: x_p = 1/6 (every line sums to 1) -> value 156/6 = **26**;
* dual: y_L = 1/6 (each point lies on 6 lines) -> value 156/6 = **26**.
  
Weak duality gives LP optimum = **26 exactly**.  The optimal face is the set of
x with every line tight (HiGHS returns a basic vertex x* with max|x*-1/6|=0.476).
So the LP does **not** exclude K(1)=19; it only recovers the Hoffman bound.

## 2. Lovasz theta / SDP hierarchy — theta = 26

theta(G) = max <J,X> s.t. tr X=1, X_ij=0 on edges, X>=0.  Averaging any feasible
X over the transitive automorphism group preserves feasibility and the objective,
so an invariant optimum exists.  With X=(1/156)I+(1/780)(J-I-A):
eigenvalues 0 (x90), 1/78 (x65), 1/6 (x1) — PSD — and <J,X> = **26**.
Hence theta(G) = 26 exactly.  This equals the Hoffman bound; **theta is not < 19**
and adds nothing over Hoffman.

## 3. Exact reduction and MILP

Key reduction: pick any point p0.  Any independent set containing p0 lies in
{p0} union (independent set of H), where H is the graph induced on the 125
points not collinear with p0.  Aut(W(3,5)) is transitive on points (verified:
the 624 symplectic transvections generate an orbit 156/156 in 3 BFS layers), so
alpha(G) = 1 + alpha(H).

H: 125 vertices, 1500 edges, 24-regular (it is a Cayley graph on the Heisenberg
group of order 5^3).  Exact MILP max independent set: **alpha(H) = 17**
(HiGHS, optimal, 39.0 s).  Therefore **K(1) = 18**; the known 18-point witness
was re-verified.

Per-k feasibility MILPs (reduced 125-variable form; 120 s cap each; k refers to
the size of the partial ovoid, i.e. |T| >= k-1 in H):

| k | status | time |
|---|--------|------|
| 18 | feasible | 0.07 s |
| 19 | infeasible | 26.4 s |
| 20 | infeasible | 9.86 s |
| 21 | infeasible | 4.57 s |
| 22 | infeasible | 10.32 s |
| 23 | infeasible | 2.61 s |
| 24 | infeasible | 3.91 s |
| 25 | infeasible | 3.79 s |

Control k=18 is feasible (the witness).  The full 156-variable formulation with
x_p0 = 1 and sum x >= 19 is also **infeasible** (27.97 s), confirming
the reduction.  No run hit its time limit.

## 4. Conclusion

18 <= K(1) <= 18, so **K(1) = 18 (proved)**.

Number of maximum (18-point) partial ovoids: at least **2989**
(2989 distinct 18-ovoids constructed explicitly as random symplectic images; exact
count not computed, collision-rate estimate ~4e5).

Reproduction: `python solve.py`, `python per_k.py <k> h`, `python transitivity.py`,
`python finalize.py` (SciPy 1.18.0 / HiGHS, Python 3.12.13).
