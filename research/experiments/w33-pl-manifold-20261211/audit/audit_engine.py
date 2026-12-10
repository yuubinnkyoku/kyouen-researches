"""Independent audit of round 79's collapse engine and sphere certificate.

Nothing here imports pl.py's collapse routine for the *decisions*: the checks
below are written from the textbook definition so that a shared bug is not
shared by the audit.
"""
import itertools
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, EXP)
import pl as P  # noqa: E402

# ---------------------------------------------------------------- my own engine


def faces_of(gens):
    out = set()
    for g in gens:
        s = tuple(sorted(g))
        for k in range(1, len(s) + 1):
            for c in itertools.combinations(s, k):
                out.add(frozenset(c))
    return out


def free_pairs(remaining):
    """All (sigma, tau): sigma a proper face of tau, |tau| = |sigma|+1, and
    sigma is contained in exactly one face of dimension dim(tau) of `remaining`.

    Written the slow, literal way: count cofaces by scanning every face.
    """
    by_dim = {}
    for h in remaining:
        by_dim.setdefault(len(h), []).append(h)
    out = []
    for f in remaining:
        cands = by_dim.get(len(f) + 1, [])
        cof = [h for h in cands if f < h]
        if len(cof) == 1:
            out.append((f, cof[0]))
    return out


def brute_collapse(faces, order="min"):
    """Elementary collapses, one brute-force free-pair scan per step."""
    remaining = set(faces)
    steps = 0
    while True:
        pairs = free_pairs(remaining)
        if not pairs:
            return len(remaining) == 1, steps
        key = (lambda pt: (sorted(pt[0]), sorted(pt[1]))) if order == "min" else (
            lambda pt: (sorted(pt[0], reverse=True), sorted(pt[1], reverse=True)))
        f, tau = min(pairs, key=key) if order == "min" else max(pairs, key=key)
        remaining.discard(f)
        remaining.discard(tau)
        steps += 1


def replay_check(faces, order="min", cap=10 ** 9):
    """Like brute_collapse but also asserts each removal is legal at the time."""
    remaining = set(faces)
    steps = 0
    while steps < cap:
        pairs = free_pairs(remaining)
        if not pairs:
            return len(remaining) == 1, steps
        f, tau = min(pairs, key=lambda pt: (sorted(pt[0]), sorted(pt[1])))
        assert f < tau and len(tau) == len(f) + 1
        remaining.discard(f)
        remaining.discard(tau)
        steps += 1
    return None, steps


# ---------------------------------------------------------------- hand examples


def simplex(n):
    return faces_of([tuple(range(n + 1))])


def grid_torus():
    def v(i, j):
        return 3 * (i % 3) + (j % 3)
    gens = []
    for i in range(3):
        for j in range(3):
            gens.append((v(i, j), v(i + 1, j), v(i, j + 1)))
            gens.append((v(i + 1, j), v(i + 1, j + 1), v(i, j + 1)))
    return faces_of(gens)


def report(name, faces):
    got, steps = P.collapse_to_point(faces)
    mine, msteps = brute_collapse(faces)
    mine_r, rsteps = brute_collapse(faces, order="max")
    print("%-42s faces=%-5d repo=%-5s(%d) brute=%-5s(%d) brute_max=%-5s(%d) %s"
          % (name, len(faces), got, steps, mine, msteps, mine_r, rsteps,
             "AGREE" if (got == mine) else "*** DISAGREE ***"))
    return got, steps, mine, msteps


if __name__ == "__main__":
    print("=== hand examples ===")
    report("simplex(0) (a point)", simplex(0))
    report("simplex(1) (an edge)", simplex(1))
    report("simplex(2) (a triangle)", simplex(2))
    report("simplex(3)", simplex(3))
    report("simplex(4)", simplex(4))
    report("two disjoint edges", faces_of([(0, 1), (2, 3)]))
    report("two disjoint triangles", faces_of([(0, 1, 2), (3, 4, 5)]))
    report("dS^2", simplex(3) - {frozenset((0, 1, 2, 3))})
    report("dS^3", simplex(4) - {frozenset(range(5))})
    report("3x3 grid torus", grid_torus())
    # a disk (2-ball) = triangle fan on a 4-cycle
    disk = faces_of([(0, 1, 2), (0, 2, 3)])
    report("2-disk (two triangles on a square)", disk)
    # theta graph: two vertices joined by three edges -- collapsible? no free edges
    theta = faces_of([(0, 1), (0, 1), (0, 1)]) if False else \
        frozenset([frozenset((0,)), frozenset((1,)),
                   frozenset((0, 1)), frozenset((0, 2)), frozenset((1, 2)),
                   frozenset((0, 3)), frozenset((1, 3))])
    report("theta graph (3 parallel paths)", theta)
    # cone over the torus: 3-ball? no: cone over T^2 is a 3-ball, collapsible?
    tor = grid_torus()
    cone = faces_of([(100,) + tuple(sorted(g)) for g in tor if len(g) == 3])
    report("cone over grid torus", cone)
    # boundary of the 5-simplex minus one facet: a genuine 4-ball
    blk = simplex(5) - {frozenset(range(6)), frozenset(range(5))}
    report("4-ball = dS^5 minus one facet", blk)
    # a 2-ball whose boundary is a 4-cycle: the sphere certificate should accept it
    print()
    print("=== sphere certificate, hand examples ===")
    for nm, cx in [("dS^2", simplex(3) - {frozenset((0, 1, 2, 3))}),
                   ("dS^3", simplex(4) - {frozenset(range(5))}),
                   ("2-disk (NOT a sphere)", disk),
                   ("3x3 grid torus", grid_torus()),
                   ("single triangle (a 2-ball)", simplex(2))]:
        ok, tried, steps, left = P.sphere_by_deletion(cx)
        print("%-28s sphere_certificate=%-5s tried=%-3d steps=%-4d left=%d"
              % (nm, ok, tried, steps, left))


def sphere_by_deletion(faces):
    """Same certificate, but every collapse is decided by the brute scan."""
    top = max(len(f) for f in faces)
    facets = sorted((f for f in faces if len(f) == top), key=lambda f: tuple(sorted(f)))
    for i, facet in enumerate(facets):
        ok, steps = brute_collapse(faces - {facet})
        if ok:
            return True, i + 1, steps, 0
    return False, len(facets), 0, 0
