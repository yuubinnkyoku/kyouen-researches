"""Round 85 driver: the fixed chain complex of each cap complex, and its lattice.

For every board and both sides this builds ``C^G`` from the orbits of the cells
under the signed action, collapses it with round 84's unit-pivot engine, and
records ``H_*(C^G)``: its rank in each degree (the multiplicity of the trivial
representation, computed without a character table) and its torsion (which no
character can see and which round 84 proved absent from ``C`` itself).

Each row carries seven gates, and the gates are measurements, not assertions:

``orbit_counts``      must equal the Burnside average ``(1/|G|) sum_g F_g(d+1)``
                      of round 82's stored fixed-cell counts, degree by degree.
``liveness``          the live/dead split must agree between propagation along the
                      generators and parity of the stabiliser under the whole
                      group.
``betti``             must satisfy ``rank H_k(C^G) <= beta_k`` of round 84.  Note
                      this is vacuous on the six rows whose positive-degree ranks
                      are all zero; only the two ``W(3,3)`` rows exercise it.
``trivial_signed``    the *alternating* sum of the trivial multiplicities must
                      equal round 82's stored ``trivial_multiplicity``, which is
                      ``(1/|G|) sum_g sizes[g] * psi(g)``.
``torsion_primes``    every prime of every torsion value, not just the smallest,
                      must divide ``|G|``.
``d2``, ``rebuild``   inside ``invariant.py``.

The Euler characteristic equality inside ``invariant.py`` is *not* on this list:
it telescopes for any differential and cannot fail.
"""

import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R84 = os.path.join(EXP, "w3q-effective-homology-20261211")
R82 = os.path.join(EXP, "cap-complex-equivariant-20261209")
R65 = os.path.join(EXP, "cap-complex-morse-20261210")

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


E = _load("effective84", os.path.join(R84, "effective.py"))
M65 = _load("morse65_for85", os.path.join(R65, "morse.py"))
C82 = _load("capchar_for85", os.path.join(R82, "capchar.py"))
I = _load("invariant85", os.path.join(HERE, "invariant.py"))


# ------------------------------------------------------------------ controls

def _mask(verts):
    out = 0
    for v in verts:
        out |= 1 << v
    return out


def _levels(facets):
    """Downward closure of a face list -> levels of bitmasks by dimension."""
    faces = set()
    for f in facets:
        ids = tuple(sorted(f))
        for r in range(1, len(ids) + 1):
            for combo in _combinations(ids, r):
                faces.add(combo)
    by_dim = {}
    for face in faces:
        by_dim.setdefault(len(face) - 1, []).append(_mask(face))
    return [sorted(by_dim.get(d, [])) for d in range(max(by_dim) + 1)]


def _combinations(items, r):
    if r == 0:
        yield ()
        return
    for i in range(len(items) - r + 1):
        for rest in _combinations(items[i + 1:], r - 1):
            yield (items[i],) + rest


CONTROLS = {
    # The edge is fixed with sign -1, so the signed fixed complex kills it.
    # Under the unsigned action this row would read [1, 1] instead of [1, 0].
    "edge_swap": ([[_mask([0]), _mask([1])], [_mask([0, 1])]], [(1, 0)]),
    "two_fixed_points": ([[_mask([0]), _mask([1])]], []),
    # The 2-cell survives, the edge orbit is the cycle, the triangle is a cone.
    "triangle_z3": (_levels([(0, 1, 2)]), [(1, 2, 0)]),
    # The rotation acts trivially on H_1 = Z, and the fixed complex sees it.
    "square_z4": (_levels([(0, 1), (1, 2), (2, 3), (0, 3)]), [(1, 2, 3, 0)]),
    "graph_triangle_z3": (_levels([(0, 1), (1, 2), (0, 2)]), [(1, 2, 0)]),
    "sphere_tet_z3": (_levels([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),
                      [(1, 2, 0, 3)]),
    "cone_z3": (_levels([(0, 1), (1, 2), (0, 2), (0, 1, 3), (1, 2, 3), (0, 2, 3)]),
                [(1, 2, 0, 3)]),
}

CONTROL_EXPECT = {
    "edge_swap": ([1, 0], [[], []]),
    "two_fixed_points": ([2], [[]]),
    "triangle_z3": ([1, 0, 0], [[], [], []]),
    "square_z4": ([1, 1], [[], []]),
    "graph_triangle_z3": ([1, 1], [[], []]),
    "sphere_tet_z3": ([1, 0, 1], [[], [], []]),
    "cone_z3": ([1, 0, 0], [[], [], []]),
}


def analyse_controls():
    out = {}
    for tag, (levels, gens) in CONTROLS.items():
        got = I.fixed_homology(levels, gens, E)
        want_betti, want_torsion = CONTROL_EXPECT[tag]
        if got["betti"] != want_betti:
            fail("control Betti mismatch", tag, got["betti"], want_betti)
        if got["torsion"] != want_torsion:
            fail("control torsion mismatch", tag, got["torsion"], want_torsion)
        out[tag] = {"betti": got["betti"], "torsion": got["torsion"],
                    "orbit_counts": got["orbit_counts"],
                    "live_orbits": got["live_orbits"],
                    "dead_orbits": got["dead_orbits"]}
    return out


# ------------------------------------------------------------- published data

def _json(path):
    with open(path, "rb") as raw:
        payload = raw.read()
    with open(path, encoding="utf-8") as handle:
        return json.load(handle), hashlib.sha256(payload).hexdigest()


def _prime_factors(value):
    """Every prime dividing ``value``, smallest first."""
    out = []
    d = 2
    while d * d <= value:
        if value % d == 0:
            out.append(d)
            while value % d == 0:
                value //= d
        d += 1
    if value > 1:
        out.append(value)
    return out


def published():
    eff, eff_sha = _json(os.path.join(R84, "output", "effective.json"))
    cha, cha_sha = _json(os.path.join(R82, "output", "characters.json"))
    return eff, eff_sha, cha, cha_sha


def burnside_orbit_counts(record, order, n_degrees):
    """``(1/|G|) sum_g F_g(d+1)`` from round 82's fixed-cell counts.

    The stored rows are indexed by simplex *size* (index 0 is the empty face and
    is always 0), so only ``n_degrees`` of them can be compared: the rows are
    truncated after their last nonzero entry and the longest one ends one
    degree past the top of the complex.
    """
    sizes = record["group"]["class_sizes"]
    fixed = record["fixed_faces_by_size"]
    if len(sizes) != len(fixed):
        fail("round 82 stored %d class sizes but %d fixed-count rows"
             % (len(sizes), len(fixed)))
    out = []
    for d in range(n_degrees):
        total = 0
        for c, row in enumerate(fixed):
            total += sizes[c] * (row[d + 1] if d + 1 < len(row) else 0)
        if total % order:
            fail("Burnside average is not an integer in degree %d" % d, total)
        out.append(total // order)
    return out


# ------------------------------------------------------------------ analysis

def analyse_board(name, effect, characters, verify_limit):
    group = C82.board_group(name)
    generators = C82.generators_for(group["elements"], group["n"])
    order = len(group["elements"])
    levels, m_levels = M65.board_complexes(name)
    out = {
        "board": name,
        "group": {"label": group["label"], "order": order,
                  "n_points": group["n"], "n_generators": len(generators)},
        "sides": {},
    }
    for side, lv in (("delta", levels), ("M", m_levels)):
        started = time.time()
        # ``verify_limit`` caps how many invariant columns are re-checked
        # against the generators; 0 means every one of them.
        got = I.fixed_homology(lv, generators, E,
                               verify_limit=verify_limit,
                               elements=group["elements"])
        elapsed = time.time() - started
        published_betti = effect["boards"]["%s/%s" % (name, side)]["betti"]
        # Round 82 keys the maximum-cap side "maxcap", not "M".
        stored_side = characters["boards"][name]["maxcap" if side == "M" else side]
        expected_orbits = burnside_orbit_counts(
            dict(stored_side, group=characters["boards"][name]["group"]), order,
            len(got["orbit_counts"]))
        if got["orbit_counts"] != expected_orbits:
            fail("orbit counts disagree with round 82's Burnside average",
                 name, side, got["orbit_counts"], expected_orbits)
        for k, rank in enumerate(got["betti"]):
            if k < len(published_betti) and rank > published_betti[k]:
                fail("trivial multiplicity exceeds the Betti number",
                     name, side, k, rank, published_betti[k])
        primes = []
        for degree, tors in enumerate(got["torsion"]):
            for value in tors:
                # Every prime of every torsion value, not just the smallest:
                # Z/30 needs 2, 3 and 5 checked separately.
                for prime in _prime_factors(value):
                    if order % prime:
                        fail("a torsion prime does not divide the group order",
                             name, side, degree, value, prime, order)
                    primes.append([degree, value, prime])
        # Round 82 stored (1/|G|) sum_g sizes[g] * psi(g) with
        # psi = sum_{k>=1} (-1)^k chi_k, which is the *alternating* sum of the
        # trivial multiplicities, not their plain sum.  On these eight rows the
        # two coincide only because every nonzero multiplicity sits in an even
        # degree; gating on the plain sum would be wrong in general.
        trivial_signed = sum((-1) ** k * got["betti"][k]
                             for k in range(1, len(got["betti"])))
        trivial_plain = sum(got["betti"][1:])
        stored = stored_side["trivial_multiplicity"]
        if trivial_signed != stored:
            fail("alternating trivial multiplicity disagrees with round 82",
                 name, side, trivial_signed, stored)
        out["sides"][side] = {
            "f_vector": [len(level) for level in lv],
            "faces": sum(len(level) for level in lv),
            "orbit_counts": got["orbit_counts"],
            "live_orbits": got["live_orbits"],
            "dead_orbits": got["dead_orbits"],
            "orbit_sizes": got["orbit_sizes"],
            "live_sizes": got["live_sizes"],
            "live_reps": got["live_reps"],
            "survivor": got["survivor"],
            "homology": I.summarise(got["homology"]),
            "betti": got["betti"],
            "torsion": got["torsion"],
            "torsion_primes": primes,
            "torsion_witness": [
                [degree, matrices] for degree, matrices in
                sorted(got["witness"].items())],
            "published_betti": published_betti,
            "trivial_signed": trivial_signed,
            "trivial_plain": trivial_plain,
            "trivial_stored": stored,
            "orbits_liveness_checked": got["orbits_liveness_checked"],
            "columns_checked": got["columns_checked"],
            "columns_total": got["columns_total"],
            "d2": [got["d2_before"], got["d2_after"]],
            "euler": got["euler"],
            "elapsed_seconds": elapsed,
        }
    return out


def _without_timings(value):
    """Drop every ``elapsed_seconds`` key, recursively."""
    if isinstance(value, dict):
        return {k: _without_timings(v) for k, v in value.items()
                if k != "elapsed_seconds"}
    if isinstance(value, list):
        return [_without_timings(v) for v in value]
    return value


def main(argv):
    path = argv[1] if len(argv) > 1 else os.path.join(HERE, "output", "invariant.json")
    verify_limit = int(argv[2]) if len(argv) > 2 else 0
    effect, effect_sha, characters, characters_sha = published()
    started = time.time()
    controls = analyse_controls()
    print("controls done in %.1fs" % (time.time() - started), file=sys.stderr, flush=True)
    rows = {}
    for name in BOARDS:
        began = time.time()
        rows[name] = analyse_board(name, effect, characters, verify_limit)
        print("%-8s done in %.1fs" % (name, time.time() - began),
              file=sys.stderr, flush=True)
    payload = {
        "round": 85,
        "what": "the fixed chain complex C^G of the cap complexes, signed action",
        "controls": controls,
        "boards": rows,
        "published": {"effective_sha256": effect_sha,
                      "characters_sha256": characters_sha},
    }
    # The digest covers the measured content only.  Timings are recorded in the
    # artifact but stripped before hashing: with them in, two identical runs
    # produce different digests and the pin is worthless.  (They did, on the
    # first attempt at this file.)
    digest = hashlib.sha256(
        json.dumps(_without_timings(payload), sort_keys=True,
                   ensure_ascii=False).encode("utf-8")).hexdigest()
    payload["digest"] = digest
    payload["elapsed_seconds"] = time.time() - started
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=1, sort_keys=True)
        handle.write("\n")
    print("digest %s -> %s" % (digest, path), file=sys.stderr, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
