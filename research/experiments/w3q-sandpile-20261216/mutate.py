"""Round 114 mutation harness.

Each mutant is a textual edit of ``sandpile.py`` or ``run.py`` in a throwaway copy of the
experiment; the suite must fail.  A mutant that survives is reported, with the reason: a
*structural equivalence* (the edit is true of the data whatever the code says) is not a gap.

Two lessons from round 113 are baked in: ``PYTHONDONTWRITEBYTECODE=1`` so that a same-width
replacement is not served from a stale ``.pyc``, and a per-mutant timeout that prints.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TIMEOUT = int(os.environ.get("MUTATE_TIMEOUT", "240"))

MUTANTS = [
    ("snf/no-swap", "sandpile.py",
     "                    if a[i][t]:\n                        a[t], a[i] = a[i], a[t]",
     "                    if False:\n                        a[t], a[i] = a[i], a[t]",
     "drops the Euclidean row swap, so the pivot never shrinks"),
    ("snf/no-divisibility-repair", "sandpile.py",
     "            if offender is None:\n                break\n            a[t] = [x + y for x, y in zip(a[t], a[offender])]",
     "            if offender is None:\n                break",
     "skips the divisor repair, so the diagonal need not satisfy d_i | d_(i+1)"),
    ("snf/negate", "sandpile.py",
     "        if value < 0:\n            value = -value",
     "        if False:\n            value = -value",
     "keeps negative diagonal entries"),
    ("snf/budget", "sandpile.py",
     "budget = max(4000, 20 * max(rows, cols) ** 2)",
     "budget = 3",
     "squeezes the step budget so every Smith form raises"),
    ("det/no-division", "sandpile.py",
     "a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) // previous",
     "a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j])",
     "drops the fraction-free division in Bareiss"),
    ("det/no-swap", "sandpile.py",
     "            a[k], a[swap] = a[swap], a[k]\n            sign = -sign",
     "            a[k], a[swap] = a[swap], a[k]",
     "forgets the sign flip on a row exchange"),
    ("nullity/off-by-one", "sandpile.py",
     "    return cols - rank",
     "    return cols - rank + 1",
     "shifts every nullity by one, breaking the dictionary"),
    ("laplacian/diagonal", "sandpile.py",
     "        matrix[v][v] = len(nbr[v])",
     "        matrix[v][v] = len(nbr[v]) + 1",
     "corrupts the diagonal of the Laplacian"),
    ("reduced/misaligned", "sandpile.py",
     "    return [[matrix[i][j] for j in range(n) if j != vertex]\n            for i in range(n) if i != vertex]",
     "    return [[matrix[i][j] for j in range(n) if j != vertex]\n            for i in range(n) if i != vertex or i == 0]",
     "keeps an extra row, so the reduced matrix is not square"),
    ("spectrum/swap-multiplicities", "sandpile.py",
     "    return m_r, m_s",
     "    return m_s, m_r",
     "swaps the two multiplicities, breaking the spectral tree count"),
    ("spectrum/no-divide-by-n", "sandpile.py",
     "    return numerator // n",
     "    return numerator // (n - 1)",
     "divides the spectral tree count by the wrong integer"),
    ("critical/reverse", "sandpile.py",
     "        if factors[i + 1] % factors[i]:",
     "        if factors[i] % factors[i + 1]:",
     "tests the divisibility chain the wrong way round, so every row raises"),
    ("complement/self-loop", "sandpile.py",
     "    return [{w for w in range(n) if w != v and w not in nbr[v]} for v in range(n)]",
     "    return [{w for w in range(n) if w not in nbr[v]} for v in range(n)]",
     "leaves the vertex in its own complement neighbourhood"),
    ("run/spectrum-gate-forced", "run.py",
     '        block["order_matches_spectrum"] = by_spectrum == group["order"]',
     '        block["order_matches_spectrum"] = True',
     "forces a gate to pass, so a real mismatch would go unnoticed"),
]


def run_suite(directory):
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    started = time.time()
    try:
        done = subprocess.run([sys.executable, "test_sandpile.py"], cwd=directory,
                              env=env, capture_output=True, text=True, timeout=TIMEOUT)
        return done.returncode, time.time() - started, (done.stdout + done.stderr)[-1500:]
    except subprocess.TimeoutExpired:
        return "timeout", time.time() - started, ""


def main():
    baseline = run_suite(HERE)
    print("baseline: returncode %s in %.1fs" % (baseline[0], baseline[1]), flush=True)
    if baseline[0] != 0:
        raise SystemExit("baseline suite does not pass; fix that before mutating")

    survivors = []
    for name, filename, old, new, description in MUTANTS:
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "exp")
            shutil.copytree(HERE, target)
            path = os.path.join(target, filename)
            source = open(path, encoding="utf-8").read()
            if old not in source:
                print("%-32s NOT APPLIED (pattern missing)" % name, flush=True)
                survivors.append((name, "pattern missing"))
                continue
            if source.count(old) != 1:
                print("%-32s NOT APPLIED (%d matches)" % (name, source.count(old)), flush=True)
                survivors.append((name, "ambiguous pattern"))
                continue
            open(path, "w", encoding="utf-8", newline="\n").write(source.replace(old, new))
            code, seconds, tail = run_suite(target)
            status = "caught" if code != 0 else "SURVIVED"
            print("%-32s %-9s %5.1fs  (%s)" % (name, status, seconds, description), flush=True)
            if code == 0:
                survivors.append((name, description))
    print("\n%d mutants, %d survived" % (len(MUTANTS), len(survivors)), flush=True)
    for name, description in survivors:
        print("  survivor: %s -- %s" % (name, description))
    return survivors


if __name__ == "__main__":
    main()
