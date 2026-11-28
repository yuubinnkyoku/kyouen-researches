#!/usr/bin/env python3
"""The 3+3 pencil family: v, 3 pencil lines m_i carrying m_i\\{v,e_i}
(4 points), 3 pencil lines n_i carrying a single s_i. |S| = 15.
Safety (lines not through v): |L cap Singles| <= |L cap E| + 1 for all L.
  - collinear singles on l: safe iff |l cap E| >= 2
  - non-collinear singles: safe iff each line s_i s_j meets E
Enumerate all configs, classify maximal ones by orbit."""
import json
from itertools import combinations
from explore import (LINES, through, line_thru, mask_of, is_maximal,
                     build_group, perm_apply_mask)

def main():
    G = build_group()
    data = json.load(open('ref/orbits25s4.json'))
    orbit_of = {}
    for size in ('13', '14', '15', '16'):
        for o in data['sizes'][size]['orbits']:
            m = int(o['rep'], 16)
            oid = f"{size}-{o['id']}"
            for g in G:
                mm = perm_apply_mask(g, m)
                if mm not in orbit_of:
                    orbit_of[mm] = oid

    counts = {}
    mult = {}
    unsafe = 0
    nonmax = 0
    sets_seen = set()
    for v in range(31):
        pl = through[v]
        plpts = [sorted(set(L) - {v}) for L in pl]  # 5 points per pencil line
        nlines = [L for L in LINES if v not in L]
        assert len(nlines) == 25
        for mset in combinations(range(6), 3):
            nset = tuple(i for i in range(6) if i not in mset)
            for e0 in plpts[mset[0]]:
                for e1 in plpts[mset[1]]:
                    l01 = line_thru(e0, e1)
                    for e2 in plpts[mset[2]]:
                        E = frozenset((e0, e1, e2))
                        # precompute base: m-parts
                        basem = set()
                        for i in mset:
                            basem |= set(plpts[i])
                        basem -= E
                        assert len(basem) == 12
                        # --- collinear singles ---
                        for l in nlines:
                            if len(l & E) >= 2:
                                S = frozenset(basem | (l - {v}))
                                # singles = l \ {v}? l has 6 points incl v? no: v notin l.
                                # but singles must lie on n-lines: l meets each pencil line once;
                                # l ∩ m_i might be an e or a chosen point!
                                # singles = l ∩ n_j; but l also meets m-lines: those points
                                # are in basem unless in E -> would add extra points. WRONG:
                                # singles must be exactly 3 points s_j on n-lines.
                                s = frozenset(l & set(plpts[nset[0]]) |
                                              l & set(plpts[nset[1]]) |
                                              l & set(plpts[nset[2]]))
                                if len(s) != 3:
                                    continue
                                # safety for other lines: singles collinear handled;
                                S = frozenset(basem | s)
                                m = mask_of(S)
                                oid = orbit_of.get(m)
                                if oid is None:
                                    if is_maximal(S):
                                        counts['MAX-UNKNOWN'] = counts.get('MAX-UNKNOWN', 0) + 1
                                    else:
                                        nonmax += 1
                                else:
                                    counts[oid + '/col'] = counts.get(oid + '/col', 0) + 1
                                    if m not in sets_seen:
                                        sets_seen.add(m)
                        # --- non-collinear singles ---
                        # allowed pair (i,j) over n-lines: line(s_i,s_j) meets E
                        n0, n1, n2 = [plpts[i] for i in nset]
                        allowed01 = [[bool(line_thru(a, b) & E) for b in n1] for a in n0]
                        allowed02 = [[bool(line_thru(a, b) & E) for b in n2] for a in n0]
                        allowed12 = [[bool(line_thru(a, b) & E) for b in n2] for a in n1]
                        for i, a in enumerate(n0):
                            for j, b in enumerate(n1):
                                if not allowed01[i][j]:
                                    continue
                                Lab = line_thru(a, b)
                                # collinear s3 point on n2:
                                col3 = (set(Lab) & set(n2)) or {None}
                                col3 = list(col3)[0] if col3 else None
                                for k, c in enumerate(n2):
                                    if c == col3:
                                        continue  # collinear handled in the l-loop
                                    if not (allowed02[i][k] and allowed12[j][k]):
                                        continue
                                    S = frozenset(basem | {a, b, c})
                                    m = mask_of(S)
                                    oid = orbit_of.get(m)
                                    if oid is None:
                                        if is_maximal(S):
                                            counts['MAX-UNKNOWN'] = counts.get('MAX-UNKNOWN', 0) + 1
                                        else:
                                            nonmax += 1
                                    else:
                                        counts[oid + '/noncol'] = counts.get(oid + '/noncol', 0) + 1
                                        sets_seen.add(m)
    print("counts:", json.dumps(counts, sort_keys=True, indent=1))
    print("distinct maximal-safe masks from family:", len(sets_seen))
    print("nonmax:", nonmax)
    json.dump({'counts': counts, 'distinct': len(sets_seen), 'nonmax': nonmax},
              open('pencil33_results.json', 'w'))

if __name__ == '__main__':
    main()
