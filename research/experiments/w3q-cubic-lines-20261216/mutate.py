"""Mutation harness: each mutant must be killed by a named test.

Run: python mutate.py
"""

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

MUTANTS = [
    # (file, old, new, test that must fail)
    ("cubic.py", '        b[i] = -1\n        out["E%d" % i] = (0, tuple(b))',
     '        b[i] = 1\n        out["E%d" % i] = (0, tuple(b))',
     "test_cubic.TestBridge.test_srg_parameters", "killed"),
    ("cubic.py", '        b[i] = 0\n        out["C%d" % i] = (2, tuple(b))',
     '        b[i] = 0\n        out["C%d" % i] = (1, tuple(b))',
     "test_cubic.TestDivisorClasses.test_degrees_are_ten", "killed"),
    ("caps.py", "        chain.append([-c for c in r])",
     "        chain.append(list(r))",
     "test_cubic.TestPoly.test_sturm", "killed"),
    ("caps.py", "if all(len(adj[v] & T) == 5 for v in S) and all(len(adj[v] & S) == 5 for v in T):",
     "if all(len(adj[v] & T) == 2 for v in S) and all(len(adj[v] & S) == 2 for v in T):",
     "test_cubic.TestBridge.test_sixers_and_double_sixes", "killed"),
    ("caps.py", "            rec(higher & ~adj[v], size + 1, chosen + [v])",
     "            rec(higher, size + 1, chosen + [v])",
     "test_cubic.TestPoly.test_cap_counts_small_graphs", "killed"),
    ("fermat.py", "    return [1 if sorted(m) == [0, 0, 0, 3] else 0 for m in mons]",
     "    return [0 for m in mons]",
     "test_cubic.TestFermat.test_gf4_has_27_lines", "killed"),
    ("srg40.py", "    quad = [p for p in pts if sum(c * c for c in p) % F.q == 0]",
     "    quad = [p for p in pts if sum(c * c for c in p) % F.q != 2]",
     "test_cubic.TestSeparation.test_cospectral_pair", "killed"),
    # Equivalent by construction: skipping a zero coefficient cannot change a
    # sum, so no test can tell the difference.  Recorded, not claimed killed.
    ("fermat.py", "        if not c:\n            continue\n",
     "        if not c and False:\n            continue\n",
     "test_cubic.TestFermat.test_cubic_value", "equivalent"),
]


def run_test(name, budget=200):
    # PYTHONDONTWRITEBYTECODE: a byte-cached module compiled from the mutant
    # survives the restore and poisons later runs, because copyfile/move give
    # the restored file a fresh mtime but the cache check is mtime+size.
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    try:
        r = subprocess.run([sys.executable, "-B", "-m", "unittest", name],
                           cwd=HERE, capture_output=True, text=True, timeout=budget,
                           env=env)
        return r.returncode == 0
    except subprocess.TimeoutExpired:
        return False


def main():
    results = []
    for fname, old, new, test, expect in MUTANTS:
        path = os.path.join(HERE, fname)
        with open(path, encoding="utf-8") as fh:
            src = fh.read()
        if old not in src:
            results.append((fname, test, "PATTERN-MISSING", expect))
            print("%-12s %-55s PATTERN-MISSING" % (fname, test), flush=True)
            continue
        shutil.copyfile(path, path + ".bak")
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(src.replace(old, new, 1))
            passed = run_test(test)
        finally:
            shutil.move(path + ".bak", path)
        verdict = "SURVIVED" if passed else "killed"
        results.append((fname, test, verdict, expect))
        print("%-12s %-55s %s" % (fname, test, verdict), flush=True)
    def as_expected(verdict, expect):
        if expect == "killed":
            return verdict == "killed"
        if expect == "equivalent":
            return verdict == "SURVIVED"
        return False

    bad = [r for r in results if not as_expected(r[2], r[3])]
    killed = sum(1 for r in results if r[2] == "killed")
    equiv = sum(1 for r in results if r[2] == "SURVIVED" and r[3] == "equivalent")
    print("\n%d mutants: %d killed, %d equivalent by construction, %d unexpected"
          % (len(results), killed, equiv, len(bad)))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
