"""Round 115 mutation harness.

Each mutant is a textual change to ``fixedpoint.py``; the suite is then run and
the result recorded.  A mutant that survives is either a gap in the tests or a
mutant that is equivalent (it cannot change any observable), and the harness
distinguishes the two by hand -- an equivalence note is kept rather than the
mutant being deleted.

    python mutate.py            # every mutant, full suite
    MUTATE_ONLY=3 python mutate.py

The module is restored from memory after every run, including on failure.
"""

import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
MODULE = os.path.join(HERE, "fixedpoint.py")
TESTS = ["test_fixedpoint"]

MUTATIONS = [
    ("cap-never-collinear",
     "        if adj[u] & mask & ~low:\n            return False",
     "        if False:\n            return False"),
    ("cap-ignores-selfloop",
     "        if adj[u] & mask & ~low:",
     "        if adj[u] & mask:"),
    ("all-orbits-are-vertices",
     "    caps = [i for i, orb in enumerate(orbits) if is_cap(mask_of(orb), adj)]",
     "    caps = list(range(len(orbits)))"),
    ("edge-condition-inverted",
     "            if ok:\n                onbr[i] |= 1 << j",
     "            if not ok:\n                onbr[i] |= 1 << j"),
    ("edge-condition-always-true",
     "            if ok:\n                onbr[i] |= 1 << j",
     "            if True:\n                onbr[i] |= 1 << j"),
    ("euler-sign-flipped",
     "    return sum(-value if k % 2 else value for k, value in enumerate(fv))",
     "    return sum(value if k % 2 else -value for k, value in enumerate(fv))"),
    ("fvector-drops-first",
     "    return [len(level) for level in levels]",
     "    return [len(level) for level in levels][1:]"),
    ("cycle-sign-parity-shortcut",
     "    return -1 if (size - orbits) % 2 else 1",
     "    return -1 if size % 2 else 1"),
    ("rank-always-zero",
     "    pivots = {}\n    rank = 0",
     "    return 0\n    pivots = {}\n    rank = 0"),
    ("boundary-signs-dropped",
     "            column[row] = column.get(row, 0) + (-1 if position % 2 else 1)",
     "            column[row] = column.get(row, 0) + 1"),
    ("psi-always-zero",
     "    return C.psi_from_signed(C.signed_orbit_sum(g, adj, n))",
     "    return 0"),
    ("lefschetz-sign-dropped",
     "        total += (-1) ** dim * cycle_sign(g, mask)",
     "        total += (-1) ** dim"),
    ("order-is-orbit-count",
     "    order = 1\n    for size in signature(g, n)[0]:",
     "    order = 1\n    return len(signature(g, n)[0])\n    for size in signature(g, n)[0]:"),
    ("orbits-use-first-element-only",
     "    for g in elements:\n        for i in range(n):\n            a, b = find(i), find(g[i])",
     "    for g in elements[:1]:\n        for i in range(n):\n            a, b = find(i), find(g[i])"),
    ("iso-always-true",
     "    n = len(left)\n    if len(right) != n:\n        return False",
     "    return True\n    n = len(left)\n    if len(right) != n:\n        return False"),
    ("invariant-test-uses-first-point",
     "        if apply(g, mask) != mask:\n            continue\n        dim = mask.bit_count() - 1",
     "        if (apply(g, mask) & low) != low:\n            continue\n        dim = mask.bit_count() - 1"),
]


def run_suite():
    started = time.time()
    try:
        result = subprocess.run(
            [sys.executable, "-B", "-m", "unittest"] + TESTS,
            cwd=HERE, capture_output=True, text=True, timeout=int(os.environ.get('MUTANT_TIMEOUT', '420')))
        return result.returncode == 0, (time.time() - started), result.stderr[-800:]
    except subprocess.TimeoutExpired:
        return False, time.time() - started, "TIMEOUT"


def main():
    with open(MODULE, encoding="utf-8") as handle:
        original = handle.read()
    only = os.environ.get("MUTATE_ONLY")
    rows = []
    try:
        for index, (name, old, new) in enumerate(MUTATIONS):
            if only is not None and str(index) != only:
                continue
            if old not in original:
                rows.append((name, "NOT-APPLIED", 0.0, "pattern missing"))
                print("%-34s NOT-APPLIED" % name)
                continue
            with open(MODULE, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(original.replace(old, new, 1))
            ok, elapsed, tail = run_suite()
            status = "SURVIVED" if ok else ("TIMEOUT" if tail == "TIMEOUT" else "caught")
            rows.append((name, status, elapsed, tail))
            print("%-34s %-9s %5.1fs" % (name, status, elapsed))
            sys.stdout.flush()
    finally:
        with open(MODULE, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(original)
    caught = sum(1 for row in rows if row[1] in ("caught", "TIMEOUT"))
    print("caught %d of %d" % (caught, len(rows)))
    with open(os.path.join(HERE, "mutation.log"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("round 115 mutation harness\n\n")
        for name, status, elapsed, tail in rows:
            handle.write("%-34s %-9s %5.1fs\n" % (name, status, elapsed))
            if status == "SURVIVED":
                handle.write("    last lines:\n    %s\n" % tail.replace("\n", "\n    "))
        handle.write("\ncaught %d of %d\n" % (caught, len(rows)))
    return 0 if caught == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
