"""Mutation harness: every new gate must be able to fail.

Each entry patches one source location, runs the test class that is supposed to
notice, and requires a non-zero exit.  A survivor is only allowed if it is proved
*equivalent*, i.e. the mutation cannot change any observable number.
"""

import subprocess
import sys

# (label, file, old, new, test target, expected to be killed?)
MUTANTS = [
    ("formula-drops-plane-correction", "layers.py",
     "return P * binom(q + 1, k) + n * binom(q + 1, k) * (q ** k - q * q)",
     "return P * binom(q + 1, k) + n * binom(q + 1, k) * (q ** k)",
     "test_layers.TestClosedForm", True),
    ("planes-count-ignores-lines", "layers.py",
     "    total_2spaces = (q * q + 1) * (q * q + q + 1)\n    lines = (q + 1) * (q * q + 1)\n    return total_2spaces - lines",
     "    total_2spaces = (q * q + 1) * (q * q + q + 1)\n    lines = 0\n    return total_2spaces - lines",
     "test_layers.TestClosedForm", True),
    ("pair-counter-divides-by-2", "layers.py",
     "    assert n3 % 3 == 0\n    return n2, n3 // 3",
     "    return n2, n3 // 2",
     "test_layers.TestCounters", True),
    ("strata-reports-span-rank-as-gram-rank", "layers.py",
     "            key = (len(prefix), span_rank(board, prefix), gram_rank(board, prefix))",
     "            key = (len(prefix), span_rank(board, prefix), span_rank(board, prefix))",
     "test_layers.TestStrata", True),
    ("sturm-always-returns-degree", "layers.py",
     "    chain = sturm_chain(coeffs)\n    big = Frac(cauchy_bound(coeffs))\n    return _sign_changes(chain, -big) - _sign_changes(chain, big)",
     "    return len(coeffs) - 1",
     "test_layers.TestPolynomials", True),
    ("board-checker-accepts-any-degree", "geom.py",
     "        assert bin(mask).count(\"1\") == s * (t + 1), (label, \"degree\", i)",
     "        assert bin(mask).count(\"1\") >= 0, (label, \"degree\", i)",
     "test_layers.TestBoards", False),
    # equivalent: lambda, mu and v force the degree through the two-path count
    # d(d - lambda - 1) = (v - d - 1) * mu, and mu = q + 1 >= 3 leaves no freedom.
    ("dual-board-mislabels-s-and-t", "geom.py",
     "    masks = check_srg(list(range(n)), adj, board[\"t\"], board[\"s\"], \"dual(%s)\" % board[\"name\"])",
     "    masks = check_srg(list(range(n)), adj, board[\"s\"], board[\"t\"], \"dual(%s)\" % board[\"name\"])",
     "test_layers.TestBoards", True),
    ("quadric-polar-form-forgets-the-half", "geom.py",
     "        t = F.add[F.add[Q(s)][F.neg[Q(x)]]][F.neg[Q(y)]]\n        return F.mul[inv2][t]",
     "        t = F.add[F.add[Q(s)][F.neg[Q(x)]]][F.neg[Q(y)]]\n        return t",
     "test_layers.TestCounters", False),   # equivalent: a non-zero scalar does not move zeros
]


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def main():
    results = []
    for label, path, old, new, target, want_kill in MUTANTS:
        with open(path, encoding="utf-8") as f:
            original = f.read()
        if old not in original:
            results.append((label, "PATTERN-MISSING", False))
            continue
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(original.replace(old, new, 1))
            proc = run("%s -m unittest %s" % (sys.executable, target))
            killed = proc.returncode != 0
        finally:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(original)
        ok = killed == want_kill
        results.append((label, "killed" if killed else "survived", ok))

    # control: with no mutation the same command must pass
    control = run("%s -m unittest test_layers" % sys.executable).returncode == 0
    print("control (unmutated suite passes):", control)
    width = max(len(r[0]) for r in results)
    for label, verdict, ok in results:
        print("%-*s  %-8s  %s" % (width, label, verdict, "ok" if ok else "MISMATCH"))
    print("mutants", len(results), "as-expected",
          sum(1 for r in results if r[2]), "control", control)
    return 0 if control and all(r[2] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
