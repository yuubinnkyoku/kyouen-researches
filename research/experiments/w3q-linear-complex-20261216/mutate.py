"""Mutation harness: does the suite actually watch the claims?

Each mutant is a single textual edit of ``linear.py``.  The whole experiment directory is
copied to a fresh temporary tree, the edit applied there, and both the test suite and the
driver are run.  A mutant counts as caught when either fails.  A mutant that survives is
either a gap in the tests or an equivalent edit; each survivor is reported with its reason.

Running in a fresh directory per mutant avoids the stale-lock problem seen when a killed run
leaves a half-written copy behind.
"""

import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TIMEOUT = 180

MUTANTS = [
    ("facets.range_short", "for v in range(top + 1)):", "for v in range(top)):",
     "drops the top vertex from the extension test"),
    ("facets.never_extend", "if any(face | (1 << v) in above for v in range(top + 1)):",
     "if False:", "calls every face a facet"),
    ("top.top_level_only", "    best = -1\n    for level in levels:",
     "    best = -1\n    for level in levels[-1:]:",
     "reads the largest vertex off the top degree only"),
    ("profile.threshold", '"linear": worst <= 1}', '"linear": worst <= 2}',
     "weakens the hypothesis to two shared vertices"),
    ("membership.inverted", "count = sum(1 for facet in facet_list if face & ~facet == 0)",
     "count = sum(1 for facet in facet_list if face & ~facet != 0)",
     "counts the facets that do not contain the face"),
    ("gluing.off_by_one", "sum(step - 1 for step in tail)", "sum(step for step in tail)",
     "drops the minus one per step"),
    ("gluing.discrete_never_fails", "        ok = True\n", "        ok = True or False\n",
     "keeps the hypothesis check as a constant"),
    ("gluing.discrete_skipped", "                if any(pair & ~earlier == 0 for earlier in facet_list[:index]):\n                    ok = False",
     "                if False:\n                    ok = True", "never reports a shared edge"),
    ("levi.connected", '"b1": edges - (len(points) + len(facet_list)) + _components(facet_list),',
     '"b1": edges - (len(points) + len(facet_list)) + 1,', "assumes one component"),
    ("levi.chi_sign", '"chi": len(points) + len(facet_list) - edges}',
     '"chi": edges - len(points) - len(facet_list)}', "flips the sign of the Euler characteristic"),
    ("homology.free_drops_image", "free = width - INT.rank_from_smith(s)",
     "free = width", "ignores the image when reading the free rank"),
    ("homology.no_torsion", "torsion = [value for value in INT.diagonal(s) if value > 1]",
     "torsion = []", "drops every torsion factor"),
    ("naive.always_disjoint", "                if sub in seen:\n                    clash = [seen[sub], face]",
     "                if False:\n                    clash = None", "never reports a clash"),
    ("ker_rank.zero", "    kernel = INT.kernel_basis(chain[degree])",
     "    return 0\n    kernel = INT.kernel_basis(chain[degree])", "claims a trivial kernel"),
    ("skeleton.constant", "    components = len({find(v) for v in range(vertices)})",
     "    components = 1", "assumes the 1-skeleton is connected"),
    ("euler.sign", "return sum((-1) ** k * len(level) for k, level in enumerate(levels))",
     "return sum(len(level) for k, level in enumerate(levels))",
     "drops the alternating sign"),
    ("random.allows_two", "if all((mask & other).bit_count() <= 1 for other in facet_list):",
     "if all((mask & other).bit_count() <= 2 for other in facet_list):",
     "lets the sample violate the hypothesis"),
    ("profile.always_linear", "worst, witness = shared, (i, j)",
     "worst, witness = min(worst, 1), (i, j)", "reports every complex as linear"),
    ("gluing.includes_first", "sum(step - 1 for step in tail)", "sum(step - 1 for step in steps)",
     "counts the first facet as a step"),
    ("gluing.no_components", "+ (components - 1)", "+ 0", "ignores the components"),
]


def main():
    with open(os.path.join(HERE, "linear.py"), encoding="utf-8") as handle:
        source = handle.read()
    results = []
    root = tempfile.mkdtemp(prefix="r119-mut-", dir=os.environ.get("TMP_ROOT") or None)
    try:
        for index, (name, old, new, note) in enumerate(MUTANTS):
            if old not in source:
                results.append({"mutant": name, "status": "stale", "note": note})
                continue
            work = os.path.join(root, "m%02d" % index)
            os.makedirs(work)
            for filename in ("linear.py", "run.py", "test_linear.py"):
                shutil.copy2(os.path.join(HERE, filename), os.path.join(work, filename))
            shutil.copytree(os.path.join(HERE, "output"), os.path.join(work, "output"))
            with open(os.path.join(work, "linear.py"), "w", encoding="utf-8",
                      newline="\n") as handle:
                handle.write(source.replace(old, new, 1))
            verdict = run_all(work)
            status = "killed" if verdict["failed"] else "survived"
            results.append({"mutant": name, "status": status, "note": note,
                            "tests": verdict["tests"], "driver": verdict["driver"]})
            print("%-28s %-9s tests=%s driver=%s" % (name, status, verdict["tests"],
                                                     verdict["driver"]), flush=True)
    finally:
        shutil.rmtree(root, ignore_errors=True)

    killed = sum(1 for row in results if row["status"] == "killed")
    survived = [row for row in results if row["status"] == "survived"]
    stale = [row for row in results if row["status"] == "stale"]
    summary = {"mutants": len(results), "killed": killed, "survived": len(survived),
               "stale": len(stale), "rows": results}
    with open(os.path.join(HERE, "mutation.json"), "w", encoding="utf-8",
              newline="\n") as handle:
        handle.write(json.dumps(summary, sort_keys=True, indent=1))
        handle.write("\n")
    print("killed %d/%d, survived %d, stale %d" % (killed, len(results), len(survived),
                                                    len(stale)))
    return 0 if not survived else 1


def run_all(work):
    tests = subprocess.run([sys.executable, "-m", "unittest", "test_linear"],
                           cwd=work, capture_output=True, text=True, timeout=TIMEOUT)
    driver = subprocess.run([sys.executable, "run.py"], cwd=work, capture_output=True,
                            text=True, timeout=TIMEOUT)
    return {"tests": "pass" if tests.returncode == 0 else "fail",
            "driver": "pass" if driver.returncode == 0 else "fail",
            "failed": tests.returncode != 0 or driver.returncode != 0}


if __name__ == "__main__":
    sys.exit(main())
