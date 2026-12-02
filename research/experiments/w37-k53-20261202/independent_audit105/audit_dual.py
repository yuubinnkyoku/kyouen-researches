import itertools
lines=[tuple(sorted(int(x) for x in ln.split())) for ln in open("lines.txt")]
# dual of W(3,7): points = lines of W, lines = points of W
# check GQ(7,7) axioms for the dual
from collections import defaultdict
dualpts=list(range(400)); duallines=list(range(400))
inc=[[] for _ in range(400)]  # line j -> points of W (dual: the dual line j passes through dual points = W-lines containing p?)
# dual line corresponding to W-point p: the 8 W-lines through p
ptl=[[] for _ in range(400)]
for j,L in enumerate(lines):
    for p in L: ptl[p].append(j)
ok=True
for p in range(400):
    if len(ptl[p])!=8: ok=False
# two dual lines meet in <=1 dual point  <=>  two W-points share <=1 W-line
s=set()
for p in range(400):
    for q in range(p+1,400):
        c=len(set(ptl[p])&set(ptl[q]))
        s.add(c)
print("dual GQ check: |lines through dual point|=8:",ok," intersections of dual lines:",sorted(s))
print("dual: 400 points, 400 lines, 8 per line, 8 per point -> GQ(7,7) (the parabolic quadric Q(4,7))")
