"""Mutation test: break each claim on purpose and confirm the suite notices.

Same shape as round 130's harness: one textual substitution applied to a copy of the
tree in a temporary directory, then the test suite is run there.  A survivor is
reported rather than hidden -- it means either a gap in the suite or an equivalent
mutant, and which one it is has to be decided by hand.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

MUTANTS = [
    ("trace uses the diagonal class instead of the permuted one",
     "e6.py",
     "t[j][j2] = sum(m_int[k][j] * c[j2][k] for k in range(7))",
     "t[j][j2] = sum(m_int[k][j] * c[j][k] for k in range(7))"),
    # NOTE: shrinking only the e-part of the root box is an EQUIVALENT mutant -- the
    # roots never need |e_i| > 1, so it was tried first and survived.  The l-coefficient
    # is what matters: the pair +-(2l - sum e_i) lives at |a| = 2.
    ("root search drops the l-coefficient 2 roots",
     "e6.py",
     "    for a in range(-2, 3):",
     "    for a in range(-1, 2):"),
    ("generating set takes the root with l-coefficient 2",
     "e6.py",
     "    extra = [a for a in rs if a[0] == 1]",
     "    extra = [a for a in rs if a[0] == 2]"),
    # NOTE: replacing int(d) % p by 1 inside the digit loop is an EQUIVALENT mutant in
    # characteristic 2 (digits are 0/1), so it survived; the Horner order is a real one.
    ("embedding evaluates the modulus polynomial backwards",
     "extend.py",
     "    for c in reversed(coeffs):",
     "    for c in coeffs:"),
    ("embed_coeffs returns the coefficients unchanged",
     "extend.py",
     "        v = m[c]",
     "        v = c"),
    ("element order is always 1",
     "run.py",
     "        total = total * x // gcd(total, x)",
     "        total = 1"),
]


def run_suite(tmp):
    """Run the test suite in a copy of the tree; return (passed, first_failure_line)."""
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", tmp, "-p", "test_*.py"],
        capture_output=True, text=True, timeout=1200, cwd=tmp)
    tail = [l for l in proc.stderr.strip().splitlines()
            if l.startswith(("FAILED", "ERROR:", "FAIL:"))]
    return proc.returncode == 0, (tail[0][:90] if tail else "")


def copy_tree():
    """Copy the tree to a temp dir NEXT TO this one, so the sibling import resolves.

    The tests import round 130's fields.py and cubic.py through
    os.path.dirname(HERE)/w3q-arithmetic-defect-20261217, which only exists if the copy
    lives inside research/experiments.  A copy in the system temp dir fails to import,
    every mutant then "dies" without a single test running, and the harness reports a
    perfect score that means nothing.
    """
    tmp = tempfile.mkdtemp(prefix="mut131-", dir=os.path.dirname(HERE))
    for fn in os.listdir(HERE):
        src = os.path.join(HERE, fn)
        if os.path.isfile(src) and fn.endswith(".py"):
            shutil.copy(src, tmp)
    if os.path.isdir(os.path.join(HERE, "output")):
        shutil.copytree(os.path.join(HERE, "output"), os.path.join(tmp, "output"))
    return tmp


def main():
    killed = survived = 0
    report = []
    # Control: no mutation.  If this does not pass, every "kill" below is vacuous.
    tmp = copy_tree()
    try:
        control_ok, control_why = run_suite(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if not control_ok:
        print("CONTROL FAILED -- mutation results would be meaningless: %s" % control_why)
        return 2
    for name, path, old, new in MUTANTS:
        tmp = copy_tree()
        try:
            target = os.path.join(tmp, path)
            with open(target, encoding="utf-8") as fh:
                text = fh.read()
            if old not in text:
                report.append((name, "UNMATCHED", "pattern absent"))
                continue
            with open(target, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text.replace(old, new, 1))
            passed, why = run_suite(tmp)
            if passed:
                survived += 1
                report.append((name, "SURVIVED", "no test failed"))
            else:
                killed += 1
                report.append((name, "killed", why or "failed"))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    for name, verdict, why in report:
        print("%-58s %-10s %s" % (name, verdict, why))
    print("\ncontrol passed; %d killed, %d survived of %d"
          % (killed, survived, len(MUTANTS)))
    out = {
        "count": len(MUTANTS),
        "killed": killed,
        "survived": survived,
        "control_passed": True,
        "note": "mutate.py copies the tree beside this directory (so the sibling import "
                "resolves), applies one textual mutation and runs the test suite; a "
                "no-mutation control is run first, because a copy in the system temp dir "
                "cannot import the sibling and every mutant would die without a test "
                "running",
        "mutants": [{"name": n, "verdict": v, "detail": d} for n, v, d in report],
    }
    with open(os.path.join(HERE, "output", "mutants.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    return 0 if survived == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
