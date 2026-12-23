"""
Minimal-certificate statistics for |S|=2 across q: for each S, find whether
a 2-equation certificate exists (two equations with equal column support and
opposite RHS), classify its type, and count. Also record 3-equation certs
when no 2-equation one exists.
"""
import sys, json
from itertools import combinations
from collections import Counter

sys.path.insert(0, 'scripts')
from even_kill_analysis import build_system
from mod4_shadow import shadow_system


def eq_list(sysd, S):
    """Return list of (support_frozenset, rhs, label) for the shadow system."""
    q = sysd['q']; d = sysd['d']; ncls = sysd['ncls']
    Delta = sysd['Delta']; tang = sysd['tang_pair']
    A, b = shadow_system(sysd, S)
    # rebuild labels: same order as shadow_system
    eqs = []
    i = 0
    for j in sysd['asym']:
        tj = tang[j]
        if tj in S:
            eqs.append((frozenset(c for c in range(len(A[0])) if A[i][c]),
                        b[i], ('side', j)))
            eqs.append((frozenset(c for c in range(len(A[0])) if A[i+1][c]),
                        b[i+1], ('mainT', j)))
            i += 2
        else:
            eqs.append((frozenset(c for c in range(len(A[0])) if A[i][c]),
                        b[i], ('mainS', j)))
            i += 1
    assert i == len(A)
    return eqs


def main(qs):
    for q in qs:
        sysd = build_system(q)
        h = sysd['h']
        preps = sysd['pair_reps']
        stats = Counter()
        details = []
        for S in combinations(preps, 2):
            eqs = eq_list(sysd, list(S))
            # 2-equation certs
            found2 = []
            for (s1, r1, l1), (s2, r2, l2) in combinations(eqs, 2):
                if s1 == s2 and r1 != r2:
                    found2.append(tuple(sorted((l1[0], l2[0]))))
            if found2:
                stats['cert2'] += 1
                for f in set(found2):
                    stats['type2_' + str(f)] += 1
            else:
                # 3-equation certs
                found3 = []
                for (e1, e2, e3) in combinations(eqs, 3):
                    s = e1[0] ^ e2[0]  # frozenset symmetric difference is not xor; use parity
                    # parity of columns
                    from collections import defaultdict
                    cnt = defaultdict(int)
                    for e in (e1, e2, e3):
                        for c in e[0]:
                            cnt[c] += 1
                    if all(v % 2 == 0 for v in cnt.values()) and \
                       (e1[1] ^ e2[1] ^ e3[1]) == 1:
                        found3.append(tuple(sorted((e1[2][0], e2[2][0], e3[2][0]))))
                if found3:
                    stats['cert3'] += 1
                    for f in set(found3):
                        stats['type3_' + str(f)] += 1
                else:
                    stats['nocert<=3'] += 1
                details.append(S)
        print(json.dumps({'q': q, 'h': h, 'stats': dict(stats),
                          'needs3': details}))


if __name__ == '__main__':
    main([int(x) for x in sys.argv[1:]])
