"""The involutions outside PSp(4,7): can a similitude of multiplier -1 fix a 3-ovoid?

K1741 closes every prime-order class *inside* PSp(4,7) and flags one boundary:
PGSp(4,7)/PSp(4,7) = Z/2, so odd-order elements automatically lie in PSp, but
involutions in the outer coset are a separate case that K1714 did not cover.
This script settles it.

GEOMETRY OF THE OUTER INVOLUTION.  Let g in GSp(4,7) satisfy g^2 = 1 and
g^T B g = -B.  Then g is semisimple with eigenvalues +1 and -1.  For u, v both
in V_+ (or both in V_-) we get B(u,v) = -B(gu,gv) = -B(u,v), so B(u,v) = 0:
both eigenspaces are totally isotropic.  B cannot vanish on V_+ x V_- (it would
be degenerate on the whole space), and dim V_+ = dim V_- = 2, so
V = V_+ (+) V_- is a pair of complementary Lagrangians.  Hence P(V_+) and
P(V_-) are *isotropic lines* of W(3,7) -- unlike the inner case, where V_+ and
V_- are hyperbolic 2-spaces and the two lines are non-isotropic (K1610).  All
such pairs are isometric by Witt, so there is a single outer involution class.

The sixteen fixed points are exactly the two 8-point lines P(V_+) and P(V_-).
Both are lines of the geometry, so a 3-ovoid meets each in exactly 3 points and
therefore contains exactly f = 6 fixed points; 150 - 6 = 144 is a union of 72
pairs, consistent so far.  Existence is a finite question, and the orbit
quotient of K1739 answers it: g permutes the points and the isotropic lines, so
a g-invariant 3-ovoid is exactly a union of point orbits meeting every line
orbit in 3.

Output: output/outer_involution.json
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import quotient as Q  # noqa: E402

OUT = HERE / "output"
Q_ = 7

# eigenvalues (+1,+1,-1,-1): g^T B g = -B, g^2 = 1, g not in PSp(4,7)
OUTER = [1, 0, 0, 0,
         0, 1, 0, 0,
         0, 0, Q_ - 1, 0,
         0, 0, 0, Q_ - 1]

B = [[0] * 4 for _ in range(4)]
B[0][2] = 1
B[2][0] = Q_ - 1
B[1][3] = 1
B[3][1] = Q_ - 1


def mul(a, b):
    return [sum(a[4 * i + t] * b[4 * t + j] for t in range(4)) % Q_
            for i in range(4) for j in range(4)]


def form_of(g):
    """Return lambda with g^T B g = lambda * B, or None if not a similarity."""
    lam = None
    for i in range(4):
        for j in range(4):
            if not B[i][j]:
                continue
            x = sum(g[4 * k + i] * B[k][l] * g[4 * l + j]
                    for k in range(4) for l in range(4)) % Q_
            want = {1: 1, Q_ - 1: Q_ - 1}[B[i][j]]
            v = x * pow(want, -1, Q_) % Q_
            if lam is None:
                lam = v
            elif lam != v:
                return None
    return lam


def main():
    OUT.mkdir(exist_ok=True)
    pts, lines = Q.geometry(Q_)
    ident = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
    res = {"outer_matrix": OUTER,
           "g_squared_is_identity": mul(OUTER, OUTER) == ident,
           "similitude": form_of(OUTER)}

    # the fixed points must be two isotropic lines
    pos = {p: i for i, p in enumerate(pts)}
    lindex = {s: i for i, s in enumerate(lines)}
    pp, lp = Q.action(OUTER, pts, lines, pos, lindex, Q_)
    fixp = [i for i in range(len(pts)) if pp[i] == i]
    res["fixed_points"] = len(fixp)
    # a fixed line of the geometry is an isotropic line all of whose points
    # are fixed; the prediction is that there are exactly two, and that they
    # partition the 16 fixed points
    # lines hold point indices (see quotient.geometry), not point vectors
    fixed_lines = [li for li in range(len(lines))
                   if all(pp[p] == p for p in lines[li])]
    res["fixed_lines"] = len(fixed_lines)
    res["fixed_line_sizes"] = sorted(len(lines[li]) for li in fixed_lines)
    res["fixed_points_are_two_lines"] = (
        len(fixed_lines) == 2 and len(fixp) == 16
        and sum(len(lines[li]) for li in fixed_lines) == 16)
    res["fixed_lines_disjoint"] = (len(fixed_lines) == 2 and
                                   not (set(lines[fixed_lines[0]])
                                        & set(lines[fixed_lines[1]])))

    mod, info, geo = Q.model_for("outer-involution", OUTER, q=Q_, m=3,
                                 verbose=True, force=True)
    res["model"] = dict(nvars=mod.nvars, ncons=len(mod.cons),
                        forced=len(mod.forced),
                        trivial_fail=mod.trivial_fail,
                        order=info["order"],
                        point_orbits=info["point_orbits"],
                        line_orbits=info["line_orbits"],
                        target_size=info["target_size"],
                        lemma_impossible=info["lemma_impossible"])

    # dump it for the C enumerator
    path = OUT / "systems" / "outer_involution_points.txt"
    path.parent.mkdir(exist_ok=True)
    with open(path, "w") as fh:
        fh.write("# quotient_search system dump\n")
        fh.write(f"# cell outer-involution  side points  q {Q_}  m 3\n")
        fh.write("name outer-involution\nside points\n")
        fh.write(f"q {Q_}\nm 3\norder {info['order']}\n")
        fh.write(f"target_size {info['target_size']}\n")
        fh.write(f"nvars {mod.nvars}\nncons {len(mod.cons)}\n")
        fh.write(f"trivial_fail {1 if mod.trivial_fail else 0}\n")
        for rhs, terms in mod.cons:
            fh.write(f"c {rhs} {len(terms)} " +
                     " ".join(f"{v} {w}" for v, w in terms) + "\n")
    res["system"] = str(path.relative_to(HERE.parent.parent.parent))

    sols, stats, capped = mod.solve(node_cap=None)
    res["python_search"] = dict(solutions=len(sols), capped=capped,
                                nodes=stats["nodes"])
    res["solutions_verified"] = [
        dict(size=Q.verify_solution(geo[0], geo[1], geo[2], s, 3)[0],
             bad_lines=Q.verify_solution(geo[0], geo[1], geo[2], s, 3)[1])
        for s in sols[:5]]
    json.dump(res, open(OUT / "outer_involution.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "outer_matrix"},
                     indent=1))
    return res


if __name__ == "__main__":
    main()
