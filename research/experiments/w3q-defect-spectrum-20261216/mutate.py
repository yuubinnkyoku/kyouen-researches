"""Mutation check: every gate in ``defect.py`` must be driven by a failing test.

Each mutation rewrites ``defect.py`` in one place, writes the result as
``_mutant_module.py`` and re-runs the test suite with ``DEFECT_MODULE`` pointing at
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
    ("facets read off the top level only (the impurity bug)",
     "    faces = face_set(levels)\n    out = []",
     "    return list(levels[-1])\n    faces = face_set(levels)\n    out = []"),
    ("group action replaced by the identity",
     "    out = 0\n    rest = mask",
     "    return mask\n    out = 0\n    rest = mask"),
    ("impurity contradiction forced false",
     '            "contradiction": degree >= 0 and not link}',
     '            "contradiction": False}'),
    ("required degree shifted by one",
     "    degree = top - size\n",
     "    degree = top - size + 1\n"),
    ("independent alpha search returns every vertex",
     "    expand(full, 0)\n    return best",
     "    expand(full, 0)\n    return n"),
    ("Mayer-Vietoris intersection measured as Y",
     '        entry["betti_f2_meet"] = LK.betti_f2(generated(meet))',
     '        entry["betti_f2_meet"] = LK.betti_f2(Y)'),
    ("defect forced empty",
     '    defect = [face for face in facets if face.bit_count() < alpha]',
     '    defect = []'),
    ("Y replaced by the empty complex",
     "    Y = generated(defect) if defect else [[]]",
     "    Y = [[]]"),
    ("orbit list replaced by singletons",
     "        orbit = {apply_mask(perm, mask) for perm in elements} & left",
     "        orbit = {mask}"),
    ("profile counts the cap's own points too",
     "        if cap >> vertex & 1:\n            continue\n        out[collinear[vertex]] |= 1 << vertex",
     "        out[collinear[vertex]] |= 1 << vertex"),
    ("non-isotropic test asks for a plane",
     "        if rank(vectors) != 2:",
     "        if rank(vectors) != 3:"),
    ("triad perp is the triad itself",
     "        triads[mask] = sum(1 << where[duad]\n                           for duad in itertools.combinations(complement, 2))",
     "        triads[mask] = mask"),
    ("Mayer-Vietoris drops the Y term",
     "        predicted = meet[k - 1] - m[k - 1] - y[k - 1]",
     "        predicted = meet[k - 1] - m[k - 1]"),
    ("minimal maximal cap read off alpha",
     '        "minimal_maximal_cap": min((f.bit_count() for f in facets), default=0),',
     '        "minimal_maximal_cap": alpha,'),
    ("symplectic rank always full",
     "            pivot += 1\n        return pivot",
     "            pivot += 1\n        return 4"),
]


def run_one(name, old, new, source):
    if source.count(old) != 1:
        return {"mutation": name, "status": "PATTERN NOT UNIQUE (%d)" % source.count(old)}
    with open(MUTANT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(source.replace(old, new))
    # Two boards carry every gate and keep each mutant run to about half a minute;
    # the artifact itself is always built from all four.
    env = dict(os.environ, DEFECT_MODULE="_mutant_module",
               DEFECT_BOARDS="doily|W(3,3)")
    try:
        proc = subprocess.run([sys.executable, "-m", "unittest", "test_defect"],
                              cwd=HERE, env=env, capture_output=True, text=True,
                              timeout=240)
    except subprocess.TimeoutExpired:
        entry = {"mutation": name, "status": "TIMEOUT", "failing_tests": [],
                 "exit": None}
        print(json.dumps(entry, ensure_ascii=False), flush=True)
        return entry
    failed = re.findall(r"^(?:FAIL|ERROR): (\S+)", proc.stderr, re.M)
    entry = {"mutation": name,
             "status": "DRIVEN" if proc.returncode else "NOT DRIVEN",
             "failing_tests": sorted(set(failed)),
             "exit": proc.returncode}
    print(json.dumps(entry, ensure_ascii=False), flush=True)
    return entry


def main():
    with open(os.path.join(HERE, "defect.py"), encoding="utf-8") as handle:
        source = handle.read()
    log = [run_one(name, old, new, source) for name, old, new in MUTATIONS]
    if os.path.exists(MUTANT):
        os.remove(MUTANT)
    with open(os.path.join(HERE, "mutation.log"), "w", encoding="utf-8",
              newline="\n") as handle:
        for entry in log:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    driven = sum(1 for entry in log if entry["status"] == "DRIVEN")
    print("driven %d/%d" % (driven, len(log)))
    return 0 if driven == len(log) else 1


if __name__ == "__main__":
    sys.exit(main())
