You are a research mathematician (finite geometry, algebraic combinatorics, exact computation, SAT/CP/SDP). Brainstorm fresh, concrete, testable attack directions for a stuck problem. This is a READ-ONLY brainstorming session: do NOT edit, create, or delete any file; do NOT run git commit/push; do NOT launch heavy computations, long jobs, builds, or solvers. You may inspect the listed repo-relative files with read-only tools. Your entire deliverable is your final text answer.

# The problem

W(3,7) is the symplectic generalized quadrangle of order (7,7) over F_7: 400 isotropic points, 400 isotropic lines, each line 8 points, each point 8 lines, any two points on at most one line, any two lines meet in at most one point. An m-cover is a set of lines with exactly m chosen lines through every point (so size 50m). Dually this is an m-ovoid of Q(4,7). A 4-cover (m=4, i.e. exactly (q+1)/2=4 lines through each point; 200 lines) is a hemisystem.

Y0 is a FIXED explicit 2-cover of 100 lines: every point lies on exactly 2 lines of Y0. Its complement F is the 300 other lines, with every point on exactly 6 free lines. The open question: does there exist Z subset F, |Z|=100, with every point on exactly 2 lines of Z? Equivalently:
 (a) two disjoint 2-covers Y0 and Z (then Y0 union Z is a 200-line 4-cover = hemisystem, and the complement of Z is a 6-cover containing Y0);
 (b) a hemisystem H of W(3,7) (equivalently a 4-ovoid / hemisystem of Q(4,7)) containing the fixed 2-ovoid Y0;
 (c) a solution x in {0,1}^300 to B x = 2*1, where B is the 400 x 300 point-free-line incidence matrix, each row weight 6 and each column weight 8;
 (d) signed form: y = 2x-1 in {+1,-1}^300 satisfies B y = -2*1 (completing y=+1 on Y0 to a {+1,-1}-valued kernel vector of the full point-line incidence matrix A, since A y = 0 is the hemisystem value m=(q+1)/2; K1696).

The problem is DECIDED if one produces such a Z (or a hemisystem containing Y0), or an exact certificate that none exists.

# Recorded attempts and facts (trust these; read the files for detail)

Read these repo-relative paths selectively (small to medium):
 - research/knowledge/items/K2947-fixed-2cover-extension-q47.md  (full ledger of failed attempts on exactly this fixed-Y0 question)
 - research/experiments/w37-3ovoid-satcl-20261205/README.md  (same, with tables and re-run commands)
 - research/knowledge/items/K1717-w37-two-cover-and-q47-two-ovoid.md  (Y0 existence, derived graph H)
 - research/knowledge/items/K1708-singer-class-resolved-census-q7.md  (Singer-invariant census: 12 invariant 4-covers per each of 5 order-25 classes; no invariant 2-cover)
 - research/knowledge/items/K1691-q91-literature-status.md  (verified literature status: BLT 2009, hemisystems of Q(4,q) exist for all odd q; FMX 2016; CCEM 2008 exponentially many (q+1)/2-ovoids)
 - research/knowledge/items/K1696-signed-incidence-movoid-uniform-point.md  (signed/Ising form; hemisystem = zero RHS)
 - research/knowledge/items/K1714-involution-parity-forces-hemisystem-case.md  (involution parity; for q=7 any m-ovoid stabilizer has odd order)
 - research/experiments/q91-literature-20261205/REPORT.md  (574-line literature report; sections Q3, Q4, Q6 relevant)
 - research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json  (the 100 line indices of Y0)
 - research/experiments/w37-3ovoid-satcl-20261205/frame_min_overlap2.c  and output/frame_min_overlap2.txt (provisional uncommitted PGL-frame enumeration; see below)
 - research/experiments/w37-3ovoid-satcl-20261205/cyclic_symmetry_search.py  and output/cyclic_symmetry_search.json (provisional)

Summary of failed exact attempts for fixed Y0, m=4 (K2947, README):
 * direct CNF point rows+plane rows (400+400 six-line rows each exactly-2) on 300 free lines: CaDiCaL195(195) 1,500 s undecided (~9.4M conflicts); Glucose4 120-300 s undecided (~0.26-0.62M conflicts); point-only direct CNF 700 s undecided; no UNSAT proof, no model.
 * CP-SAT (OR-Tools) 300-600 s UNKNOWN; MILP HiGHS (scipy/CLI) 120-150 s no primal; MaxSAT 60 s timeout; XCC exact cover 180 s / 244k nodes undecided; SA/tabu/GA local searches best residual L1 48-360 or L1 96-112, no feasible point; LP relaxation feasible with 224 fractional variables.
 * GF(2)/Q rank facts: point rows Ap (400x300) rank 225, nullity 75; plane rows redundant (Aq = C Ap); over Q rational solution is (1/3) on all 300 free lines, so 0/1 solutions reduce to {-1,2} integer null vectors; kernel SAT on 75 bits (7,594 vars/40,326 clauses) undecided; kernel CP-SAT 280 s UNKNOWN; modular obstructions absent for primes 2,3,5,7,11; spectral analysis of G=Ap^T Ap (eigenvalues 0^75, 14^125, 8^1, 48^1, ...) gave no new obstruction.
 * spread composition (Y0 + two disjoint spreads) is impossible: no spread exists inside Y0 or inside the 300 free lines (CP-SAT UNSAT); each fixed 2-cover is not a union of two spreads.
 * m=3 extension (disjoint spread) is UNSAT for three seed 2-covers and geometrically impossible for odd q (no spread of totally singular lines in Q(4,q)).
 * Y0 has no usable symmetry: 1,000 random PSp(4,7) elements fixing Y0: 0; order-56 orbits do not partition Y0 or F.
 * random PSp(4,7) images of Y0 (34,000 symplectic transvections/torus products): minimum overlap 7, no disjoint image.
 * q=5 calibration: a 2-cover (52 lines) does not extend to m=3 or m=4.

# Provisional evidence (uncommitted, under audit by another teammate; label your reliance)

 * frame_min_overlap2.c enumerates ordered quadrangles Q=(q1,q2,q3,q4) built from isotropic lines: F0 any of 400 lines, q1,q2 ordered on F0; F1 through q1, q3 on F1; F2 through q2; F3 through q3; q4=F2 intersect F3; Q nondegenerate. For a fixed reference quadrangle P from Y0 it sets M=Q P^{-1} (so M maps P to Q) and keeps only M for which all 100 images of Y0 lines are isotropic lines (mappedok). Output: cand=7,683,200 valid quadrangles, mappedok=1,413,160 maps, overlap histogram with min 3 (count 1), then 4 (8), 5 (16), 6 (50), 7 (87), ..., 100 (1); no overlap 0. Earlier frame_min_overlap.txt with mappedok=0 is a stale buggy run. If the program is correct, this covers ALL M in PGL(4,7) with M(Y0) isotropic, so no disjoint 2-cover lies in the PGL(4,7) orbit of this Y0 (not just the PSp orbit); best is overlap 3. It says nothing about Y0 images with overlap 0 outside PGL (none can be an image in PGL) or about non-image 2-covers.
 * cyclic_symmetry_search.json: 300 random elements (orders 4..56) tested for a cyclic-invariant 2-cover in free lines; found=false, best_num_candidate_cycles=1, 3.52 s.
 * Another teammate is currently testing whether the 12 Singer-invariant 4-covers (per class) split into two 2-covers. DO NOT duplicate that computation; instead say how to exploit either outcome (split vs irreducible).

# What I want from you

Produce 3-5 genuinely novel, ranked, concrete, testable proposals that could decide this fixed-Y0 problem, or a decisive structural bridge turning it into a known/published theorem or a much smaller exact computation. Prioritize ideas that are NOT already in the failed list above. For each proposal give:
 1. Core idea in precise mathematical terms (no vague "use a better solver").
 2. Why it is new relative to the recorded attempts, and which hidden structure of Y0 / W(3,7) / hemisystems it exploits.
 3. Exact decisive computation or experiment (inputs, matrix/object construction, solver or algorithm, output, and the certificate or witness that would settle SAT vs UNSAT). If it is a construction from literature, give the explicit parameter choices / recipe at q=7 and how to test containment of Y0 or disjointness.
 4. Expected cost (time, memory, implementation effort) and whether a cheap <2 min pilot is possible.
 5. Failure signal: what outcome would refute or kill the direction rather than leave it open.

Also include:
 * A "structural reformulations worth exploiting" section: e.g. derived graph H of Y0 (100 vertices, 8-regular, triangle-free, nonbipartite, 400 edges); the hypothetical cross-incidence graph between Y0 and Z (16-regular bipartite, 1600 edges; every free line meets 16 Y0 lines and every Y0 line meets 48 free lines); union line graph (200 vertices, 24-regular, 400 K4 cliques); the 300-vertex 40-regular free-line intersection graph with a K6-decomposition (400 K6s); tight sets/design identities; signed incidence zero-RHS; coding theory/graph decomposition; algebraic or spectral invariants distinguishing Y0. Only include ones you can make concrete.
 * A "known literature / short-answer check" section: Is the answer possibly known in finite geometry (e.g., classification/enumeration of hemisystems of W(3,7)/Q(4,7); whether every 2-ovoid extends to a hemisystem; Cossidente-Penttila, Bamberg-Law-Penttila, Cossidente-Culbert-Ebert-Marino exponential family, Feng-Momihara-Xiang, Lansdown-Niemeyer, relative hemisystems, m-ovoid extension theorems)? Clearly mark each literature claim as [VERIFIED IN REPO] vs [MEMORY, UNVERIFIED] vs [SPECULATION], since web access may be unavailable. Do not fabricate citations. If you genuinely recall a theorem that answers the question or a construction that forces extension, state it as a testable claim to verify, not as fact.
 * Self-critique / adversarial review: where might the recorded evidence be misinterpreted (timeouts vs UNSAT, PSp vs PGL scope, frame enumeration coverage, random vs exhaustive, q=5 calibration limits, m=4 vs Q9.1 conflation)? Is a disjoint Z more likely to exist or not, and what would be the most informative cheap experiment? Challenge the framing if you see a better one.
 * One recommendation: which single direction should the team run next and why.

Be specific and honest about difficulty. If a direction is likely to hit the same exponential wall as CDCL/CP-SAT, say so and quantify expected competition. Do not pad with generic advice; a ranked list with 2-3 genuinely sharp ideas plus rigorous critique is better than 10 shallow ones.
