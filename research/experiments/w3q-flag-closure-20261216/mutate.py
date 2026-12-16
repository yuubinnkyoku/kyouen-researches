"""Mutation check: every gate in ``run.py`` must be driven by a failing test.

Each mutation rewrites ``run.py`` in one place, writes the result as
``_mutant_module.py`` and re-runs the test suite with ``FLAG_MODULE`` pointing at
it.  A mutation that leaves the suite green is a gate no test drives, and is
reported as ``NOT DRIVEN``.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MUTANT = os.path.join(HERE, "_mutant_module.py")

MUTATIONS = [
    ("skeleton takes faces of size 3 instead of edges",
     "    for mask in levels[1]:",
     "    for mask in levels[2] if len(levels) > 2 else []:"),
    ("defect forced empty",
     "    defect = [c for c in maximal if c not in m_faces]",
     "    defect = []"),
    ("is_maximal_cap never rejects an extension",
     "        if clique | bit in faces:\n            return False",
     "        if False:\n            return False"),
    ("maximal clique list emptied",
     "    maximal = maximal_cliques(adj_m, verts_m)",
     "    maximal = []"),
    ("flag closure replaced by M itself",
     "    f_faces = face_set(F)",
     "    f_faces = m_faces"),
    ("M_is_flag forced true",
     '        "M_is_flag": not defect,',
     '        "M_is_flag": True,'),
    ("maximum-cap-is-maximal-clique check forced false",
     '        "every_maximum_cap_is_a_maximal_clique": not missing_maxcaps,',
     '        "every_maximum_cap_is_a_maximal_clique": False,'),
    ("closure face count read off M",
     '        "faces_F": len(f_faces),',
     '        "faces_F": len(m_faces),'),
    ("M's Betti numbers read off Delta",
     '        "betti_f2_M": LK.betti_f2(M),',
     '        "betti_f2_M": LK.betti_f2(delta),'),
]


def run_one(name, old, new, source):
    if source.count(old) != 1:
        return {"mutation": name, "status": "PATTERN NOT UNIQUE (%d)" % source.count(old)}
    with open(MUTANT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(source.replace(old, new))
    env = dict(os.environ, FLAG_MODULE="_mutant_module")
    proc = subprocess.run([sys.executable, "-m", "unittest", "test_flag", "-v"],
                          cwd=HERE, env=env, capture_output=True, text=True)
    failed = re.findall(r"^(?:FAIL|ERROR): (\S+)", proc.stderr, re.M)
    entry = {"mutation": name,
             "status": "DRIVEN" if proc.returncode else "NOT DRIVEN",
             "failing_tests": sorted(set(failed)),
             "exit": proc.returncode}
    print(json.dumps(entry, ensure_ascii=False), flush=True)
    return entry


def main():
    with open(os.path.join(HERE, "run.py"), encoding="utf-8") as handle:
        source = handle.read()
    log = []
    for name, old, new in MUTATIONS:
        log.append(run_one(name, old, new, source))
    if os.path.exists(MUTANT):
        os.remove(MUTANT)
    with open(os.path.join(HERE, "mutation.log"), "w", encoding="utf-8", newline="\n") as handle:
        for entry in log:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    driven = sum(1 for entry in log if entry["status"] == "DRIVEN")
    print("driven %d/%d" % (driven, len(log)))
    return 0 if driven == len(log) else 1


if __name__ == "__main__":
    sys.exit(main())
