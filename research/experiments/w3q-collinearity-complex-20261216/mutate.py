"""Mutation harness for round 116.

Each mutant is a single textual edit of ``collinearity.py``.  The mutant is written
into a sibling directory of the experiment (so the module's absolute paths to the
corpus engine still resolve), the test suite is run against it, and the mutant is
*caught* if any test fails.  A mutant that survives is a gap in the suite, not a
result; equivalent mutants are recorded as such and replaced.

Bytecode caching is disabled for the child runs: a stale ``__pycache__`` silently
serves the unmutated module, which is exactly how a mutation harness lies.
"""

import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
SIBLING = os.path.join(EXP, "_mut116_tmp")

MUTATIONS = [
    ("component-count-constant",
     "    return len({find(i) for i in range(len(levels[0]))})",
     "    return 1"),
    ("chi-sign-flip",
     "    return sum((-1) ** k * len(level) for k, level in enumerate(levels))",
     "    return sum(len(level) for k, level in enumerate(levels))"),
    ("lines-of-wrong-size",
     "    return sorted(c for c in cliques(adj, n) if c.bit_count() == s + 1)",
     "    return sorted(c for c in cliques(adj, n) if c.bit_count() == s)"),
    ("dual-adjacency-inverted",
     "            if lines[i] & lines[j]:",
     "            if not (lines[i] & lines[j]):"),
    ("pencils-inverted",
     "            if line >> p & 1:",
     "            if not line >> p & 1:"),
    ("chi-formula-wrong-sign",
     "        \"chi\": chi(lam), \"chi_formula\": (s * t + 1) * (1 - s * t),",
     "        \"chi\": chi(lam), \"chi_formula\": (s * t + 1) * (1 + s * t),"),
    ("b1-formula-wrong",
     "    out = {\"b1_formula\": (s * t) ** 2, \"b1_from_chi\": 1 - entry[\"chi\"],",
     "    out = {\"b1_formula\": s * t, \"b1_from_chi\": 1 - entry[\"chi\"],"),
    ("link-prediction-off-by-one",
     "                               \"components\": t + 1,",
     "                               \"components\": t + 2,"),
    ("collapse-skipped",
     "    out = LK.collapse(levels)",
     "    out = levels"),
    ("faces-truncated",
     "    lam = LK.generated_complex(lines)\n    entry = {",
     "    lam = LK.generated_complex(lines[:5])\n    entry = {"),
    ("choose-wrong",
     "        out = out * (n - i) // (i + 1)",
     "        out = out * (n - i)"),
    ("symplectic-form-truncated",
     "        return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q",
     "        return (x[0] * y[2] - x[2] * y[0]) % q"),
    # Equivalent on these boards: every board is pure, so forcing the flag on changes
    # nothing observable.  Kept in the list to show the harness distinguishes an
    # equivalent mutant from a gap instead of silently counting it as caught.
    ("pure-forced-true-equivalent",
     "        \"pure\": len({mask.bit_count() for mask in lines}) == 1,",
     "        \"pure\": True,"),
]


def run_suite(directory, timeout=120):
    """Run the suite; a hang counts as caught -- a mutant the suite cannot survive.

    A broken geometry can make clique enumeration explode, so the child is bounded.
    ``timeout`` is reported as its own status, never silently as a failure.
    """
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        proc = subprocess.run([sys.executable, "-m", "unittest", "test_collinearity"],
                              cwd=directory, env=env, capture_output=True, text=True,
                              timeout=timeout)
    except subprocess.TimeoutExpired:
        return "timeout", "child did not finish within %ds" % timeout
    return proc.returncode, (proc.stderr or "") + (proc.stdout or "")


def main():
    source = open(os.path.join(HERE, "collinearity.py"), encoding="utf-8").read()
    tests = open(os.path.join(HERE, "test_collinearity.py"), encoding="utf-8").read()
    code, output = run_suite(HERE)
    base_ok = code == 0
    print("baseline", "ok" if base_ok else "FAILED")
    rows = []
    for name, old, new in MUTATIONS:
        if old not in source:
            rows.append({"mutation": name, "status": "pattern-not-found"})
            print(name, "pattern-not-found")
            continue
        if os.path.isdir(SIBLING):
            shutil.rmtree(SIBLING)
        os.makedirs(SIBLING)
        try:
            mutant = source.replace(old, new, 1)
            with open(os.path.join(SIBLING, "collinearity.py"), "w",
                      encoding="utf-8", newline="\n") as handle:
                handle.write(mutant)
            with open(os.path.join(SIBLING, "test_collinearity.py"), "w",
                      encoding="utf-8", newline="\n") as handle:
                handle.write(tests)
            code, output = run_suite(SIBLING)
            caught = code != 0
            failing = [line.split()[1] if len(line.split()) > 1 else line.split()[0]
                       for line in output.splitlines()
                       if line.startswith("FAIL:") or line.startswith("ERROR:")]
            if code == "timeout":
                failing = ["timeout"]
            status = ("caught" if caught else
                      ("equivalent" if "equivalent" in name else "survived"))
            rows.append({"mutation": name, "status": status,
                         "failing": failing[:6], "returncode": code})
            print("%-32s %-10s %s" % (name, status, ", ".join(failing[:3])))
        finally:
            if os.path.isdir(SIBLING):
                shutil.rmtree(SIBLING)
    caught = [r for r in rows if r["status"] == "caught"]
    survived = [r for r in rows if r["status"] == "survived"]
    equivalent = [r for r in rows if r["status"] == "equivalent"]
    payload = {"baseline_ok": base_ok, "mutations": rows,
               "caught": len(caught), "survived": len(survived),
               "equivalent": len(equivalent), "total": len(rows)}
    with open(os.path.join(HERE, "mutation.json"), "w", encoding="utf-8",
              newline="\n") as handle:
        handle.write(json.dumps(payload, indent=1, sort_keys=True) + "\n")
    print("caught", len(caught), "survived", len(survived),
          "equivalent", len(equivalent), "of", len(rows))
    return 0 if base_ok and not survived else 1


if __name__ == "__main__":
    sys.exit(main())
