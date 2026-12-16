"""Characteristic-2 sweep: the extra involution x -> (S + x_i) on the Fermat cubic.

For x in F_q^4 with q = 2^m, let S = sum_j x_j and y_i = S + x_i.  Then y = (J-I)x
for the all-ones matrix J, and

    F(y) = sum_i (S + x_i)^3
         = sum_i (S^3 + S^2 x_i + S x_i^2 + x_i^3)      (char 2: 3 = 1)
         = 4 S^3 + S^2 (sum x_i) + S (sum x_i^2) + F(x)
         = 0    + S^3            + S  S^2          + F(x)
         = F(x)

using sum x_i = S and sum x_i^2 = S^2 in characteristic 2.  So J-I is an
automorphism of X for EVERY q = 2^m, not only q = 4.  This module checks that
identity on concrete fields and measures its action on the 45 tritangent planes,
with odd-characteristic fields as the control (where the same algebra gives
3 S^2 x_i instead of S^2 x_i, so the identity must fail).
"""


class GF:
    """GF(2^m) as F_2[t]/(modulus); elements are ints, bit i = coefficient of t^i."""

    char = 2

    def __init__(self, m, modulus):
        self.m = m
        self.size = 1 << m
        self.modulus = modulus

    def add(self, a, b):
        return a ^ b

    def sub(self, a, b):
        return a ^ b

    def mul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & self.size:
                a ^= self.modulus
        return r

    def sq(self, a):
        return self.mul(a, a)

    def cube(self, a):
        return self.mul(self.mul(a, a), a)

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError
        out = 1
        for _ in range(self.size - 2):
            out = self.mul(out, a)
        return out

    def pow_(self, a, e):
        out = 1
        for _ in range(e):
            out = self.mul(out, a)
        return out

    def elements(self):
        return range(self.size)

    def cube_roots_of_unity(self):
        return [a for a in self.elements() if self.cube(a) == 1]

    def cube_roots_of_minus_one(self):
        # the line {x_i = z x_j, x_k = z' x_l} lies on x0^3+...+x3^3 = 0 iff
        # z^3 = -1 and z'^3 = -1.  In characteristic 2 this is z^3 = 1, which is
        # why the two sets coincide there and why using the wrong one is
        # invisible at q = 4.
        m1 = self.sub(0, 1)
        return [a for a in self.elements() if self.cube(a) == m1]


class PrimeField:
    """GF(p) for odd prime p."""

    char = None  # set per instance

    def __init__(self, p):
        self.p = p
        self.size = p
        self.char = p

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def sq(self, a):
        return self.mul(a, a)

    def cube(self, a):
        return self.mul(self.mul(a, a), a)

    def inv(self, a):
        if a % self.p == 0:
            raise ZeroDivisionError
        return pow(a, self.p - 2, self.p)

    def pow_(self, a, e):
        out = 1
        for _ in range(e):
            out = self.mul(out, a)
        return out

    def elements(self):
        return range(self.p)

    def cube_roots_of_unity(self):
        return [a for a in self.elements() if self.cube(a) == 1]

    def cube_roots_of_minus_one(self):
        m1 = self.sub(0, 1)
        return [a for a in self.elements() if self.cube(a) == m1]


def normalize(gf, v):
    for x in v:
        if x:
            c = gf.inv(x)
            return tuple(gf.mul(c, y) for y in v)
    raise ValueError("zero vector")


def dot(gf, u, p):
    s = 0
    for x, y in zip(u, p):
        s = gf.add(s, gf.mul(x, y))
    return s


def fermat(gf, p):
    s = 0
    for x in p:
        s = gf.add(s, gf.cube(x))
    return s


def span2(gf, p, r):
    out = set()
    for a in gf.elements():
        for b in gf.elements():
            v = tuple(gf.add(gf.mul(a, x), gf.mul(b, y)) for x, y in zip(p, r))
            if any(v):
                out.add(normalize(gf, v))
    return frozenset(out)


PAIRINGS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]


def fermat_lines(gf):
    roots = gf.cube_roots_of_minus_one()
    lines, tags = [], []
    for pi, ((i, j), (k, l)) in enumerate(PAIRINGS):
        for z in roots:
            for zp in roots:
                p1 = [0, 0, 0, 0]
                p1[i] = z
                p1[j] = 1
                p2 = [0, 0, 0, 0]
                p2[k] = zp
                p2[l] = 1
                lines.append(span2(gf, tuple(p1), tuple(p2)))
                tags.append(pi)
    return lines, tags


def null_vector(gf, rows_in):
    """A nonzero u annihilating every row, by Gaussian elimination on k x 4.

    Passing two points would span only the line joining them; the plane carrying
    two lines that meet at p needs the three points p, q, r, because p is not in
    the span of q and r.
    """
    rows = [list(r) for r in rows_in]
    k = len(rows)
    pivots = []
    row = 0
    for col in range(4):
        sel = None
        for rr in range(row, k):
            if rows[rr][col]:
                sel = rr
                break
        if sel is None:
            continue
        rows[row], rows[sel] = rows[sel], rows[row]
        c = gf.inv(rows[row][col])
        rows[row] = [gf.mul(c, x) for x in rows[row]]
        for rr in range(k):
            if rr != row and rows[rr][col]:
                f = rows[rr][col]
                rows[rr] = [gf.sub(rows[rr][i], gf.mul(f, rows[row][i]))
                            for i in range(4)]
        pivots.append(col)
        row += 1
        if row == k:
            break
    free = [c for c in range(4) if c not in pivots]
    if not free:
        raise ValueError("no nonzero solution")
    f = free[0]
    u = [0, 0, 0, 0]
    u[f] = 1
    for rr, pc in enumerate(pivots):
        # row rr reads: u[pc] + rows[rr][f]*u[f] = 0
        u[pc] = gf.sub(0, rows[rr][f])
    return tuple(u)


def tritangent_planes(gf, lines, tags):
    """Planes carrying 3 of the 27 lines, from the intersecting pairs."""
    seen = {}
    for a in range(len(lines)):
        for b in range(a + 1, len(lines)):
            inter = lines[a] & lines[b]
            if not inter:
                continue
            p = next(iter(inter))
            q = next(x for x in lines[a] if x != p)
            r = next(x for x in lines[b] if x != p)
            u = normalize(gf, null_vector(gf, [p, q, r]))
            if u in seen:
                continue
            idx = [k for k, L in enumerate(lines)
                   if all(dot(gf, u, z) == 0 for z in L)]
            if len(idx) == 3:
                seen[u] = idx
    return seen


def star(planes, lines):
    out = {}
    for u, idx in planes.items():
        common = set(lines[idx[0]]) & set(lines[idx[1]]) & set(lines[idx[2]])
        out[u] = bool(common)
    return out


def push_jmi(gf, u):
    """Apply J-I to a covector.

    In characteristic 2, (J-I)^2 = J^2 - 2J + I = 0 - 0 + I, so J-I is an
    involution, and it is symmetric; hence inverse transpose = itself.
    """
    s = 0
    for x in u:
        s = gf.add(s, x)
    return normalize(gf, tuple(gf.add(s, x) for x in u))


def weight(u):
    return sum(1 for x in u if x)


def sweep(gf, label, test_identity_points=True):
    lines, tags = fermat_lines(gf)
    planes = tritangent_planes(gf, lines, tags)
    stars = star(planes, lines)
    wt, cls = {}, {}
    for u, idx in planes.items():
        wt[weight(u)] = wt.get(weight(u), 0) + 1
        cls[u] = "same" if len(set(tags[k] for k in idx)) == 1 else "three"

    identity_ok, tested, bad = None, 0, 0
    sampled = False
    if test_identity_points:
        vectors = []
        for a in gf.elements():
            for b in gf.elements():
                for c in gf.elements():
                    for d in gf.elements():
                        if any((a, b, c, d)):
                            vectors.append((a, b, c, d))
    else:
        # q^4 is too large to walk; test a deterministic prefix instead
        sampled = True
        n = min(4096, gf.size ** 4 - 1)
        vectors = []
        for i in range(1, n + 1):
            x = i
            v = []
            for _ in range(4):
                v.append(x % gf.size)
                x //= gf.size
            vectors.append(tuple(v))
    for v in vectors:
        tested += 1
        s = 0
        for x in v:
            s = gf.add(s, x)
        w = tuple(gf.add(s, x) for x in v)
        if fermat(gf, v) != fermat(gf, w):
            bad += 1
    identity_ok = bad == 0

    moved, outside = {}, 0
    for u in planes:
        v = push_jmi(gf, u)
        if v not in planes:
            outside += 1
            continue
        moved[(cls[u], cls[v])] = moved.get((cls[u], cls[v]), 0) + 1

    return {
        "label": label,
        "q": gf.size,
        "char": gf.char,
        "cube_roots_of_unity": len(gf.cube_roots_of_unity()),
        "fermat_lines": len(set(lines)),
        "tritangent_planes": len(planes),
        "section_all_concurrent": all(stars.values()),
        "triangles": sum(1 for v in stars.values() if not v),
        "weight_split": {str(k): v for k, v in sorted(wt.items())},
        "same_pairing": sum(1 for u in planes if cls[u] == "same"),
        "jmi_identity_holds": identity_ok,
        "identity_points_tested": tested,
        "identity_sampled": sampled,
        "identity_violations": bad,
        "jmi_stays_in_planes": outside == 0,
        "moved": {f"{a}->{b}": n for (a, b), n in sorted(moved.items())},
        "crossings": sum(n for (a, b), n in moved.items() if a != b),
    }


CHAR2_FIELDS = [("GF(4)", GF(2, 0b111)), ("GF(16)", GF(4, 0b10011)),
                ("GF(64)", GF(6, 0b1000011))]
ODD_FIELDS = [("GF(7)", PrimeField(7)), ("GF(13)", PrimeField(13))]
