# 5×5 integer-affine game witness and strategy DAG

For the standard 5×5 grid use vertex ID x+5y, 0≤x,y<5. The ordinary board has Gram (1,0,1). The invertible integer linear map with rows (-2,-1),(-1,1) has determinant -3 and Gram (5,1,2). A four-point set is forbidden if collinear or concyclic. Compare (i) the determinant coefficient evaluated at the Gram with (ii) the direct transformed-coordinate determinant. The determinant vanishes for collinear sets too; these tests therefore agree with the stated rule.

The audit enumerates all 12,650 quadruples per map using both tests. A subset is illegal exactly when it contains a forbidden edge. Bottom-up subset zeta propagation of the illegal flags and descending-mask mex yield one exact SG table. Independently, top-down recursive mex uses only incident original forbidden edges to test the addition. Compare all 2^25 entries (including the illegal sentinel). Every legal subset is reachable by adding its points in any order. This gives an exhaustive finite computation, not a general affine invariance theorem.

Identity: 826 forbidden sets, 151,394 legal states, root SG1 with 9 winning first moves (2,6,8,10,12,14,16,18,22). Transformed grid: 233 forbidden sets, 905,196 legal states, root SG0. This supplies the opposite direction to the 4×4 P-to-N affine witness in K8115.

The second verifier constructs a Boolean strategy DAG for the transformed board. Half-turn v→24-v preserves the forbidden set family, checked on every edge, so canon(s)=min(s,rot(s)) preserves legality and outcome. With ascending moves and memoized short circuit, keep all legal successors of a P state (deduplicated after canon) and one P successor of an N state. The independent checker uses the full forbidden family, not incident tests or the solver memo, tests every required successor and rank increase by one, and checks that every record is reachable. Since the finite graph increases rank on every edge, the checked labels prove the strategy from the P root. If the actual mask is rotated, invert the half-turn on the stored response. First-layer responses alone are not a certificate.

Unfolded versus folded: requested distinct states 346431→218888; certificate records 98502→64813 (34.2% reduction); arcs 189836→123379. P/N counts 29695/68807→19543/45270. No optimal DAG size or performance claim; no classification of all 634 patterns or standard 11×11 verdict.

Reproduce (Node.js v24.24.0, no external packages):
```sh
node audit.js > audit.replay.json
diff -u audit.json audit.replay.json
node strategy.js > strategy.replay.json
diff -u strategy.json strategy.replay.json
# optional complete folded certificate (not required for the comparison)
node strategy.js folded-certificate.json
```
