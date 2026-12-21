"""Cross-check of danger counts between two independent implementations (K2632 evidence).

Reads lines produced by the reference C++ program (`pair_ref <n> samplecount <cx> <cy> <N> <seed>`):

    n=<n> seed=<s> r=<i> dangers=<d> pairs: a-b c-d ...

For every line the number of dangers is recomputed here from scratch with this package's
own forbidden-set enumeration (`kyouen_lib.forbidden_sets`, exact 3x3 determinant after
translating the first point) and safety oracle (`kyouen_pairing.SafetyOracle`), using the
definition of a danger: a forbidden 4-set T and a reply point y in T \\ S0 such that
U = S0 + pairs(r) for r in T \\ {y}, r != M(y), is safe and U + {M(y)} is safe.

usage: python xcheck_energy.py <n> <cx> <cy>   (cx = cy = -1 means S0 = empty)
"""
import sys

from kyouen_lib import forbidden_sets
from kyouen_pairing import SafetyOracle


def count_dangers(n, s0, mate, quads, oracle):
    in_s0 = set(s0)
    count = 0
    for tm in quads:  # forbidden_sets returns point masks
        t = [p for p in range(n * n) if tm >> p & 1]
        for y in t:
            if y in in_s0:
                continue
            x = mate[y]
            u = set(s0)
            for r in t:
                if r == y or r == x or r in in_s0:
                    continue
                u.add(r)
                u.add(mate[r])
            umask = 0
            for p in u:
                umask |= 1 << p
            if not oracle.is_safe(umask):
                continue
            if oracle.is_safe(umask | (1 << x)):
                count += 1
    return count


def main():
    n, cx, cy = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    s0 = [] if cx < 0 else [cx + n * cy]
    quads = forbidden_sets(n)
    oracle = SafetyOracle(n)
    print(f"python side: n={n} S0={s0} forbidden_sets={len(quads)}", flush=True)
    agree = total = 0
    for line in sys.stdin:
        if not line.startswith("n=") or "pairs:" not in line:
            continue
        head, _, pairs = line.partition("pairs:")
        fields = dict(kv.split("=") for kv in head.split()[1:5])
        cpp_dangers = int(fields["dangers"])
        mate = [-1] * (n * n)
        for pr in pairs.split():
            a, b = (int(v) for v in pr.split("-"))
            mate[a] = b
            mate[b] = a
        py_dangers = count_dangers(n, s0, mate, quads, oracle)
        total += 1
        ok = py_dangers == cpp_dangers
        agree += ok
        print(f"  sample r={fields['r']}: cpp={cpp_dangers} python={py_dangers} {'OK' if ok else 'MISMATCH'}", flush=True)
    print(f"RESULT n={n} S0={s0} samples={total} agree={agree}", flush=True)
    sys.exit(0 if agree == total and total > 0 else 1)


if __name__ == "__main__":
    main()
