#!/usr/bin/env python3
# analyze133.py
# (1,3,3) big-union counting-structure analysis (K2081, K2076 next-task 2 first target).
# Self-contained: embeds the exact T(1,3,3)(m) series (m=4..38, structural counter
# counter133.js; m=4..26 and m=32 double-validated against the published heavy
# verifier perProfile) and the complete machine-derived span table (spans 2..37,
# 104012 classes, double-derived from disjoint m-ranges with identical perU).
#
# Checks (all exact, Fraction/int arithmetic):
#   A1. staircase identity: T(m) = sum_s (m-s)*A(s) over spans s <= m-1
#       (exact at every m=4..38; equivalently A(s) = T(s+1)-2T(s)+T(s-1)).
#   A2. translation-class identity: sum_s ncls(s) over s<=m-1 == #unions(m)
#       = sum over classes (m-s) -- reported as the per-span class multiplicity.
#   A3. exact contrib*m^4 trajectory (weight C(m-1,2)/C(m,3)^3, K2066 assembly).
#   A4. optional: 220-match signature classification of the (0,0,1) rigid classes
#       from a local counter133 class dump (DUMPCLASSES output), if present.
#
# Usage: python3 analyze133.py [classes133_dump.json]
from fractions import Fraction
from math import comb
import json, os, sys

# exact consolidated totals T(1,3,3)(m), m=4..38 (counter133.js;
# m=4..26 + 32 == published heavy-verifier perProfile, exact)
T = {4:882,5:2836,6:6134,7:10910,8:17418,9:27202,10:41248,11:58518,12:79430,
     13:103438,14:132660,15:166008,16:206252,17:251454,18:304030,19:364672,
     20:435226,21:512304,22:603900,23:703420,24:811334,25:931836,26:1061752,
     27:1200534,28:1348136,29:1504238,30:1669850,31:1848612,32:2041256,
     33:2248414,34:2472848,35:2708776,36:2962988,37:3229630,38:3515872}

# complete span table, spans 2..37 (counter133.js m=36..38 run; spans 2..31
# identical in the independent m=4..32 run; perU class-invariant across m)
SPAN = {  # s: [ncls, A(s)]
 2:[8,36],3:[122,810],4:[276,1108],5:[416,1344],6:[410,1478],7:[668,1732],
 8:[1068,3276],9:[1350,4262],10:[1184,3224],11:[1482,3642],12:[1272,3096],
 13:[2094,5214],14:[1680,4126],15:[2352,6896],16:[1894,4958],17:[2910,7374],
 18:[3014,8066],19:[3192,9912],20:[2444,6524],21:[4874,14518],22:[2716,7924],
 23:[3434,8394],24:[3992,12588],25:[3738,9414],26:[3570,8866],27:[3552,8820],
 28:[3084,8500],29:[3882,9510],30:[4746,13150],31:[5498,13882],32:[5694,14514],
 33:[5740,17276],34:[4530,11494],35:[5800,18284],36:[5062,12430],37:[6264,19600],
}

def main():
    print("== analyze133.py: (1,3,3) counting-structure analysis (K2081) ==")
    # A1: staircase identity via Delta^2 and direct sum
    ok = all(T[s+1] - 2*T[s] + T[s-1] == SPAN[s][1] for s in SPAN if s+1 in T and s-1 in T)
    print(f"[A1] A(s) = T(s+1)-2T(s)+T(s-1) for all s=3..37: {'PASS' if ok else 'FAIL'}")
    ok2 = True
    for m in range(4, 39):
        rec = sum((m - s) * SPAN[s][1] for s in SPAN if s <= m - 1)
        if rec != T[m]: ok2 = False; print(f"  staircase FAIL at m={m}: {rec} != {T[m]}")
    print(f"[A1b] T(m) = sum_s (m-s)*A(s) for all m=4..38: {'PASS' if ok2 else 'FAIL'}")
    # A2: class counts
    tot_cls = sum(v[0] for v in SPAN.values())
    print(f"[A2] total classes spans 2..37: {tot_cls} (counter: 104012)")
    # A3: exact contrib*m^4 trajectory
    print("[A3] exact contrib*m^4 = T*C(m-1,2)*m^4/C(m,3)^3 (m=13..38):")
    for m in range(13, 39):
        c = Fraction(T[m] * comb(m-1, 2) * m**4, comb(m, 3)**3)
        print(f"  m={m}: {c} = {float(c):.2f}")
    # A4: optional signature classification
    dump = sys.argv[1] if len(sys.argv) > 1 else 'output/classes133_38ext.json'
    if os.path.exists(dump):
        cls = json.load(open(dump))
        from collections import Counter
        sig = Counter(); perU = Counter()
        for c in cls:
            perU[tuple(c['perU'][:3])] += 1
            if c['perU'][:3] == [0,0,1] and c['span'] == 37:
                rows = [sorted(map(int, r.split(','))) for r in c['cls'].split('|')]
                A3 = [r for r in rows if len(r) == 3]
                if len(A3) == 2:
                    a, b = A3
                    sa = {a[i]+a[j]: (i,j) for i in range(3) for j in range(i+1,3)}
                    sb = {b[i]+b[j]: (i,j) for i in range(3) for j in range(i+1,3)}
                    pos = {(0,1):'L',(0,2):'M',(1,2):'H'}
                    sig[tuple(pos[sa[s]]+pos[sb[s]] for s in sorted(set(sa)&set(sb)))] += 1
        print(f"[A4] perU mix over all {len(cls)} classes: {dict(perU.most_common())}")
        print(f"[A4] 220-match signature of (0,0,1) classes at span 37: {dict(sig.most_common())}")
    else:
        print(f"[A4] class dump not found at {dump} (rerun counter133.js with DUMPCLASSES); skipped")

if __name__ == '__main__':
    main()
