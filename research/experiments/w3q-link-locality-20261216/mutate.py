"""Round 110 mutation check: gut one predicate at a time and report which tests fail.

A green suite proves nothing on its own -- round 107 and round 108 both shipped tests that
passed with their gates removed.  Run this with a mutation name; it patches ``links`` and
then runs the whole suite in the same process, so the tests import the mutated module.

    python mutate.py <name>

Exits 0 when at least one test fails, 1 when the suite is still green (a vacuous gate).
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import links as K  # noqa: E402


def _noncollinear_is_collinearity(adj, n):
    """Use the collinearity graph instead of its complement: the caps become the lines."""
    full = (1 << n) - 1
    return [adj[u] & ~(1 << u) for u in range(n)]


MUTATIONS = {
    "noncollinear_is_collinearity": (
        lambda: setattr(K, "noncollinear", _noncollinear_is_collinearity)),
    # NB: dropping the empty face is NOT a mutation -- ``group_by_size`` already
    # normalises it away, so that "mutation" is literally equivalent code.  Dropping a
    # vertex instead is a real change.
    "cliques_drop_the_smallest_vertex": (
        lambda: setattr(K, "all_cliques", lambda vertex_mask, nbr: [
            mask for mask in _ORIGINAL_CLIQUES(vertex_mask, nbr)
            if mask != (vertex_mask & -vertex_mask)])),
    "cliques_add_a_spurious_face": (
        lambda: setattr(K, "all_cliques", lambda vertex_mask, nbr: (
            _ORIGINAL_CLIQUES(vertex_mask, nbr) + [vertex_mask]))),
    "sphere_defect_always_none": (
        lambda: setattr(K, "sphere_defect", lambda levels, rows, expected: None)),
    "sphere_defect_always_defect": (
        lambda: setattr(K, "sphere_defect", lambda levels, rows, expected: "mutant")),
    "collapse_deletes_everything": (
        lambda: setattr(K, "collapse", lambda levels, limit=None: [])),
    "link_ignores_the_face": (
        lambda: setattr(K, "link_delta", lambda face, nbr, n: K.clique_complex(
            (1 << n) - 1, nbr))),
    "rank_f2_is_always_one": (
        lambda: setattr(K, "rank_f2", lambda columns: 1)),
}

_ORIGINAL_CLIQUES = K.all_cliques


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in MUTATIONS:
        print("usage: mutate.py {%s}" % "|".join(sorted(MUTATIONS)))
        return 2
    name = sys.argv[1]
    MUTATIONS[name]()
    suite = unittest.defaultTestLoader.discover(HERE, pattern="test_*.py")
    result = unittest.TextTestRunner(verbosity=0, stream=open(os.devnull, "w")).run(suite)
    bad = len(result.failures) + len(result.errors)
    print("%-32s failures %d  %s" % (name, bad, "OK (gate is driven)" if bad else
                                     "VACUOUS (suite still green)"))
    for test, _trace in (result.failures + result.errors)[:4]:
        print("    ", test)
    return 0 if bad else 1


if __name__ == "__main__":
    sys.exit(main())
