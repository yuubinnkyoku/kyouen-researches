import json
from pathlib import Path
d = json.loads(Path("w37.json").read_text())
pts=[tuple(p) for p in d["points"]]; lines=d["lines"]; n=len(pts)
def B(x,y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%7
ptl=[[] for _ in range(n)]
for li,L in enumerate(lines):
    for p in L: ptl[p].append(li)
x=0
print("lines through x:", ptl[x])
print("line0 =", lines[0], " contains x?", x in lines[0])
xy_li = ptl[x][0]
print("xy_li", xy_li, "xy =", lines[xy_li])
y = [p for p in lines[xy_li] if p!=x][0]
print("y =", y, "B(x,y)=", B(pts[x],pts[y]))
others=[li for li in ptl[x] if li!=xy_li]
S=set(p for p in lines[xy_li] if p not in (x,y))
for li in others:
    for p in lines[li]:
        if p!=x: S.add(p)
print("|S| =", len(S))
unc=[li for li,L in enumerate(lines) if not any(p in S for p in L)]
print("uncovered:", len(unc))
for li in unc[:5]:
    print(" line", li, lines[li], "meets xy at", set(lines[li])&set(lines[xy_li]), "on x-lines:", [set(lines[li])&set(lines[r]) for r in ptl[x]])
