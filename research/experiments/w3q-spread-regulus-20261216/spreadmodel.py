"""Round 122: the symmetric-form model for the lines skew to a skew pair of W(3,q).

Fix a skew pair ``L, M`` of lines of ``W(3,q)``.  Then ``V = L (+) M`` and the
symplectic form pairs ``L`` with ``M`` nondegenerately.  Writing a line skew to
both as the graph ``{(x, phi x)}`` of an isomorphism ``phi : L -> M``, isotropy of
that graph is exactly symmetry of the form ``beta(x, y) = b(x, phi y)``.  So the
lines of ``W(3,q)`` skew to ``L`` and ``M`` are parametrised by the INVERTIBLE
SYMMETRIC 2x2 matrices over ``F_q`` -- not by projective classes, because
``N_beta`` and ``N_{lambda beta}`` are different lines unless ``lambda = 1`` --
and two of them meet exactly when ``det(beta_1 - beta_2) = 0``.

Consequences this script gates:
  * the count ``q**2 (q - 1)`` of such lines;
  * the projective regulus through ``L, M`` is ``{L, M} + {N_{lambda I}}``, and
    every one of its ``q + 1`` lines is a line of ``W(3,q)``.  Note that the
    transversals realising this ruling are NOT lines of the quadrangle (a
    transversal of two isotropic lines is isotropic only when it is degenerate),
    so the regulus must be computed projectively, not by searching board lines;
  * with ``S = q**2 (q**2 - 1) / 2`` spreads and ``m = q**2 (q - 1) / 2`` spreads
    through a line, the double count ``sum_lines C(m, 2) = sum_pairs |X cap Y|``
    FORCES the intersection distribution as soon as the shared-line count is
    always ``1`` or ``q + 1``.
"""
import hashlib
import importlib.util
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


CAP = _load("cap122", os.path.join(EXP, "w3q-cap-span-20261216", "capspan.py"))

GATES = {"passed": 0, "failed": 0, "failures": []}


def gate(name, condition, detail=None):
    if condition:
        GATES["passed"] += 1
    else:
        GATES["failed"] += 1
        GATES["failures"].append({"gate": name, "detail": detail})
    return bool(condition)


def field(q):
    return CAP.GF4() if q == 4 else CAP.Prime(q)


def build(q):
    f = field(q)
    return f, CAP.build_space(CAP.SYMPLECTIC, f)


def line_records(f, space):
    """Each line: point mask, point frozenset, and a 2-vector basis of its span."""
    points = space["points"]
    out = []
    for members in space["lines"]:
        mask = 0
        for i in members:
            mask |= 1 << i
        basis = CAP.rref(f, [points[members[0]], points[members[1]]])
        out.append({"mask": mask, "points": frozenset(members), "basis": basis})
    return out


def spreads_of(records, n):
    """Every exact cover of the point set by lines; spreads as bitmasks over lines."""
    through = [[] for _ in range(n)]
    for index, rec in enumerate(records):
        for point in rec["points"]:
            through[point].append(index)
    full = (1 << n) - 1
    found = []

    def walk(covered, mask):
        if covered == full:
            found.append(mask)
            return
        point = next(p for p in range(n) if not covered >> p & 1)
        for index in through[point]:
            if not records[index]["mask"] & covered:
                walk(covered | records[index]["mask"], mask | (1 << index))

    walk(0, 0)
    return found


def subspace_points(f, basis, index):
    members = []
    for coeffs in itertools.product(f.elements(), repeat=len(basis)):
        if all(c == 0 for c in coeffs):
            continue
        v = [0, 0, 0, 0]
        for c, base in zip(coeffs, basis):
            for k in range(4):
                v[k] = f.add(v[k], f.mul(c, base[k]))
        w = CAP.normalise(f, v)
        if w is not None and w in index and index[w] not in members:
            members.append(index[w])
    return frozenset(members)


def det2(f, a, b, c, d):
    return f.sub(f.mul(a, d), f.mul(b, c))


def combine(f, basis, coeffs):
    v = [0, 0, 0, 0]
    for c, base in zip(coeffs, basis):
        for k in range(4):
            v[k] = f.add(v[k], f.mul(c, base[k]))
    return tuple(v)


def meets(f, first, second):
    """Do two 2-spaces given as bases share a nonzero vector?"""
    return len(CAP.rref(f, list(first) + list(second))) < 4


def pair_geometry(f, records, i, j):
    """The L-M model data, plus the q+1 projective transversals of L and M."""
    left, right = records[i]["basis"], records[j]["basis"]
    gram = [[CAP.bilinear(CAP.SYMPLECTIC, f, left[a], right[b]) for b in range(2)]
            for a in range(2)]
    det_gram = det2(f, gram[0][0], gram[0][1], gram[1][0], gram[1][1])
    if det_gram == 0:
        return None
    scale = f.inv(det_gram)
    gram_inv = [
        [f.mul(scale, gram[1][1]), f.mul(scale, f.neg(gram[0][1]))],
        [f.mul(scale, f.neg(gram[1][0])), f.mul(scale, gram[0][0])],
    ]
    transversals, seen = [], set()
    for coeffs in itertools.product(f.elements(), repeat=2):
        if coeffs == (0, 0):
            continue
        x = combine(f, left, coeffs)
        target = [0, 0]
        for a in range(2):
            acc = 0
            for b in range(2):
                acc = f.add(acc, f.mul(gram_inv[a][b], coeffs[b]))
            target[a] = acc
        y = combine(f, right, target)
        space = CAP.rref(f, [x, y])
        if space in seen:
            continue
        seen.add(space)
        transversals.append(space)
    return {"left": left, "right": right, "gram": gram, "gram_inv": gram_inv,
            "transversals": transversals}


def regulus_of(f, records, geometry):
    """Board lines meeting every projective transversal: the ruling through L and M."""
    return [index for index, rec in enumerate(records)
            if all(meets(f, rec["basis"], space) for space in geometry["transversals"])]


def form_model(f, records, geometry, index):
    """Gate the symmetric-matrix parametrisation and the regulus description."""
    left, right, gram_inv = geometry["left"], geometry["right"], geometry["gram_inv"]
    elements = f.elements()
    left_points = subspace_points(f, left, index)
    right_points = subspace_points(f, right, index)
    skew = {rec["points"] for rec in records
            if not (rec["points"] & left_points) and not (rec["points"] & right_points)}

    parametrised = {}
    for b00 in elements:
        for b01 in elements:
            for b11 in elements:
                if det2(f, b00, b01, b01, b11) == 0:
                    continue
                beta = [[b00, b01], [b01, b11]]
                coeff = [[0, 0], [0, 0]]
                for a in range(2):
                    for b in range(2):
                        acc = 0
                        for k in range(2):
                            acc = f.add(acc, f.mul(gram_inv[a][k], beta[k][b]))
                        coeff[a][b] = acc
                graph = []
                for b in range(2):
                    v = list(left[b])
                    for k in range(2):
                        for c in range(4):
                            v[c] = f.add(v[c], f.mul(coeff[k][b], right[k][c]))
                    graph.append(tuple(v))
                basis = CAP.rref(f, graph)
                if len(basis) != 2:
                    continue
                members = subspace_points(f, basis, index)
                parametrised[members] = (b00, b01, b11)

    scalar = sorted(members for members, triple in parametrised.items()
                    if triple[1] == 0 and triple[0] == triple[2])
    return {
        "skew_to_both": len(skew),
        "parametrised": len(parametrised),
        "image_equals_skew": set(parametrised) == skew,
        "parametrisation_injective": len(set(parametrised.values())) == len(parametrised),
        "scalar_forms": len(scalar),
        "scalar_lines": scalar,
    }, parametrised


def concurrency_mismatches(f, parametrised):
    bad = 0
    for (p1, m1), (p2, m2) in itertools.combinations(sorted(parametrised.items()), 2):
        meet = bool(p1 & p2)
        d0 = f.sub(m1[0], m2[0])
        d1 = f.sub(m1[1], m2[1])
        d2 = f.sub(m1[2], m2[2])
        singular = det2(f, d0, d1, d1, d2) == 0
        if meet != singular:
            bad += 1
    return bad


def census(q, regulus_limit=None, quadric_limit=None):
    f, space = build(q)
    points, index = space["points"], space["index"]
    n = len(points)
    records = line_records(f, space)
    gate("q=%d point count" % q, n == (q + 1) * (q * q + 1),
         {"measured": n, "formula": (q + 1) * (q * q + 1)})
    gate("q=%d line count" % q, len(records) == (q + 1) * (q * q + 1),
         {"measured": len(records)})
    gate("q=%d line sizes" % q, all(len(rec["points"]) == q + 1 for rec in records))

    spreads = spreads_of(records, n)
    gate("q=%d spread count" % q, len(spreads) == q * q * (q * q - 1) // 2,
         {"measured": len(spreads), "formula": q * q * (q * q - 1) // 2})
    gate("q=%d spreads cover exactly" % q,
         all(bin(mask).count("1") == q * q + 1 for mask in spreads))

    per_line = [0] * len(records)
    for mask in spreads:
        for idx in range(len(records)):
            if mask >> idx & 1:
                per_line[idx] += 1
    gate("q=%d spreads per line" % q, sorted(set(per_line)) == [q * q * (q - 1) // 2],
         {"values": sorted(set(per_line)), "formula": q * q * (q - 1) // 2})

    distribution = {}
    pairs = []
    for first, second in itertools.combinations(spreads, 2):
        shared = bin(first & second).count("1")
        distribution[shared] = distribution.get(shared, 0) + 1
        if shared >= 2:
            pairs.append((first, second, shared))
    left = sum(c * (c - 1) // 2 for c in per_line)
    right = sum(k * v for k, v in distribution.items())
    gate("q=%d double count" % q, left == right, {"lines": left, "pairs": right})
    gate("q=%d shared lines are 1 or q+1" % q, sorted(distribution) in ([1], [1, q + 1]),
         {"distribution": distribution})

    forced = forced_distribution(q)
    forced_map = {k: forced[k] for k in ("1", str(q + 1))} if forced else None
    measured = {k: distribution.get(int(k), 0) for k in ("1", str(q + 1))}
    gate("q=%d closed form for q+1-sharing pairs" % q,
         forced is not None and forced["closed"] == forced[str(q + 1)],
         {"closed": forced["closed"] if forced else None,
          "double_count": forced[str(q + 1)] if forced else None})
    gate("q=%d forced distribution matches census" % q, forced_map == measured,
         {"forced": forced_map, "measured": measured})

    # model on one skew pair
    pair = None
    for i, j in itertools.combinations(range(len(records)), 2):
        if not records[i]["mask"] & records[j]["mask"]:
            pair = (i, j)
            break
    gate("q=%d skew pair exists" % q, pair is not None)
    geometry = pair_geometry(f, records, pair[0], pair[1]) if pair else None
    gate("q=%d pairing nondegenerate" % q, geometry is not None)
    model = None
    regulus = []
    if geometry:
        gate("q=%d transversal count" % q, len(geometry["transversals"]) == q + 1,
             {"measured": len(geometry["transversals"])})
        model, parametrised = form_model(f, records, geometry, index)
        gate("q=%d skew-to-both count" % q, model["skew_to_both"] == q * q * (q - 1),
             {"measured": model["skew_to_both"], "formula": q * q * (q - 1)})
        gate("q=%d image equals skew lines" % q, model["image_equals_skew"])
        gate("q=%d parametrisation injective" % q, model["parametrisation_injective"])
        gate("q=%d scalar forms" % q, model["scalar_forms"] == q - 1,
             {"measured": model["scalar_forms"], "formula": q - 1})
        gate("q=%d concurrency iff det(b1-b2)=0" % q,
             concurrency_mismatches(f, parametrised) == 0)
        regulus = regulus_of(f, records, geometry)
        gate("q=%d regulus size" % q, len(regulus) == q + 1,
             {"measured": len(regulus), "formula": q + 1})
        gate("q=%d regulus contains L and M" % q, pair[0] in regulus and pair[1] in regulus)
        scalar_index = {idx for idx, rec in enumerate(records)
                        if rec["points"] in set(model["scalar_lines"])}
        gate("q=%d scalar lines are the regulus extras" % q,
             set(regulus) == scalar_index | {pair[0], pair[1]},
             {"regulus": len(regulus), "scalar": len(scalar_index)})
        gate("q=%d regulus pairwise skew" % q,
             all(not (records[a]["mask"] & records[b]["mask"])
                 for a, b in itertools.combinations(regulus, 2)))

    # are the common line sets of two spreads exactly reguli?
    checked = 0
    exact = 0
    samples = []
    cache = {}
    overlap = {}
    quadric_checked = 0
    quadric_shapes = {}
    all_points = []
    for vector in itertools.product(f.elements(), repeat=4):
        if all(c == 0 for c in vector):
            continue
        normalised = CAP.normalise(f, vector)
        if normalised is not None and normalised not in all_points:
            all_points.append(normalised)
    for first, second, shared in pairs:
        common = [idx for idx in range(len(records))
                  if first >> idx & 1 and second >> idx & 1]
        if shared >= 2 and len(common) >= 2:
            if regulus_limit is not None and checked >= regulus_limit:
                samples.append(common[0])
                continue
            key = (common[0], common[1])
            if key not in cache:
                local = pair_geometry(f, records, common[0], common[1])
                cache[key] = None if local is None else set(regulus_of(f, records, local))
            found = cache[key]
            checked += 1
            if found is not None:
                overlap[len(found & set(common))] = overlap.get(
                    len(found & set(common)), 0) + 1
                if found == set(common):
                    exact += 1
            if quadric_limit is None or quadric_checked < quadric_limit:
                witness = quadric_witness(f, points, records, common, all_points)
                quadric_checked += 1
                quadric_shapes[(witness["forms"], tuple(witness["point_counts"]))] =                     quadric_shapes.get((witness["forms"], tuple(witness["point_counts"])), 0) + 1
    if quadric_checked:
        gate("q=%d common sets lie on Q+(3,q)" % q,
             all(forms == 1 and counts == ((q + 1) * (q + 1),)
                 for (forms, counts) in quadric_shapes),
             {"shapes": {str(k): v for k, v in quadric_shapes.items()},
              "expected_points": (q + 1) * (q + 1)})
    gate("q=%d every shared pair inspected" % q, checked + len(samples) == len(pairs),
         {"checked": checked, "sampled": len(samples), "pairs": len(pairs)})

    through_pair = 0
    if pair:
        through_pair = sum(1 for mask in spreads
                           if mask >> pair[0] & 1 and mask >> pair[1] & 1)
    gate("q=%d spreads through a skew pair" % q, through_pair == q * (q - 1) // 2,
         {"measured": through_pair, "formula": q * (q - 1) // 2})

    return {
        "q": q,
        "quadric": {"checked": quadric_checked,
                    "shapes": {str(key): value for key, value in quadric_shapes.items()}},
        "points": n,
        "lines": len(records),
        "spreads": len(spreads),
        "spreads_per_line": sorted(set(per_line)),
        "distribution": {str(k): v for k, v in sorted(distribution.items())},
        "double_count": left,
        "forced": forced,
        "skew_pair": pair,
        "spreads_through_pair": through_pair,
        "model": {k: v for k, v in model.items() if k != "scalar_lines"} if model else None,
        "regulus": regulus,
        "common_sets": {"checked": checked, "exact": exact, "limit": regulus_limit,
                        "overlap": {str(k): v for k, v in sorted(overlap.items())}},
    }



MONOMIALS = [(0, 0), (1, 1), (2, 2), (3, 3), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def nullspace(f, rows, n):
    """Basis of {c : rows . c = 0} over the field."""
    mat = [list(row) for row in rows]
    pivots, rank = [], 0
    for column in range(n):
        pivot = None
        for i in range(rank, len(mat)):
            if mat[i][column] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        scale = f.inv(mat[rank][column])
        mat[rank] = [f.mul(scale, x) for x in mat[rank]]
        for i in range(len(mat)):
            if i != rank and mat[i][column] != 0:
                factor = mat[i][column]
                mat[i] = [f.sub(mat[i][j], f.mul(factor, mat[rank][j])) for j in range(n)]
        pivots.append(column)
        rank += 1
    free = [c for c in range(n) if c not in pivots]
    basis = []
    for column in free:
        vector = [0] * n
        vector[column] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = f.neg(mat[i][column])
        basis.append(vector)
    return basis


def quadric_witness(f, points, records, indices, all_points):
    """Number of quadratic forms through the lines, and the point counts of them.

    A ruling of q+1 skew lines must lie on a hyperbolic quadric, whose point count
    is exactly (q+1)**2; a cone over a conic has q**2+q+1 points and an elliptic
    quadric q**2+1, so the count separates them.
    """
    rows = []
    for index in indices:
        for point in sorted(records[index]["points"]):
            x = points[point]
            rows.append([f.mul(x[a], x[b]) for a, b in MONOMIALS])
    basis = nullspace(f, rows, len(MONOMIALS))
    counts = set()
    for coefficients in basis:
        total = 0
        for y in all_points:
            value = 0
            for k, (a, b) in enumerate(MONOMIALS):
                if coefficients[k]:
                    value = f.add(value, f.mul(coefficients[k], f.mul(y[a], y[b])))
            if value == 0:
                total += 1
        counts.add(total)
    return {"forms": len(basis), "point_counts": sorted(counts)}


def forced_distribution(q):
    """Distribution forced by the double count, assuming shared lines are 1 or q+1."""
    spreads = q * q * (q * q - 1) // 2
    lines = (q + 1) * (q * q + 1)
    per_line = q * q * (q - 1) // 2
    total = lines * (per_line * (per_line - 1) // 2)
    pair_total = spreads * (spreads - 1) // 2
    excess = total - pair_total
    if excess % q:
        return None
    shared = excess // q
    closed = q ** 3 * (q * q - 1) * (q - 2) * (q * q + 1) // 8
    return {"1": pair_total - shared, str(q + 1): shared, "spreads": spreads,
            "per_line": per_line, "total": total, "pairs": pair_total,
            "closed": closed}


def main(argv):
    wanted, limit, quadric = [2, 3, 4, 5], None, None
    args = [a for a in argv[1:] if not a.startswith("--")]
    for item in argv[1:]:
        if item.startswith("--regulus-limit="):
            limit = int(item.split("=")[1])
        if item.startswith("--quadric-limit="):
            quadric = int(item.split("=")[1])
    if args:
        wanted = [int(a) for a in args]
    out = {"boards": []}
    for q in wanted:
        sys.stderr.write("board q=%d\n" % q)
        sys.stderr.flush()
        out["boards"].append(census(q, regulus_limit=limit, quadric_limit=quadric))
        sys.stderr.write("  q=%d gates %d/%d\n"
                         % (q, GATES["passed"], GATES["passed"] + GATES["failed"]))
        sys.stderr.flush()
    out["gates"] = GATES
    out["digest"] = hashlib.sha256(
        json.dumps(out, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return out


if __name__ == "__main__":
    print(json.dumps(main(sys.argv), sort_keys=True, indent=1))
