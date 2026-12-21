import model as M
brd = M.board(5); ch = M.Chart(brd); B = brd["B"]; pts = brd["pts"]
d,U = ch.dirs[1]
C = sorted(list(ch.cosets(d))[0])
ids = [ch.of[c] for c in C]
print("coset pts:", ids)
print("pairwise perp:", all(B(pts[ids[i]],pts[ids[j]])==0 for i in range(7) for j in range(i+1,7)))
lis = [li for li in brd["iso_idx"] if ids[0] in brd["lines"][li]]
print("lines thru pt:", [sorted(brd["lines"][li]) for li in lis])
print("line containing all:", any(set(ids) <= set(brd["lines"][li]) for li in lis))
print("U:", sorted(U), "g*U vs U*g:")
g=(1,2,3)
print(sorted(ch.mul(g,h) for h in U), sorted(ch.mul(h,g) for h in U))
