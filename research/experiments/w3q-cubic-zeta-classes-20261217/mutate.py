"""Mutation test: break each claim on purpose and confirm the suite notices.

Same shape as rounds 130 and 131: one textual substitution applied to a copy of the
tree in a temporary directory, then the test suite is run there.  A survivor is
reported rather than hidden -- it means either a gap in the suite or an equivalent
mutant, and which one it is has to be decided by hand.

The no-mutation control runs first.  Without it a "perfect score" can come from a
copy that cannot import the modules at all, in which case no test ever ran.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

MUTANTS = [
    ("reflection uses the wrong sign convention",
     "zeta.py",
     "    return tuple(v[i] + c * alpha[i] for i in range(7))",
     "    return tuple(v[i] - c * alpha[i] for i in range(7))"),
    ("root search drops the l-coefficient 2 roots",
     "zeta.py",
     "        for a in range(-2, 3):",
     "        for a in range(-1, 2):"),
    ("isometry matrix is left un-transposed",
     "zeta.py",
     "    return [[out[j][i] for j in range(n)] for i in range(n)]",
     "    return out"),
    ("Faddeev-LeVerrier loses the sign of the trace term",
     "zeta.py",
     "        c = -sum(T[i][i] for i in range(n)) / k",
     "        c = sum(T[i][i] for i in range(n)) / k"),
    # NOTE: this is the exact bug measured while writing the round -- the reduction
    # was written the other way round, and every class reported "not divisible".
    ("divisibility test reduces the wrong way round",
     "zeta.py",
     "    return poly_mod_int(big, m) == []",
     "    return poly_mod_int(m, big) == []"),
    ("Newton recovery forgets to divide by k",
     "zeta.py",
     "        cs.append(-s / k)",
     "        cs.append(-s)"),
    ("trace skips the last basis vector",
     "zeta.py",
     "    return sum(M[i][i] for i in range(len(M)))",
     "    return sum(M[i][i] for i in range(len(M) - 1))"),
    ("cubic evaluation uses x instead of x^3",
     "gf.py",
     "                elif e == 3:\n                    term = F.mul(term, F.cube_t[v[i]])",
     "                elif e == 3:\n                    term = F.mul(term, v[i])"),
    ("singularity detector never finds anything",
     "gf.py",
     "        if ok:\n            return v",
     "        if ok and False:\n            return v"),
]


def copy_tree():
    """Copy the python files and output/ beside this directory."""
    tmp = tempfile.mkdtemp(prefix="mut132-", dir=os.path.dirname(HERE))
    for fn in os.listdir(HERE):
        src = os.path.join(HERE, fn)
        if os.path.isfile(src) and fn.endswith(".py"):
            shutil.copy(src, tmp)
    return tmp


def run_suite(tmp):
    """Run the suite in the copy; return (passed, first_failure_line)."""
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", "test_zeta"],
        capture_output=True, text=True, timeout=1200, cwd=tmp)
    tail = [l for l in proc.stderr.strip().splitlines()
            if l.startswith(("FAILED", "ERROR:", "FAIL:"))]
    return proc.returncode == 0, (tail[0][:90] if tail else "")


def main():
    killed = survived = 0
    report = []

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
        print("%-56s %-10s %s" % (name, verdict, why))
    print("\ncontrol passed; %d killed, %d survived of %d"
          % (killed, survived, len(MUTANTS)))

    out = {
        "count": len(MUTANTS),
        "killed": killed,
        "survived": survived,
        "control_passed": True,
        "note": "mutate.py copies this directory beside itself, applies one textual "
                "mutation and runs the test suite with cwd set to the copy; a "
                "no-mutation control runs first, because a copy that cannot import "
                "the modules kills every mutant without running a single test",
        "mutants": [{"name": n, "verdict": v, "detail": d} for n, v, d in report],
    }
    with open(os.path.join(HERE, "output", "mutants.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    return 0 if survived == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
