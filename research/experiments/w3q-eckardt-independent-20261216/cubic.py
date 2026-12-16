"""The Fermat cubic surface x^3 + y^3 + z^3 + t^3 = 0 over GF(q).

Two *independent* criteria decide whether a line lies on the surface:

  (P) point test  -- all q+1 field points of the line satisfy the equation.
      Valid for q >= 3 (a nonzero cubic in 2 variables can vanish on at most 3
      projective points of PG(1,q), and q+1 >= 4).  WRONG for q = 2, where
      q+1 = 3 < 4 and e.g. s*t*(s+t) vanishes at all 3 points of PG(1,2).

  (C) coefficient test -- substitute (s,t) -> s*u + t*v and check that the
      resulting binary cubic is identically zero.  If u, v are the two RREF
      rows of the line then

          F(s,u,t,v) = A s^3 + B s^2 t + C s t^2 + D t^3
          A = sum u_i^3,  B = 3 sum u_i^2 v_i,  C = 3 sum u_i v_i^2,  D = sum v_i^3

      so a line lies on the surface iff A = B = C = D = 0.  This is the
      scheme-theoretic criterion and is correct in every characteristic
      (note 3 = 0 in characteristic 3, which is exactly why the Fermat cubic
      degenerates there).

Also provides the closed-form description of the 27 lines when a primitive
cube root of unity lives in the field: for each of the three ways to split
{x,y,z,t} into two unordered pairs, and for each choice of cube roots
(a,b) with a^3 = b^3 = 1, the line

    { x + a y = 0,  z + b t = 0 }        (pairing xy|zt, 9 lines)
    { x + a z = 0,  y + b t = 0 }        (pairing xz|yt, 9 lines)
    { x + a t = 0,  y + b z = 0 }        (pairing xt|yz, 9 lines)

lies on the surface, giving 27 lines when 3 | q-1.  This is used only as an
INDEPENDENT cross-check of the brute-force enumeration.
"""

from __future__ import annotations


def cubic_coeffs(pg, rows):
    """Coefficients (A,B,C,D) of F(s*u + t*v) for the Fermat cubic."""
    F = pg.F
    u, v = rows
    cube = lambda x: F.mul(F.mul(x, x), x)
    A = 0
    D = 0
    B = 0
    C = 0
    for i in range(4):
        A = F.add(A, cube(u[i]))
        D = F.add(D, cube(v[i]))
        B = F.add(B, F.mul(F.mul(u[i], u[i]), v[i]))
        C = F.add(C, F.mul(u[i], F.mul(v[i], v[i])))
    three = F.add(F.add(F.one, F.one), F.one)     # 3 in F, may be 0
    B = F.mul(three, B)
    C = F.mul(three, C)
    return (A, B, C, D)


def point_on_surface(pg, p):
    F = pg.F
    x = pg.points[p]
    s = 0
    for c in x:
        s = F.add(s, F.mul(F.mul(c, c), c))
    return s == 0


def line_on_surface_coeff(pg, line_index):
    A, B, C, D = cubic_coeffs(pg, pg.lines[line_index].rows)
    return A == 0 and B == 0 and C == 0 and D == 0


def line_on_surface_points(pg, line_index):
    return all(point_on_surface(pg, p) for p in pg.lines[line_index].points)


def surface_lines(pg, criterion="coeff"):
    """All lines of PG(3,q) lying on the Fermat cubic."""
    out = []
    for L in pg.lines:
        if criterion == "coeff":
            ok = line_on_surface_coeff(pg, L.index)
        elif criterion == "points":
            ok = line_on_surface_points(pg, L.index)
        else:
            raise ValueError(criterion)
        if ok:
            out.append(L.index)
    return out


def surface_points(pg):
    return [p for p in range(pg.npoints) if point_on_surface(pg, p)]


def is_smooth(pg):
    """The Fermat cubic is smooth iff its gradient never vanishes on the surface.

    dF/dx_i = 3 x_i^2 = (3 mod p) * x_i^2.  Over a field, x_i^2 = 0 => x_i = 0,
    so the gradient vanishes only at the origin (which is not a point) as long
    as 3 != 0.  In characteristic 3 the gradient is identically zero and the
    "surface" is a triple plane.
    """
    F = pg.F
    three = F.add(F.add(F.one, F.one), F.one)
    return three != 0


def closed_form_lines(pg):
    """The 27 lines written down by hand; a cross-check of the brute force.

    Returns the sorted list of line indices, or [] if there is no primitive
    cube root of unity in the field.
    """
    F = pg.F
    mu = F.third_roots_of_unity()
    if len(mu) != 3:
        return []
    out = []
    pairings = [
        (0, 1, 2, 3),   # x + a y = 0, z + b t = 0
        (0, 2, 1, 3),   # x + a z = 0, y + b t = 0
        (0, 3, 1, 2),   # x + a t = 0, y + b z = 0
    ]
    for (i, j, k, l) in pairings:
        for a in mu:
            for b in mu:
                # the line {x_i + a x_j = 0, x_k + b x_l = 0} is spanned by
                # the two solution vectors   -a e_i + e_j   and   -b e_k + e_l
                r0 = [0, 0, 0, 0]
                r0[i] = F.neg(a)
                r0[j] = F.one
                r1 = [0, 0, 0, 0]
                r1[k] = F.neg(b)
                r1[l] = F.one
                rows, _ = pg.rref([tuple(r0), tuple(r1)])
                assert len(rows) == 2
                out.append(pg.line_index[tuple(rows)])
    out.sort()
    assert len(set(out)) == len(out)
    return out


# ---------------------------------------------------------------------------
# calibration surface: a smooth hyperbolic quadric xy - zt = 0
# ---------------------------------------------------------------------------
# It is not a cubic; it is used only to calibrate the line-enumeration and
# line-test machinery.  A smooth quadric of rank 4 (hyperbolic) in PG(3,q) has
# exactly 2(q+1) lines, in two rulings of q+1 mutually skew lines.

def quadric_xy_zt(pg, rows):
    """Coefficients of  x*y - z*t  restricted to the line spanned by `rows`.

    Returns (a, b, c) with the restriction = a s^2 + b s t + c t^2.
    """
    F = pg.F
    u, v = rows
    def bil(i, j):
        return F.sub(F.mul(u[i], v[j]), F.mul(u[j], v[i]))   # u_i v_j - u_j v_i
    # x*y - z*t  with x = s u0 + t v0 etc.
    a = F.sub(F.mul(u[0], u[1]), F.mul(u[2], u[3]))
    c = F.sub(F.mul(v[0], v[1]), F.mul(v[2], v[3]))
    b = F.add(F.sub(F.add(F.mul(u[0], v[1]), F.mul(v[0], u[1])),
                    F.add(F.mul(u[2], v[3]), F.mul(v[2], u[3]))), F.zero)
    return (a, b, c)


def quadric_lines(pg):
    out = []
    for L in pg.lines:
        a, b, c = quadric_xy_zt(pg, L.rows)
        if a == 0 and b == 0 and c == 0:
            out.append(L.index)
    return out


# ---------------------------------------------------------------------------
# independent test for "two lines meet": 4x4 determinant of the four spanning
# vectors.  Two lines span a 2-dim space each; they meet iff their span has
# dimension 3, i.e. iff det[u, v, u', v'] == 0.
# ---------------------------------------------------------------------------

def det4(F, rows):
    m = [list(r) for r in rows]
    det = F.one
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return F.zero
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = F.neg(det)
        det = F.mul(det, m[col][col])
        inv = F.inv(m[col][col])
        for r in range(col + 1, 4):
            if m[r][col] != 0:
                f = F.mul(m[r][col], inv)
                m[r] = [F.sub(m[r][c], F.mul(f, m[col][c])) for c in range(4)]
    return det


def lines_meet_by_det(pg, l1, l2):
    rows = list(pg.lines[l1].rows) + list(pg.lines[l2].rows)
    return det4(pg.F, rows) == 0
