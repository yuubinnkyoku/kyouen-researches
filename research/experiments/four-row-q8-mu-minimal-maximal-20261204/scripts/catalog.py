# Independent brute-force catalog of circles with >=8 board points on 4 x m grids.
# Circle through 3 non-collinear integer points: x^2+y^2+D x+E y+F=0 solved exactly
# with integer arithmetic (scaled). Count board points on each circle.
from fractions import Fraction

def circles_with_8_points(m, need=8):
    W, H = m, 4
    pts = [(x, y) for y in range(H) for x in range(W)]
    n = len(pts)
    found = {}  # canonical params -> set of points
    for i in range(n):
        x1, y1 = pts[i]
        for j in range(i+1, n):
            x2, y2 = pts[j]
            for k in range(j+1, n):
                x3, y3 = pts[k]
                # collinearity check
                d = (x2-x1)*(y3-y1) - (x3-x1)*(y2-y1)
                if d == 0:
                    continue
                # solve x^2+y^2+Dx+Ey+F=0 through the 3 points
                # D(x1-x2) + E(y1-y2) = -(x1^2-x2^2)-(y1^2-y2^2)
                # D(x1-x3) + E(y1-y3) = -(x1^2-x3^2)-(y1^2-y3^2)
                a11, a12 = x1-x2, y1-y2
                a21, a22 = x1-x3, y1-y3
                b1 = -((x1*x1-x2*x2)+(y1*y1-y2*y2))
                b2 = -((x1*x1-x3*x3)+(y1*y1-y3*y3))
                det = a11*a22 - a21*a12
                D = Fraction(b1*a22 - b2*a12, det)
                E = Fraction(a11*b2 - a21*b1, det)
                F = Fraction(-(x1*x1 + y1*y1)) - D*x1 - E*y1
                # count board points on circle: x^2+y^2+Dx+Ey+F=0
                # use scaled integer test: multiply by det
                # D = Dn/det etc. Work with Fractions but cache per circle.
                key = (D, E, F)
                if key in found:
                    continue
                cnt = 0
                members = []
                for (x, y) in pts:
                    if x*x + y*y + D*x + E*y + F == 0:
                        cnt += 1
                        members.append((x, y))
                if cnt >= need:
                    found[key] = members
    return found

for m in range(1, 13):
    f = circles_with_8_points(m)
    print(f"m={m}: {len(f)} circles with >=8 points")
    for key, mem in sorted(f.items()):
        rows = {}
        for (x, y) in mem:
            rows.setdefault(y, []).append(x)
        desc = "; ".join(f"y={y}: {sorted(xs)}" for y, xs in sorted(rows.items()))
        print("   ", desc)
