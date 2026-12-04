#!/usr/bin/env python3
# verify_q6_witness.py — independent from-scratch verifier for 4 x m q=6 maximal safe configs.
# Rules: 4 rows x m cols; row capacity 5 stones; safe = no 6 stones concyclic or collinear;
# maximal = every empty cell of a non-full row, when added, completes a 6-point circle/line
# with 5 existing stones. Exact integer arithmetic via fractions.Fraction, no catalog reuse.
# Usage: python3 verify_q6_witness.py <m> <witness.json>   ({"rows": [[x...],[x...],[x...],[x...]]})
import json, sys, itertools
from fractions import Fraction

def circle_through(p1, p2, p3):
    """Return (a, b, c, d) with a*(x^2+y^2) + b*x + c*y + d = 0, or None if collinear."""
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3
    # solve linear system for b, c, d with a=1; detect degeneracy
    det = ( (x2-x1)*(y3-y1) - (x3-x1)*(y2-y1) )
    if det == 0:
        return None
    # equations: x^2+y^2 + b x + c y + d = 0 for each point
    # subtract eq1: (x_i^2+y_i^2 - x1^2-y1^2) + b(x_i-x1) + c(y_i-y1) = 0
    b_num = None
    # solve 2x2 for b, c:
    # (x2-x1) b + (y2-y1) c = -(S2 - S1)
    # (x3-x1) b + (y3-y1) c = -(S3 - S1)
    S = lambda x, y: x*x + y*y
    a11, a12 = Fraction(x2-x1), Fraction(y2-y1)
    a21, a22 = Fraction(x3-x1), Fraction(y3-y1)
    r1 = Fraction(-(S(x2,y2)-S(x1,y1)))
    r2 = Fraction(-(S(x3,y3)-S(x1,y1)))
    det2 = a11*a22 - a12*a21
    if det2 == 0:
        return None
    b = (r1*a22 - a12*r2)/det2
    c = (a11*r2 - r1*a21)/det2
    d = Fraction(-(S(x1,y1))) - b*x1 - c*y1
    return (Fraction(1), b, c, d)

def on_curve(coef, p):
    a, b, c, d = coef
    x, y = p
    return a*(x*x+y*y) + b*x + c*y + d == 0

def line_through(p1, p2):
    x1, y1 = p1; x2, y2 = p2
    if (x2-x1, y2-y1) == (0, 0):
        return None
    # (y2-y1) x - (x2-x1) y + c = 0
    return (y2-y1, -(x2-x1), (x2-x1)*y1 - (y2-y1)*x1)

def on_line(coef, p):
    a, b, c = coef
    x, y = p
    return a*x + b*y + c == 0

def verify(m, rows):
    problems = []
    if len(rows) != 4:
        return ["not 4 rows"]
    pts = []
    for r, xs in enumerate(rows):
        if len(set(xs)) != len(xs):
            problems.append(f"duplicate x in row {r}")
        if len(xs) > 5:
            problems.append(f"row {r} exceeds capacity 5")
        for x in xs:
            if not (0 <= x < m):
                problems.append(f"x={x} out of range")
            pts.append((x, r))
    s = len(pts)
    # safety: no 6 stones concyclic or collinear
    for six in itertools.combinations(pts, 6):
        # try to find a circle through 3 of them containing all 6
        found_curve = False
        for trip in itertools.combinations(six, 3):
            coef = circle_through(*trip)
            if coef is not None:
                if all(on_curve(coef, p) for p in six):
                    found_curve = True
                break
        if not found_curve:
            # collinear check (first two points define the line)
            for i in range(1, 6):
                coef = line_through(six[0], six[i])
                if coef is not None and all(on_line(coef, p) for p in six):
                    found_curve = True
                    break
        if found_curve:
            problems.append(f"unsafe 6-set: {six}")
            break
    # maximality
    for r, xs in enumerate(rows):
        if len(xs) == 5:
            continue
        occ = set(xs)
        for x in range(m):
            if x in occ:
                continue
            cand = (x, r)
            blocked = False
            for five in itertools.combinations(pts, 5):
                six = five + (cand,)
                for trip in itertools.combinations(six, 3):
                    coef = circle_through(*trip)
                    if coef is not None:
                        if all(on_curve(coef, p) for p in six):
                            blocked = True
                        break
                if blocked:
                    break
                for i in range(1, 6):
                    coef = line_through(six[0], six[i])
                    if coef is not None and all(on_line(coef, p) for p in six):
                        blocked = True
                        break
                if blocked:
                    break
            if not blocked:
                problems.append(f"not maximal: cell {cand} unblocked")
    return problems

def main():
    m = int(sys.argv[1])
    with open(sys.argv[2]) as f:
        w = json.load(f)
    rows = w["rows"] if isinstance(w, dict) else w
    problems = verify(m, rows)
    size = sum(len(r) for r in rows)
    if problems:
        print(f"FAIL m={m} size={size}: {problems}")
        return 1
    print(f"PASS m={m} size={size}: safe and maximal ({rows})")
    return 0

if __name__ == "__main__":
    sys.exit(main())