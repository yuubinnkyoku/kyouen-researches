#!/usr/bin/env python3
"""
z1census.py - census of the z=1 row all-A/B-children==2 configurations.

CONTEXT. K3642's strong form (NO-ALL2) was published as "at even R, all A/B
children never equal 2, for z in {0,1}". The z=0 part was checked DIRECTLY by
o2census.py (0 occurrences, s<=20, d<=16). The z=1 part was only INFERRED from
the z=1 option-set type census ({2} and {2,3} absent) - an invalid inference,
because all-AB-children==2 with C-entry in {0,1} yields types {0,2} / {1,2},
which the same census found present (x67 / x73).

This script documents the refutation and the structure of the z=1 configs:

- C1: z=1 all-AB-2 census (s<=14, d<=12, even R): 54 configs; minimal witness
      X=(1,1,1), d=1, R=4 (B-child (1,1)@z=2 has value 2, C-entry 1, O={1,2},
      cell value 0).
- C2: pure-stock subfamily (1^k) at d=k-2, k>=3: PRESENT for all k in range.
      This is an infinite PROVED family: by Theorem AO (K3641) the B-child
      (1^(k-1)) on the z=2 row takes value 2 exactly on the anti-diagonal
      d = (k-1)-2+1 = k-2, and it is the only A/B child.
- C3: mixed subfamily (a,a,1^j) at d=j (a>=2): present throughout the range;
      extra occurrences (e.g. (3,3,1,1,1,1,1) at d=1 and d=5) are listed.
- C4: z=0 direct re-check in the same range: 0 configs (consistent with
      o2census).
- C5: DS-WIN window check (corollary of Theorem DS, K3644): every all-AB-2
      config with a token >= 2 satisfies d <= s+z-4; pure stock satisfies
      d <= s+z-3. Verified for z in {1,2,3,4} over the census ranges.
- C6: sanity: the same detection logic finds the known z=2 witness (3), d=1.

Engine pin: engine.py (git-blob 447f639d).
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(5000000)

exec(open("engine.py").read())


def abvals(X, d, z):
    """Values of all A/B children of (s+d, X, z)."""
    s = sum(X)
    R = s + d
    vals = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            vals.append(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            vals.append(H(R - 1, Y, z + 1))
    return vals


def allab2(X, d, z):
    vals = abvals(X, d, z)
    R = sum(X) + d
    return R % 2 == 0 and len(vals) > 0 and all(v == 2 for v in vals)


def main():
    print("z1census.py - z=1 row all-A/B-children==2 census (K3642 strong-form refutation)")
    print()

    # C1: full z=1 census, same range as the o2census z=1 type census
    configs = []
    for s in range(1, 15):
        for X in partitions(s):
            for d in range(1, 13):
                if allab2(X, d, 1):
                    configs.append((s, X, d))
    print("C1 z=1 all-AB-2 configs (s<=14, d<=12, even R): %d" % len(configs))
    for (s, X, d) in configs:
        print("   s=%2d X=%-24s d=%2d R=%2d" % (s, X, d, s + d))
    minw = min(configs, key=lambda t: (t[2] + t[0], t[0]))
    print("   minimal witness: X=%s d=%d R=%d" % (minw[1], minw[2], minw[0] + minw[2]))
    print("   engine check: H(4,(1,1,1),1)=%d  B-child H(3,(1,1),2)=%d  C-entry=%d"
          % (H(4, (1, 1, 1), 1), H(3, (1, 1), 2), 1 ^ H(3, (1, 1, 1), 0)))
    print()

    # C2: pure-stock family (1^k) at d=k-2
    ok = True
    for k in range(3, 15):
        X = (1,) * k
        d = k - 2
        present = allab2(X, d, 1) if d <= 12 else None
        if d <= 12 and not present:
            ok = False
            print("C2 FAIL k=%d" % k)
    print("C2 pure-stock (1^k) at d=k-2, k=3..14 (d<=12): %s" % ("ALL PRESENT" if ok else "FAIL"))
    print("   (proved infinite family: AO z=2 anti-diagonal d=(k-1)-1=k-2 for the B-child)")
    print()

    # C3: mixed family (a,a,1^j) at d=j
    fam = []
    extras = []
    for (s, X, d) in configs:
        if X == (1,) * s:
            continue
        # check (a,a,1^j) with d==j
        isfam = False
        if len(X) >= 3:
            a = X[0]
            j = len(X) - 2
            if X[1] == a and X[2:] == (1,) * j and all(x == 1 for x in X[2:]) and d == j:
                isfam = True
        if isfam:
            fam.append((s, X, d))
        else:
            extras.append((s, X, d))
    print("C3 mixed (a,a,1^j) at d=j family members: %d" % len(fam))
    print("   extras (mixed configs off the main family): %d" % len(extras))
    for (s, X, d) in extras:
        print("   extra: s=%2d X=%-24s d=%2d" % (s, X, d))
    print()

    # C4: z=0 direct re-check in the same range
    n0 = 0
    for s in range(1, 15):
        for X in partitions(s):
            for d in range(1, 13):
                if allab2(X, d, 0):
                    n0 += 1
    print("C4 z=0 all-AB-2 configs (s<=14, d<=12): %d (expect 0; o2census direct check)"
          % n0)
    print()

    # C5: DS-WIN window check over z in {1,2,3,4}
    bad = 0
    tot = 0
    for z in range(1, 5):
        smax = 13 if z >= 2 else 14
        dmax = 11 if z >= 2 else 12
        for s in range(1, smax + 1):
            for X in partitions(s):
                for d in range(1, dmax + 1):
                    if allab2(X, d, z):
                        tot += 1
                        if max(X) >= 2:
                            if d > s + z - 4:
                                bad += 1
                                print("C5 VIOLATION (mixed): z=%d X=%s d=%d > %d" % (z, X, d, s + z - 4))
                        else:
                            if d > s + z - 3:
                                bad += 1
                                print("C5 VIOLATION (pure): z=%d X=%s d=%d > %d" % (z, X, d, s + z - 3))
    print("C5 DS-WIN window check: %d all-AB-2 configs over z=1..4, violations: %d"
          % (tot, bad))
    print()

    # C6: sanity - detection logic finds the known z=2 witness
    got = allab2((3,), 1, 2)
    print("C6 sanity: z=2 witness X=(3) d=1 detected: %s" % got)

    allok = (len(configs) > 0 and ok and n0 == 0 and bad == 0 and got)
    print()
    print("ALL CHECKS: %s" % ("PASS" if allok else "FAIL"))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
