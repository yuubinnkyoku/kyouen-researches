"""Mutation harness: every mutant must break a named test, else the test is vacuous.

The source is rewritten in place and restored in a ``finally``; each mutant runs
only the test that is supposed to catch it, so the whole pass takes seconds.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "spreadmodel.py")

MUTANTS = [
    ("skew-count-off-by-factor",
     "    gate(\"q=%d skew-to-both count\" % q, model[\"skew_to_both\"] == q * q * (q - 1),",
     "    gate(\"q=%d skew-to-both count\" % q, model[\"skew_to_both\"] == q * q,",
     "test_spreadmodel.TestGates.test_no_gate_fails"),
    ("scalar-class-not-matrix",
     "                    if triple[1] == 0 and triple[0] == triple[2])",
     "                    if triple[1] == 0)",
     "test_spreadmodel.TestModel.test_counts"),
    ("raw-subtraction-in-char-2",
     "        d0 = f.sub(m1[0], m2[0])",
     "        d0 = m1[0] - m2[0]",
     "test_spreadmodel.TestModel.test_concurrency_is_an_independent_intersection"),
    ("forced-distribution-wrong-divisor",
     "    shared = excess // q",
     "    shared = excess // (q + 1)",
     "test_spreadmodel.TestForcedDistribution.test_matches_the_censuses"),
    ("pair-count-formula",
     "    gate(\"q=%d spreads through a skew pair\" % q, through_pair == q * (q - 1) // 2,",
     "    gate(\"q=%d spreads through a skew pair\" % q, through_pair == q * q // 2,",
     "test_spreadmodel.TestGates.test_no_gate_fails"),
    ("quadric-count-inverted",
     "            if value == 0:\n                total += 1",
     "            if value != 0:\n                total += 1",
     "test_spreadmodel.TestCubic.test_every_common_set_is_a_ruling"),
    ("regulus-meets-transversal-ignored",
     "            if all(meets(f, rec[\"basis\"], space) for space in geometry[\"transversals\"])]",
     "            if all(not meets(f, rec[\"basis\"], space) for space in geometry[\"transversals\"])]",
     "test_spreadmodel.TestModel.test_regulus_size"),
]


def run(test):
    result = subprocess.run([sys.executable, "-m", "unittest", test], cwd=HERE,
                            capture_output=True, text=True, timeout=300)
    return result.returncode


def main():
    original = open(TARGET, encoding="utf-8").read()
    failures = []
    try:
        control = run("test_spreadmodel")
        print("control (no mutation): %s" % ("pass" if control == 0 else "FAIL"))
        if control != 0:
            return 1
        for name, old, new, test in MUTANTS:
            if old not in original:
                print("%-38s SKIP (anchor missing)" % name)
                failures.append(name)
                continue
            open(TARGET, "w", encoding="utf-8", newline="\n").write(original.replace(old, new, 1))
            code = run(test)
            killed = code != 0
            print("%-38s %s (%s)" % (name, "killed" if killed else "SURVIVED", test))
            if not killed:
                failures.append(name)
    finally:
        open(TARGET, "w", encoding="utf-8", newline="\n").write(original)
    print("restored; %d of %d killed" % (len(MUTANTS) - len(failures), len(MUTANTS)))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
