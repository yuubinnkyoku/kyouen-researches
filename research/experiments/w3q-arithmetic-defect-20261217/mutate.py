"""Mutation test: break each claim on purpose and confirm the suite notices.

Each mutant is a single textual substitution applied to a copy of the tree in a
temporary directory; the test suite is then run there.  A surviving mutant means
the corresponding claim is not actually exercised -- which is either a gap in the
suite or an equivalent mutant, so both are reported rather than hidden.
"""

import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

MUTANTS = [
    ("point_count drops its constant",
     "cubic.py",
     "return q * q + q + 1 + m * q",
     "return q * q + q + m * q"),
    ("m = 5 becomes legal",
     "cubic.py",
     "def orbit_sizes(n, minimum=2):",
     "def orbit_sizes(n, minimum=1):"),
    ("diagonal count keeps the zero vector",
     "cubic.py",
     "total = acc.get(F.zero, 0) - 1",
     "total = acc.get(F.zero, 0)"),
    ("point enumeration in PG(2) instead of PG(3)",
     "cubic.py",
     "return sum(1 for p in points(F, 4) if cubic_eval(F, coeffs, p) == F.zero)",
     "return sum(1 for p in points(F, 3) if cubic_eval(F, coeffs, p) == F.zero)"),
    ("general position stops checking collinearity",
     "cubic.py",
     "    for triple in combinations(range(len(six)), 3):",
     "    for triple in []:"),
    ("cube table uses square",
     "fields.py",
     "self._cube = [self.mul(self.mul(x, x), x) for x in range(self.q)]",
     "self._cube = [self.mul(x, x) for x in range(self.q)]"),
]


def main():
    killed = survived = 0
    report = []
    for name, path, old, new in MUTANTS:
        tmp = tempfile.mkdtemp(prefix="mut130-")
        try:
            for fn in os.listdir(HERE):
                src = os.path.join(HERE, fn)
                if os.path.isfile(src) and fn.endswith(".py"):
                    shutil.copy(src, tmp)
            target = os.path.join(tmp, path)
            with open(target, encoding="utf-8") as fh:
                text = fh.read()
            if old not in text:
                report.append((name, "UNMATCHED", "pattern absent"))
                continue
            with open(target, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text.replace(old, new, 1))
            proc = subprocess.run(
                [sys.executable, "-m", "unittest", "discover", "-s", tmp,
                 "-p", "test_*.py"],
                capture_output=True, text=True, timeout=600)
            ok = proc.returncode == 0
            if ok:
                survived += 1
                report.append((name, "SURVIVED", "no test failed"))
            else:
                killed += 1
                tail = [l for l in proc.stderr.strip().splitlines() if l.startswith(("FAILED", "ERROR"))]
                report.append((name, "killed", tail[0] if tail else "failed"))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    for name, verdict, why in report:
        print("%-46s %-10s %s" % (name, verdict, why))
    print("\n%d killed, %d survived of %d" % (killed, survived, len(MUTANTS)))
    return 0 if survived == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
