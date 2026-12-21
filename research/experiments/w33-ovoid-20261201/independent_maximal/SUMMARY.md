# Maximal partial ovoids of W(3,3) — independent exact enumeration

- Built V = F_3^4 and B(x,y) = x0y1 − x1y0 + x2y3 − x3y2 (mod 3); points are the 40 one-dimensional subspaces, represented by lexicographically smallest vectors.
- Lines are the 40 totally isotropic two-dimensional subspaces; verified 4 points per line, 4 lines per point, and at most one line through any pair of points.
- Verified B is alternating, bilinear and non-degenerate, and that each point has exactly 12 collinear and 27 non-collinear partners.
- Encoded non-collinearity as 40-bit masks; partial ovoids are exactly cliques of the non-collinearity graph, so maximal partial ovoids are maximal cliques.
- Backtracking adds points in strictly increasing index order and maintains `cand` = intersection of the non-collinearity masks of the chosen points, minus chosen points.
- At a leaf, `cand == 0` means no point of W(3,3) can be added, i.e. exactly maximality; nonzero `cand` leaves are non-maximal and are not counted.
- Search completed in 4.7 s over 40,055 nodes (max depth 7); the 3e7-node guard was never approached.
- Independent cross-check: Bron–Kerbosch with pivoting reproduced identical counts, every set was directly re-verified, branch-and-bound confirmed maximum clique size 7, and the 90 size-4 sets are exactly the point sets of the 90 non-isotropic 2-spaces (each point lies in 9 of them and in 504 size-7 sets).
- Result: 90 maximal partial ovoids of size 4 and 2,880 of size 7; total 2,970; maximum size 7.
- No ovoid of size 10 exists (no partial ovoid larger than 7 was found); sizes 4 and 7 occur, so both parities occur.
