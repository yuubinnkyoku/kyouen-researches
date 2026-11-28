#!/usr/bin/env python3
"""Structural invariants for each of the 13 PG(2,5) s=4 orbit reps."""
import json
from itertools import combinations
from explore import (Q, PTS, PIDX, LINES, through, line_thru, is_safe,
                    is_maximal, popcount, mask_of, pts_of, line_hist,
                    mat_apply_perm, build_group, perm_apply_mask, GENS)

def build_all():
    G = build_group()
    return G

def secant_class(S):
    """for each line index: |L∩S|"""
    return [len(L & S) for L in LINES]

def stab_perms(G, m):
    return [g for g in G if perm_apply_mask(g, m) == m]

def point_orbits_of_stab(stab):
    seen = set()
    orbits = []
    for p in range(31):
        if p in seen:
            continue
        o = {g[p] for g in stab}
        seen |= o
        orbits.append(sorted(o))
    return orbits

def all_conics():
    """6-arcs = conics (Segre, q odd). Enumerate all 6-subsets that are arcs."""
    conics = []
    # fast: enumerate 6-subsets of each line-free... brute force over combinations of 31 is 736k -> ok-ish but slow in python. Use: every conic = 5 points determine; simpler: iterate over 6-subsets with no 3 collinear using pair-line pruning.
    pts = list(range(31))
    pair_line = {}
    for a, b in combinations(pts, 2):
        pair_line[(a, b)] = line_thru(a, b)
    for c6 in combinations(pts, 6):
        ok = True
        # check no 3 collinear
        for a, b in combinations(c6, 2):
            L = pair_line[(a, b)]
            # count how many of c6 on L
            cnt = sum(1 for x in c6 if x in L)
            if cnt > 2:
                ok = False
                break
        if ok:
            conics.append(frozenset(c6))
    return conics

def tangent_lines(C):
    """lines meeting C in exactly 1 point"""
    return [L for L in LINES if len(L & C) == 1]

def point_type_vs_conic(p, C, tangents):
    """internal: 0 tangents through p; external: 2 tangents (p not on C)"""
    if p in C:
        return 'on'
    t = sum(1 for L in tangents if p in L)
    return 'internal' if t == 0 else ('external' if t == 2 else f'ERR{t}')

def main():
    G = build_all()
    data = json.load(open('ref/orbits25s4.json'))
    conics = all_conics()
    print("conics:", len(conics))
    assert len(conics) == 3100
    rep2coniccount = {}
    for size in ('13', '14', '15', '16'):
        for o in data['sizes'][size]['orbits']:
            m = int(o['rep'], 16)
            S = pts_of(m)
            assert is_safe(S) and is_maximal(S)
            stab = stab_perms(G, m)
            pobs = point_orbits_of_stab(stab)
            pob_in = sorted(sorted(x for x in ob if x in S) for ob in pobs if any(x in S for x in ob))
            sc = secant_class(S)
            z = [i for i, c in enumerate(sc) if c == 0]
            onelines = [i for i, c in enumerate(sc) if c == 1]
            # 0-secant line intersection structure
            zlines = [LINES[i] for i in z]
            zpairs = {}
            for a, b in combinations(range(len(zlines)), 2):
                inter = zlines[a] & zlines[b]
                k = len(inter)
                zpairs[k] = zpairs.get(k, 0) + 1
            # pairwise intersection points of 0-secants: inside or outside S?
            zint_in = set()
            for a, b in combinations(range(len(zlines)), 2):
                inter = zlines[a] & zlines[b]
                zint_in |= (inter & S)
            # conic analysis
            cons_in = [C for C in conics if C <= S]
            rep2coniccount[f"{size}-{o['id']}"] = len(cons_in)
            # for each conic in S: type profile of S\C
            prof = {}
            for C in cons_in:
                tang = tangent_lines(C)
                types = tuple(sorted(point_type_vs_conic(p, C, tang).replace('internal','I').replace('external','E') for p in S - C))
                prof[types] = prof.get(types, 0) + 1
            # per-point profile: multiset of secant counts through p (for p in S)
            pp = {}
            for p in sorted(S):
                key = tuple(sorted(len(through[p][k] & S) for k in range(6)))
                pp[key] = pp.get(key, 0) + 1
            # 5-arc count in S
            n5 = 0
            # count 5-arcs: 5-subsets no 3 collinear
            Sl = sorted(S)
            pair_line = {}
            for a, b in combinations(Sl, 2):
                pair_line[(a, b)] = line_thru(a, b)
            for c5 in combinations(Sl, 5):
                ok = True
                for a, b in combinations(c5, 2):
                    if sum(1 for x in c5 if x in pair_line[(a, b)]) > 2:
                        ok = False
                        break
                if ok:
                    n5 += 1
            print(f"--- size-{size} orbit{o['id']} (size {o['size']}, stab {o['stabilizer_order']})")
            print("  stab point-orbits inside S:", [len(x) for x in pob_in], " full:", sorted(len(x) for x in pobs))
            print("  hist:", line_hist(m), " 0-secants:", len(z), " pairs:", zpairs, " z-int points in S:", len(zint_in))
            print("  1-secants:", len(onelines))
            print("  conics in S:", len(cons_in), " S\\C type profiles (top):", sorted(prof.items(), key=lambda kv: -kv[1])[:4])
            print("  5-arcs in S:", n5)
            print("  per-point secant profiles:", sorted(pp.items()))
    print("conic counts:", json.dumps(rep2coniccount))
    json.dump(rep2coniccount, open('conic_counts_recomputed.json', 'w'))

if __name__ == '__main__':
    main()
