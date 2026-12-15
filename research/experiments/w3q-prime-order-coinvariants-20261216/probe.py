"""Round 102 probe: where does the Sylow5 torsion of the doily coinvariants come from?

Round 101 recorded ``Z/5`` in degrees 1 and 3 of ``doily/delta/Sylow5``.  For a cyclic
group of order ``p`` the sequence

    0 -> C^P -> C --(t-1)--> C -> C_P -> 0

is exact in every degree, so its long exact sequence forces

    0 -> coker(beta_k) -> H_k(C_P) -> ker(alpha_{k-1}) -> 0,

with ``beta = (t-1)_*`` on ``H_k(C)`` and ``alpha: H_*(C^P) -> H_*(C)``.  The round took that
decomposition for granted and concluded that ``H_*(C)`` torsion-free forces ``H_*(C_P)`` torsion-free,
so that a ``Z/5`` in the coinvariant type could only mean a defect.  **The decomposition is false**
(see K2460): a four-term degreewise exact sequence of complexes does not give a long
exact sequence through the middle group.  The probe's numbers are what they are, and
the ``Z/5`` is genuine; only the inference was wrong.

This probe prints both sides and nothing else.
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
for extra in ("w3q-type-obstruction-20261211", "w3q-torsion-type-20261211",
              "w3q-coinvariant-integral-20261211", "w3q-cylinder-les-20261211"):
    sys.path.insert(0, os.path.join(EXP, extra))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


M91 = load("round91_probe", os.path.join(EXP, "w3q-cylinder-les-20261211", "run.py"))
P = load("pairwise_probe", os.path.join(EXP, "w3q-torsion-type-20261211", "pairwise.py"))
I = load("integral_probe", os.path.join(EXP, "w3q-coinvariant-integral-20261211", "integral.py"))


def trivial_type(levels):
    """H_* of the plain complex: every cell its own orbit, no dead orbit."""
    record = M91.B.blocks(levels, [])
    return record, P.all_types(record)


def main():
    for name in ("doily", "GQ(2,4)"):
        levels, point_levels = M91.M65.board_complexes(name)
        for side, level_list in (("delta", levels), ("M", point_levels)):
            record, types = trivial_type(level_list)
            print("%s/%s plain: cells=%s" % (name, side, record["live_counts"]))
            for degree, factors, free in types:
                print("    k=%d  Z^%d + %s" % (degree, free, factors))
            group = M91.C82.board_group(name)
            found = M91.T.sylow_subgroup(group["elements"], group["n"], 5)
            gens = M91.T.generators_for(found["elements"], group["n"])
            co = M91.B.blocks(level_list, gens)
            print("%s/%s Sylow5: order=%d dead=%d live=%s"
                  % (name, side, found["order"], sum(co["dead_counts"]), co["live_counts"]))
            for degree, factors, free in P.all_types(co):
                print("    k=%d  Z^%d + %s" % (degree, free, factors))


if __name__ == "__main__":
    main()
