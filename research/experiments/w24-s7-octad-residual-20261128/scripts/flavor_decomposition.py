#!/usr/bin/env python3
# flavor_decomposition.py — flavor formula decomposition for the W_24 s=7
# octad-residual census (2026-11-28).
# flavor(O,x,S) = 1 + #{3-subsets T of S with q(T) not in S}
#               + [e=5 and S is contained in O'\O for some (|O'^O|=2, x notin O') octad]
# Usage: python3 flavor_decomposition.py <board_w24.txt>
import itertools, sys
from collections import Counter

def main():
    octs = []
    with open(sys.argv[1]) as f:
        f.readline()
        for line in f:
            t = line.split()
            if len(t) == 9 and t[0] == '8':
                octs.append(frozenset(int(v) for v in t[1:]))
    assert len(octs) == 759
    O = octs[0]; x = 0
    sub7 = O - {x}
    outside = [p for p in range(24) if p not in O]
    O4n = [o for o in octs if o != O and len(o & O) == 4 and x not in o]
    O2n = [o for o in octs if o != O and len(o & O) == 2 and x not in o]
    print("route counts: |O'&O|=4 x-notin=%d x-in=%d | |O'&O|=2 x-notin=%d x-in=%d" %
          (len(O4n), 140, len(O2n), 448 - len(O2n)))
    for e in (2, 3, 4, 5):
        dec = Counter()
        for S in itertools.combinations(outside, e):
            cap = sub7 | set(S)
            cs = [len(cap & o) for o in octs]
            if max(cs) >= 8:
                continue
            flavor = sum(1 for v in cs if v == 7)
            n4 = sum(1 for o in O4n if len(o & set(S)) == 3)
            n2 = sum(1 for o in O2n if set(S) <= o) if e == 5 else None
            key = (flavor, n4) if n2 is None else (flavor, n4, n2)
            dec[key] += 1
        print("e=%d:" % e, {k: v for k, v in sorted(dec.items())})

if __name__ == "__main__":
    main()
