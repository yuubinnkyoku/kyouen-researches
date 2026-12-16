"""Mutation harness for round 117.

Each mutant is one textual edit of ``incidence.py``.  The mutant is copied into a
sibling directory of the experiment -- so the module's absolute paths to the corpus
engine still resolve -- the suite is run against it, and the mutant is *caught* if any
test fails.  A survivor is a gap in the suite, not a result.

Bytecode caching is disabled in the child runs: a stale ``__pycache__`` silently serves
the unmutated module, which is how a mutation harness lies.
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
SIBLING = os.path.join(EXP, "_mut117_tmp")

MUTATIONS = [
    ("gram-shift-off-by-one",
     'def gram_identity(mat, adj, n, shift):\n    """Entry-by-entry check of ``mat mat^T = shift I + Adj``; ``None`` when it holds."""',
     'def gram_identity(mat, adj, n, shift):\n    """Entry-by-entry check of ``mat mat^T = shift I + Adj``; ``None`` when it holds."""\n    shift = shift + 1'),
    ("multiplicity-drops-the-square",
     "    value, denom = s * s * (s * t + 1), s + t",
     "    value, denom = s * (s * t + 1), s + t"),
    ("torsion-free-always-true",
     "            \"torsion_free\": all(abs(d) == 1 for d in factors),",
     "            \"torsion_free\": True,"),
    ("nontrivial-hidden",
     "            \"nontrivial\": [d for d in factors if abs(d) != 1]}",
     "            \"nontrivial\": []}"),
    ("rank-mod-p-uses-rows",
     "    cols = len(mat[0]) if mat else 0\n    return cols - SP.nullity_mod_p(mat, p)",
     "    rows = len(mat)\n    return rows - SP.nullity_mod_p(mat, p)"),
    ("dual-lines-dropped",
     "    dual_lines = [sum(1 << j for j in range(n) if lines[j] >> p & 1) for p in range(m)]",
     "    dual_lines = list(lines)"),
    ("srg-check-skips-lambda",
     "            want = (s - 1) if (adj[i] >> j & 1) else (t + 1)",
     "            want = t + 1"),
    ("srg-check-skips-degree",
     "        if len(neighbours[i]) != s * (t + 1):",
     "        if len(neighbours[i]) != s * (t + 1) + 1:"),
    # Forces every trade to be the identity.  Allowing an identity trade in the candidate
    # list would be an equivalent mutant -- it does not force the choice -- so the edit
    # makes the returned pair the original two lines.
    ("switch-returns-the-identity",
     '            if ok and len(set(touched)) == len(touched):\n                return i, j, first, second',
     '            if ok:\n                return i, j, a, b'),
    ("punctured-keeps-the-point",
     "    keep_points = [i for i in range(n) if i != point]",
     "    keep_points = [i for i in range(n)]"),
    ("incidence-all-ones",
     "            if mask >> i & 1:\n                mat[i][j] = 1",
     "            mat[i][j] = 1"),
    ("gram-drops-the-pairing",
     "    return [[sum(mat[i][k] * mat[j][k] for k in range(cols)) for j in range(rows)]",
     "    return [[sum(1 for k in range(cols)) for j in range(rows)]"),
    ("snf-factors-truncated",
     "    factors = SP.snf([row[:] for row in mat], budget=budget)",
     "    factors = SP.snf([row[:] for row in mat], budget=budget)[-1:]"),
    ("critical-product-drops-a-factor",
     "    return (s + 1) * (t + 1) * (s + t) * (s * t + 1)",
     "    return (s + 1) * (t + 1) * (s + t)"),
    ("certificate-always-true",
     "    return all(value == 0 for row in product for value in row)",
     "    return True"),
    ("affine-plane-loses-a-parallel-class",
     "    for slope in range(q):",
     "    for slope in range(q - 1):"),
    ("critical-primes-drop-the-last",
     '    if value > 1:\n        out.append(value)',
     '    pass'),
]


def run_suite(directory, timeout=180):
    """Run the suite.  A hang counts as caught: a mutant the suite cannot survive."""
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        proc = subprocess.run([sys.executable, "-m", "unittest", "test_incidence"],
                              cwd=directory, env=env, capture_output=True, text=True,
                              timeout=timeout)
    except subprocess.TimeoutExpired:
        return "timeout", "child did not finish within %ds" % timeout
    return proc.returncode, (proc.stderr or "") + (proc.stdout or "")


def main():
    source = open(os.path.join(HERE, "incidence.py"), encoding="utf-8").read()
    tests = open(os.path.join(HERE, "test_incidence.py"), encoding="utf-8").read()
    code, output = run_suite(HERE)
    print("baseline", "ok" if code == 0 else "FAILED")
    if code != 0:
        print(output[-2000:])
        return 1
    rows = []
    for name, old, new in MUTATIONS:
        if old not in source:
            rows.append({"mutation": name, "status": "pattern-not-found"})
            print("%-38s pattern-not-found" % name)
            continue
        if os.path.isdir(SIBLING):
            shutil.rmtree(SIBLING)
        os.makedirs(SIBLING)
        with open(os.path.join(SIBLING, "incidence.py"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(source.replace(old, new, 1))
        with open(os.path.join(SIBLING, "test_incidence.py"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(tests)
        status, detail = run_suite(SIBLING)
        caught = status != 0
        rows.append({"mutation": name, "status": "caught" if caught else "SURVIVED",
                     "detail": "" if caught else detail[-600:]})
        print("%-38s %s" % (name, "caught" if caught else "SURVIVED"))
    if os.path.isdir(SIBLING):
        shutil.rmtree(SIBLING)
    caught = sum(1 for row in rows if row["status"] == "caught")
    surviving = [row["mutation"] for row in rows if row["status"] == "SURVIVED"]
    summary = {"mutations": len(rows), "caught": caught, "survived": surviving, "rows": rows}
    with open(os.path.join(HERE, "mutation.json"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(summary, indent=1, sort_keys=True) + "\n")
    print("\n%d/%d caught, survived=%s" % (caught, len(rows), surviving))
    return 0 if not surviving else 1


if __name__ == "__main__":
    sys.exit(main())
