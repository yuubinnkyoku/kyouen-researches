"""Mutation harness for round 121: prove the gates are not vacuous.

Each mutant is a textual change to a copy of `capspan.py` in a scratch directory; the
named test class must then fail.  Running only the class that reaches the mutation
keeps each run to seconds -- a corrupted geometry otherwise makes the full census
enumerate a much larger board and hang.  A surviving mutant is either a gap in the
tests or an equivalent mutant; the log says which is which without pretending to know.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable

# (name, old, new, test class that must fail)
MUTANTS = [
    ("radical-dropped", "return dim_u, dim_u - r, r", "return dim_u, dim_u, r", "LemmaTests"),
    (
        "conjugation-dropped",
        "f.add(f.mul(x[0], f.conj(y[1])), f.mul(x[1], f.conj(y[0])))",
        "f.add(f.mul(x[0], y[1]), f.mul(x[1], y[0]))",
        "FieldTests",
    ),
    ("conj-is-identity", "return (a ^ (a >> 1)) | ((a >> 1) << 1)", "return a", "FieldTests"),
    ("lines-not-isotropic", "            if not orth[i][j]:\n                continue",
     "            if orth[i][j]:\n                continue", "BoardTests"),
    ("caps-unconstrained", "rec(mask | low, c & noncollinear[v], size + 1)", "rec(mask | low, c, size + 1)", "BoardTests"),
]


def run_suite(directory, test_class):
    try:
        proc = subprocess.run(
            [PY, "-m", "unittest", "test_capspan." + test_class],
            cwd=directory,
            capture_output=True,
            text=True,
            timeout=300,
        )
    except subprocess.TimeoutExpired:
        return 124
    return proc.returncode


def stage():
    tmp = tempfile.mkdtemp(prefix="r121mut-")
    for f in ["capspan.py", "test_capspan.py"]:
        shutil.copy(os.path.join(HERE, f), os.path.join(tmp, f))
    return tmp


def main():
    results = []
    for name, old, new, klass in MUTANTS:
        tmp = stage()
        path = os.path.join(tmp, "capspan.py")
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        if old not in text:
            results.append((name, "pattern-missing"))
            print(name, "pattern-missing", flush=True)
            shutil.rmtree(tmp, ignore_errors=True)
            continue
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text.replace(old, new, 1))
        code = run_suite(tmp, klass)
        status = "killed-timeout" if code == 124 else ("killed" if code != 0 else "SURVIVED")
        results.append((name, status))
        print("%-22s %-14s %s" % (name, klass, status), flush=True)
        shutil.rmtree(tmp, ignore_errors=True)

    # control: every class must pass unmutated, or "killed" means nothing
    tmp = stage()
    control = []
    for klass in ["FieldTests", "BoardTests", "LemmaTests", "CountingTests", "FacetTests"]:
        control.append((klass, run_suite(tmp, klass) == 0))
    shutil.rmtree(tmp, ignore_errors=True)
    ok_control = all(v for _, v in control)
    killed = sum(1 for _, s in results if s.startswith("killed"))
    print("control", control, flush=True)
    print("%d/%d killed, control %s" % (killed, len(results), ok_control), flush=True)
    return 0 if killed == len(results) and ok_control else 1


if __name__ == "__main__":
    sys.exit(main())
