"""Audit part 2: incremental engine vs brute force on random complexes,
and independent re-derivation of link verdicts on the real board."""
import itertools
import random
import sys
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, EXP)
sys.path.insert(0, HERE)
import pl as P  # noqa: E402
import audit_engine as A  # noqa: E402


def random_complex(rng, nverts=6, nfaces=3):
    gens = []
    for _ in range(nfaces):
        k = rng.randint(1, 4)
        g = tuple(sorted(rng.sample(range(nverts), min(k, nverts))))
        if g:
            gens.append(g)
    return A.faces_of(gens)


def part1_random():
    rng = random.Random(20261211)
    bad = 0
    for t in range(3000):
        cx = random_complex(rng, nverts=rng.randint(2, 6), nfaces=rng.randint(1, 4))
        g1, s1 = P.collapse_to_point(cx)
        g2, s2 = A.brute_collapse(cx)
        if (g1, s1) != (g2, s2) if g1 and g2 else g1 != g2:
            bad += 1
            print("MISMATCH", sorted(map(sorted, cx)), (g1, s1), (g2, s2))
    print("random complexes: 3000 compared, %d mismatches (verdict AND step count)" % bad)


def facets_and_sigmas():
    levels, m_levels = P.M65.board_complexes("W(3,3)")
    facets = [frozenset(P.bits(m)) for m in m_levels[6]]
    return facets, levels


def link_direct(facets, sigma):
    """lk(sigma) computed without the repo's coface index."""
    gens = set()
    for F in facets:
        if sigma <= F:
            gens.add(F - sigma)
    return A.faces_of(gens), gens


def part2_board(brute_budget):
    facets, levels = facets_and_sigmas()
    print("facets: %d distinct=%d sizes=%s"
          % (len(facets), len(set(facets)), sorted({len(f) for f in facets})))
    # independent face count of M
    allfaces = A.faces_of([tuple(sorted(F)) for F in facets])
    nonempty = {f for f in allfaces if f}
    print("independent face count of M (all dims) = %d ; minus facets = %d"
          % (len(allfaces), len(nonempty - set(facets))))
    repofaces = set(P.link_index(facets))
    print("repo coface-index key set equals independent face set:",
          repofaces == nonempty)

    # pick one sigma of each dimension
    bydim = {}
    for f in nonempty:
        bydim.setdefault(len(f), []).append(f)
    for n in sorted(bydim):
        print("  dim %d: %d faces" % (n - 1, len(bydim[n])))

    print()
    print("=== per-dimension sample: repo certificate vs brute force ===")
    rng = random.Random(7)
    plan = {5: 2, 4: 2, 3: 2, 2: 2}
    for n in sorted((k for k in bydim if k <= 5), reverse=True):
        want = plan.get(n, 0)
        sigmas = sorted(bydim[n], key=P.key)
        picks = sigmas[:1] + (rng.sample(sigmas, min(want, len(sigmas))) if want else [])
        for sigma in picks[:1 + want]:
            L, gens = link_direct(facets, sigma)
            t0 = time.time()
            ok, tried, steps, left = P.sphere_by_deletion(L)
            dt = time.time() - t0
            line = ("sigma dim %d size %d -> link dim %d, faces %d: repo ok=%s tried=%d steps=%d (%.2fs)"
                    % (n - 1, n, len(next(iter(gens))) - 1 if gens else -1,
                       len(L), ok, tried, steps, dt))
            if n <= 5 and dt < 3.0 and len(L) <= 900:
                ok2, tried2, steps2, _ = A.sphere_by_deletion(L) if hasattr(A, "sphere_by_deletion") else (None, 0, 0, 0)
                if ok2 is not None:
                    line += "  brute ok=%s tried=%d steps=%d %s" % (
                        ok2, tried2, steps2, "AGREE" if (ok, tried, steps) == (ok2, tried2, steps2) else "*** DISAGREE ***")
            print(line)


if __name__ == "__main__":
    part1_random()
    part2_board(None)
