"""Mutation harness for round 121: prove the gates are not vacuous.

Each mutant is a textual change to a copy of `capspan.py` in a scratch directory; the
named test class must then fail.  Running only the class that reaches the mutation
keeps each run to seconds -- a corrupted geometry otherwise makes the census enumerate
a much larger board and hang, which would be a timeout rather than a real assertion
failure.  A surviving mutant is a gap in the tests; the log records which.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable

MUTANTS = [
    ("radical-dropped", "return dim_u, dim_u - r, r", "return dim_u, dim_u, r", "LemmaTests"),
    (
        "conjugation-dropped",
        "f.add(f.mul(x[0], f.conj(y[1])), f.mul(x[1], f.conj(y[0])))",
        "f.add(f.mul(x[0], y[1]), f.mul(x[1], y[0]))",
        "FieldTests",
    ),
    ("conj-is-identity", "return (a ^ (a >> 1)) | ((a >> 1) << 1)", "return a", "FieldTests"),
    ("lines-dimension", "if len(row) == 2:", "if len(row) >= 1:", "BoardTests"),
    ("hist-union", 'k = bin(a & masks[j]).count("1")', 'k = bin(a | masks[j]).count("1")', "FacetTests"),
]

CLASSES = ["FieldTests", "BoardTests", "LemmaTests", "CountingTests", "FacetTests"]

# `lines-dimension` is behaviourally EQUIVALENT, not a gap: find_lines iterates i < j,
# so its two points are always distinct and the rref always has rank exactly 2.
EQUIVALENT = {"lines-dimension"}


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
            print("%-22s %-14s pattern-missing" % (name, klass), flush=True)
            shutil.rmtree(tmp, ignore_errors=True)
            continue
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text.replace(old, new, 1))
        code = run_suite(tmp, klass)
        if code == 124:
            status = "killed-timeout"
        elif code != 0:
            status = "killed"
        else:
            status = "equivalent" if name in EQUIVALENT else "SURVIVED"
        results.append((name, status))
        print("%-22s %-14s %s" % (name, klass, status), flush=True)
        shutil.rmtree(tmp, ignore_errors=True)

    # control: every class must pass unmutated, or "killed" means nothing
    tmp = stage()
    control = [(klass, run_suite(tmp, klass) == 0) for klass in CLASSES]
    shutil.rmtree(tmp, ignore_errors=True)
    ok_control = all(v for _, v in control)
    killed = sum(1 for _, s in results if s.startswith("killed"))
    equ = sum(1 for _, s in results if s == "equivalent")
    print("control", control, flush=True)
    print("%d/%d killed, %d equivalent, control %s" % (killed, len(results), equ, ok_control), flush=True)
    return 0 if killed + equ == len(results) and ok_control else 1


if __name__ == "__main__":
    sys.exit(main())
