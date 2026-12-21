"""Mutation run: kill every gate except (3), and scramble row["q_sizes"].

If the shipped suite still passes, then gates (1),(2),(4),(5),(6),(7) are never
exercised in their failing direction and test_q_orders_are_stabiliser_orders
does not look at the values it claims to check.
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
os.chdir(HERE)
import test_twist as TT  # noqa: E402

T = TT.T
KEEP = {"stab_order", "psi_dead_orbit_has_no_witness", "psi_live_orbit_has_witness"}
original_gates = T.gates_eps
original_row = T.row_for


def gates_without_checks(record, order, complexes, meta, elements, eps):
    out = original_gates(record, order, complexes, meta, elements, eps)
    return {"failures": [f for f in out["failures"] if f[0] in KEEP],
            "scanned_orbits": out["scanned_orbits"],
            "scanned_dead": out["scanned_dead"],
            "torsion_euler_homology": out["torsion_euler_homology"],
            "torsion_euler_chain": out["torsion_euler_chain"]}


def row_with_bogus_q(record, *a, **kw):
    row = original_row(record, *a, **kw)
    if "q_sizes" in row:
        row["q_sizes"] = [[1] * len(o) for o in row["q_sizes"]]
    return row


# record what the untouched gates would have said, then neuter them
T.__dict__["gates_eps"] = gates_without_checks
T.__dict__["row_for"] = row_with_bogus_q
TT.row_for = row_with_bogus_q

if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(TT)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    print("MUTANT: gates (1),(2),(4),(5),(6),(7) removed; q_sizes replaced by 1s")
    print("failures:", len(result.failures), "errors:", len(result.errors),
          "skipped:", len(result.skipped), "run:", result.testsRun)
