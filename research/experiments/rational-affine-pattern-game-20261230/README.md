# Rational-affine circle patterns: explicit integer witnesses and game outcomes

Follow-up to K8109 and K3682. For a nonzero primitive projective coefficient v=(a,b,c), write the Gram metric as G=[[x,y],[y,1]] (scale positively). If a≠0, the equation ax+by+c=0 gives
`(2ay+b)^2 + 4a^2 det G = D = b^2-4ac`.
Positive definite rational G with square determinant exists iff D>0 is a sum of two rational squares, equivalently an integer sum of two squares by the classical two-square theorem. One can ensure the second summand is nonzero via rational rotations; each undesired projective coefficient forbids at most one value of y (at most two rotation parameters). If a=0≠c swap axes; if a=c=0, choose diagonal metric with positive square ratio. This gives constructive singleton admissibility without diagonal intersection bookkeeping. Rank-zero and rank-two classification are as in K8109. For any positive integer Gram triple (x,y,z) with square determinant d², A=[[x,y],[0,d]] realizes its Gram up to scale x. See witness/README.md for construction. In the a≠0 case the same finite exclusion argument gives at most 2h+3 rotation samples, not a bound for factoring or bit complexity. No optimal coefficient sizes claimed.

C++ audit independently computes each coefficient via the full 4×4 permutation determinant, projects onto primitive classes, enumerates PD rank-two metrics and directly tests norm D by integer square enumeration. It constructs every exact pattern based on the theorem. Full 4×4 game computation uses two different solvers: descending subset DP marking supersets of forbidden quadruples, and incident-edge recursive mex. Both compare every entry, including the illegal-state sentinel. D4 action applies all eight original square permutations to hyperedges. Counts are labeled patterns, not transformations or probabilities; D4 quotient is not quotient by arbitrary game isomorphism.

Run:
```sh
g++ -std=c++17 -O2 audit.cpp -o /tmp/affine-audit
/tmp/affine-audit
g++ -std=c++17 -O1 -fsanitize=undefined -fno-sanitize-recover=all audit.cpp -o /tmp/affine-audit-ubsan
/tmp/affine-audit-ubsan
(cd witness; python verify.py)
python check_witness.py witness
```
The optimized and UBSan results are identical. Independent Python direct transformed-coordinate determinant verification checks every quadruple of all 846 integer witnesses (2+20+190+634), 8,368,422 evaluations. Witness maxima of absolute matrix entries are 1,18,169,605 on n=2,3,4,5 (construction only).

4×4: exact root nimber histogram 0..5 = 68/62/14/34/4/8 across 190 patterns, 5,571,735 legal states summed over patterns; D4 orbits 56 with histogram 20/19/4/10/1/2. Original square (194 forbidden masks) and generic pattern (10 collinear masks) are losing, while integer invertible A with rows (-1,-1),(-1,0) has SG1 (93 masks). Verified direct image determinants for this example and identity. Thus rational affine maps can change the winner on this labeled board even though some extreme patterns agree. 5×5: geometry classification and constructive witnesses only; no SG computation. No 11×11 verdict or performance improvement asserted.
