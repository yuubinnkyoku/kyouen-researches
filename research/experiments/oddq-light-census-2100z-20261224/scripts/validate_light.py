#!/usr/bin/env python3
"""Validate light_cprime extraction against all published cprime data.

Published inputs are read from a deps/ directory (byte-exact copies of the
published extraction JSONs; see MANIFEST-dependencies.txt for repo paths +
sha256).  Run:
    python3 validate_light.py [deps_dir]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from light_cprime import extract_light

# q -> (published filename, source kit) ; all sha256 in MANIFEST-dependencies
DEPS = {
    3: 'cprime_small.json', 5: 'cprime_small.json', 7: 'cprime_small.json',
    11: 'cprime_small.json', 13: 'cprime_small.json', 17: 'cprime_small.json',
    19: 'cprime_small.json',
    59: 'cprime_data_q59.json', 67: 'cprime_data_q67.json',
    71: 'cprime_data_q71.json', 73: 'cprime_data_q73.json',
    79: 'cprime_data_q79.json', 83: 'cprime_data_q83.json',
    89: 'cprime_data_q89.json',
}


def load_pub(q, deps):
    fn = DEPS[q]
    d = json.load(open(os.path.join(deps, fn)))
    if isinstance(d, list):
        for e in d:
            if e['q'] == q:
                return e
        raise KeyError(q)
    if d.get('q') == q:
        return d
    raise KeyError(q)


def rebuild_E(D):
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']
    sec = D['sec']
    row_of_tau = {r['tau']: r for r in rows}
    u = {P: row_of_tau[P]['tang_D'][0] * row_of_tau[P]['tang_D'][1]
         for P in pairs}
    E = []
    for r in rows:
        j, tau = r['j'], r['tau']
        d1 = r['tang_D'][0]
        E.append([d1 if P == tau else
                  sec[f'{j}_{P}'][1] * (1 if sec[f'{j}_{P}'][0] == 1 else u[P])
                  for P in pairs])
    return E, pairs


def gf2_kernel(B):
    h = len(B[0])
    rowsB = [sum(1 << c for c in range(h) if r[c]) for r in B]
    pivots = []
    r0 = 0
    for c in range(h):
        mask = 1 << c
        p = None
        for i in range(r0, len(rowsB)):
            if rowsB[i] & mask:
                p = i
                break
        if p is None:
            continue
        rowsB[r0], rowsB[p] = rowsB[p], rowsB[r0]
        for i in range(len(rowsB)):
            if i != r0 and rowsB[i] & mask:
                rowsB[i] ^= rowsB[r0]
        pivots.append(c)
        r0 += 1
        if r0 == len(rowsB):
            break
    free = [c for c in range(h) if c not in pivots]
    basis = []
    for f in free:
        v = 1 << f
        for ridx, c in enumerate(pivots):
            if (rowsB[ridx] >> f) & 1:
                v |= 1 << c
        basis.append(v)
    return len(free), basis


def dim_ker(D):
    E, pairs = rebuild_E(D)
    h = len(E)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    dim, basis = gf2_kernel(B)
    return dim, basis, E, pairs


def atoms_of(basis, pairs):
    cols = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        cols.setdefault(c, []).append(P)
    return sorted(sorted(v) for c, v in cols.items() if any(c))


def main():
    deps = sys.argv[1] if len(sys.argv) > 1 else 'deps'
    qs = [3, 5, 7, 11, 13, 17, 19, 59, 67, 71, 73, 79, 83, 89]
    ok_all = True
    for q in qs:
        pub = load_pub(q, deps)
        mine = extract_light(q, verbose=False)
        rep = {'q': q}
        # 1. d, pairs
        rep['d_match'] = pub['d'] == mine['d']
        ptP = {p['P']: p['tP'] for p in pub['pairs']}
        peps = {p['P']: p['epsP'] for p in pub['pairs']}
        m_pairs = {p['P'] for p in mine['pairs']}
        rep['pairs_match'] = (m_pairs == set(ptP) and
            all(ptP[p['P']] == p['tP'] and peps[p['P']] == p['epsP']
                for p in mine['pairs']))
        # 2. rows by tau: t_j exact, tang_D/sec up to per-row sign
        pub_rows = {r['tau']: r for r in pub['rows']}
        my_rows = {r['tau']: r for r in mine['rows']}
        rep['tau_sets'] = set(pub_rows) == set(my_rows)
        sign_ok = True
        t_ok = True
        sec_ok = True
        if rep['tau_sets']:
            signs = {}
            for tau, mr in my_rows.items():
                pr = pub_rows[tau]
                if pr['t_j'] != mr['t_j']:
                    t_ok = False
                s = 1 if pr['tang_D'][0] == mr['tang_D'][0] else -1
                if pr['tang_D'][1] != s * mr['tang_D'][1]:
                    sign_ok = False
                signs[tau] = s
            my_j_of_tau = {r['tau']: r['j'] for r in mine['rows']}
            pub_j_of_tau = {r['tau']: r['j'] for r in pub['rows']}
            for key, (sel, dl) in mine['sec'].items():
                mj, Pp = key.split('_')
                mj = int(mj)
                Pp = int(Pp)
                tau_my = [r['tau'] for r in mine['rows']
                          if r['j'] == mj][0]
                pj = pub_j_of_tau[tau_my]
                psel, pdl = pub['sec'][f'{pj}_{Pp}']
                if psel != sel or pdl != signs[tau_my] * dl:
                    sec_ok = False
        rep['t_ok'] = t_ok
        rep['sign_ok'] = sign_ok
        rep['sec_ok'] = sec_ok
        # 3. kernel-level: dim, atoms
        dpub, bpub, Epub, pairsp = dim_ker(pub)
        dmine, bmine, Emine, pairs = dim_ker(mine)
        rep['dim_pub'] = dpub
        rep['dim_mine'] = dmine
        rep['dim_match'] = dpub == dmine
        rep['atoms_match'] = (dpub == dmine and
            (dpub == 0 or atoms_of(bpub, pairsp) == atoms_of(bmine, pairs)))
        # 4. E up to row sign check
        if rep['tau_sets'] and sign_ok:
            my_by_tau = {r['tau']: r for r in mine['rows']}
            u_mine = {P: my_by_tau[P]['tang_D'][0] * my_by_tau[P]['tang_D'][1]
                      for P in pairs}
            Em = []
            for r in pub['rows']:
                tau = r['tau']
                mr = my_by_tau[tau]
                s = 1 if r['tang_D'][0] == mr['tang_D'][0] else -1
                row = []
                for P in pairs:
                    if P == tau:
                        row.append(s * mr['tang_D'][0])
                    else:
                        sel, dl = mine['sec'][f"{mr['j']}_{P}"]
                        row.append(s * dl * (1 if sel == 1 else u_mine[P]))
                Em.append(row)
            match = all(Em[i][c] == Epub[i][c]
                        for i in range(len(Epub))
                        for c in range(len(Epub[0])))
            rep['E_exact_up_to_sign'] = match
        else:
            rep['E_exact_up_to_sign'] = False
        stat = all(rep.get(k, True) for k in
                   ['d_match', 'pairs_match', 'tau_sets', 't_ok', 'sign_ok',
                    'sec_ok', 'dim_match', 'atoms_match',
                    'E_exact_up_to_sign'])
        ok_all = ok_all and stat
        print(f"q={q}: d={rep['d_match']} pairs={rep['pairs_match']} "
              f"tau={rep['tau_sets']} t={rep['t_ok']} sign={rep['sign_ok']} "
              f"sec={rep['sec_ok']} dim {rep['dim_pub']}/{rep['dim_mine']} "
              f"atoms={rep['atoms_match']} E±={rep['E_exact_up_to_sign']} "
              f"{'OK' if stat else 'FAIL'}", flush=True)
    print("ALL OK" if ok_all else "SOME FAIL")


if __name__ == '__main__':
    main()
