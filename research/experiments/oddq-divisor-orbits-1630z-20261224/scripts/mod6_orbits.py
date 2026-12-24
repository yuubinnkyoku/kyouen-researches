"""M=6 orbit blocks (mod-6 blocks) across primes + ATOM-ORBIT re-verification
(K3204, session 1630z).

Reads outputs/cprime_data_q{q}.json written by divisor_orbits.py (fresh
extraction from the 0400z core kit; no geometry rebuild) and, when
available, the E3K canonical atoms of the 1550z sector kit
(outputs/atoms_all.json, verbatim copy of
research/experiments/oddq-q71-sectors-1550z-20261224/outputs/atoms_all.json).

Per prime q:
  MO1  build the iota-orbits of a -> d-a on Z/6 (iota = involution of the
       class-pair structure reduced mod 6) and the induced partition of
       the pair set into mod-6 blocks B_[r] = {P : rep(P) mod 6 in orbit}.
  MO2  tP zero-sum of every mod-6 block (theorem: holds iff 6 is a proper
       divisor of ncls, i.e. 3 | h and q >= 11).
  MO3  cross-check of the fresh extraction against the 1550z atoms file:
       d, pair-rep set, and tP values must agree exactly (convention
       alignment between the two independent extraction stacks).
  MO4  ATOM-ORBIT (conjectured): each E3K canonical atom is contained in
       one mod-6 block; for k = dim ker B / 2 = 1 the three atoms ARE the
       three blocks; for k = 2 each block is the union of exactly 2 atoms
       (2:1 subdivision, q=59). Atom zero-sums recomputed from fresh tP.
  MO5  s-block action: s(pair(c)) = pair(c+h) (K3177 NEG-pair) induces
       s: B_[r] -> B_[r+h mod 6] on mod-6 blocks (well defined because
       3 | h at every shadow exception); checked against the atom-level
       s_action_on_atoms of the 1550z file: the induced block permutation
       must be the orbit shift r -> r+h mod 6.
  MO6  M=3 blocks (when 3 | ncls) against the published SZ4 of the 1550z
       kit (outputs/sector_analysis.json, verbatim copy): the fixed
       iota-orbit r* = d*inv2 mod 3 must equal the published preserved
       sector r, block sizes must equal |S| = h/3 and |M| = 2h/3, and
       both blocks must be zero-sum (independent reproduction of SZ4).

Usage: python3 scripts/mod6_orbits.py Q...   (from kit root)
Writes outputs/mod6_orbits.json.
"""
import sys
import json

sys.path.insert(0, 'scripts')

from divisor_orbits import iota_orbits


def mod6_blocks(data):
    """Blocks of the pair set induced by iota-orbits on Z/6.
    Returns (orbs, blocks) with blocks[k] = sorted list of pair reps in
    the block of orbs[k]."""
    d, ncls = data['d'], data['ncls']
    orbs = iota_orbits(d, 6)
    oidx = {}
    for k, (a, b) in enumerate(orbs):
        oidx[a] = k
        oidx[b] = k
    blocks = [[] for _ in orbs]
    for p in data['pairs']:
        k = oidx[p['P'] % 6]
        blocks[k].append(p['P'])
    return orbs, [sorted(b) for b in blocks]


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
    try:
        with open('outputs/atoms_all.json') as f:
            atoms_all = json.load(f)
    except FileNotFoundError:
        atoms_all = {}
    try:
        with open('outputs/sector_analysis.json') as f:
            sector_analysis = json.load(f)
    except FileNotFoundError:
        sector_analysis = {}
    out = {}
    for q in qs:
        try:
            with open(f'outputs/cprime_data_q{q}.json') as f:
                data = json.load(f)
            data_source = 'fresh_extraction'
        except FileNotFoundError:
            # q=59 is too large for direct model construction with the
            # 0400z core stack; fall back to the published atoms file
            # (d, full pair-rep list, tP) as the data source.
            at0 = atoms_all.get(str(q))
            if at0 is None:
                print(f'q={q}: no cprime_data_q{q}.json and no atoms entry, skip', flush=True)
                continue
            data = {
                'q': q, 'd': at0['d'], 'h': at0['h'], 'ncls': 2 * at0['h'],
                'pairs': [{'P': P, 'i2': (at0['d'] - P) % (2 * at0['h']),
                           'tP': at0['tP'][str(P)]} for P in at0['pairs']],
            }
            data_source = 'atoms_all_1550z'
        d, h, ncls = data['d'], data['h'], data['ncls']
        tP = {p['P']: p['tP'] for p in data['pairs']}
        orbs, blocks = mod6_blocks(data)
        sums = [sum(tP[P] for P in b) % q for b in blocks]
        proper6 = (ncls % 6 == 0 and ncls // 6 > 1)  # 6 | ncls and 6 < ncls
        rec = {
            'q': q, 'd': d, 'h': h, 'ncls': ncls,
            'data_source': data_source,
            'orbits_mod6': orbs,
            'blocks': blocks,
            'block_sums': sums,
            'all_zero_sum': all(s == 0 for s in sums),
            'h_div3': (h % 3 == 0),
            '6_proper_divisor': proper6,
            'theorem_predicts': proper6,
        }
        rec['matches_theorem'] = (rec['all_zero_sum'] == rec['theorem_predicts'])
        # MO3/MO4/MO5 against the 1550z atoms file
        at = atoms_all.get(str(q))
        if at is not None:
            repset = sorted(p['P'] for p in data['pairs'])
            assert at['d'] == d, ('d mismatch', q, at['d'], d)
            assert sorted(at['pairs']) == repset, ('pair-rep set mismatch', q)
            for k, v in at['tP'].items():
                assert tP[int(k)] == v, ('tP mismatch', q, k, tP[int(k)], v)
            rec['tP_crosscheck_1550z'] = True
            atoms = [sorted(a) for a in at['atoms']]
            kdim = at['dim_ker_B'] // 2
            # MO4 containment
            block_of = {}
            contained = True
            atoms_per_block = [0] * len(blocks)
            for ai, atom in enumerate(atoms):
                hit = [bi for bi, b in enumerate(blocks)
                       if set(atom) <= set(b)]
                if len(hit) != 1:
                    contained = False
                    break
                block_of[ai] = hit[0]
                atoms_per_block[hit[0]] += 1
            rec['atom_block_containment'] = contained
            if contained:
                rec['atoms_per_block'] = atoms_per_block
                rec['atom_equals_block_k1'] = (
                    kdim == 1 and
                    sorted(map(sorted, atoms)) == sorted(map(sorted, blocks)))
                rec['atom_2to1_subdivision_k2'] = (
                    kdim == 2 and all(c == 2 for c in atoms_per_block))
                # atom zero-sums from fresh tP
                rec['atom_sums_fresh'] = [
                    sum(tP[P] for P in atom) % q for atom in atoms]
                # MO5: induced block permutation vs shift r -> r+h mod 6
                sa = at['s_action_on_atoms']
                induced = {}
                consistent = True
                for ai in range(len(atoms)):
                    b_from = block_of[ai]
                    b_to = block_of[sa[ai]]
                    if b_from in induced and induced[b_from] != b_to:
                        consistent = False
                    induced[b_from] = b_to
                # predicted: orbit {a, d-a} -> orbit {a+h, d-a+h} mod 6
                pred = {}
                for bi, (a, b) in enumerate(orbs):
                    tgt = tuple(sorted(((a + h) % 6, (b + h) % 6)))
                    for bj, o in enumerate(orbs):
                        if tuple(sorted(o)) == tgt:
                            pred[bi] = bj
                rec['s_block_induced'] = induced
                rec['s_block_predicted'] = pred
                rec['s_block_consistent'] = (consistent and induced == pred)
        # MO6: M=3 blocks vs published SZ4 (1550z kit)
        sz4 = (sector_analysis.get('SZ4_sector_zerosum') or {}).get(str(q))
        if sz4 is not None and ncls % 3 == 0:
            orbs3 = iota_orbits(d, 3)
            oidx3 = {}
            for k, (a, b) in enumerate(orbs3):
                oidx3[a] = k
                oidx3[b] = k
            sums3 = {}
            sizes3 = {}
            for k, o in enumerate(orbs3):
                mem = [p['P'] for p in data['pairs'] if oidx3[p['P'] % 3] == k]
                sizes3[k] = len(mem)
                sums3[k] = sum(tP[P] for P in mem) % q
            fixed = [k for k, (a, b) in enumerate(orbs3) if a == b]
            assert len(fixed) == 1
            fk = fixed[0]
            rstar = orbs3[fk][0]
            rec['MO6'] = {
                'r_star': rstar,
                'published_r': sz4['r'],
                'fixed_block_size': sizes3[fk],
                'published_S': sz4['|S|'],
                'pair_block_size': sizes3[1 - fk],
                'published_M': sz4['|M|'],
                'both_zero_sum': all(s == 0 for s in sums3.values()),
                'match': (rstar == sz4['r']
                          and sizes3[fk] == sz4['|S|']
                          and sizes3[1 - fk] == sz4['|M|']),
            }
        out[str(q)] = rec
        line = (f"q={q}: 3|h={rec['h_div3']} proper6={rec['6_proper_divisor']} "
                f"zerosum={rec['all_zero_sum']} "
                f"match={rec['matches_theorem']}")
        if 'tP_crosscheck_1550z' in rec:
            line += (f" | atoms: contained={rec.get('atom_block_containment')}"
                     f" k1eq={rec.get('atom_equals_block_k1')}"
                     f" k2sub={rec.get('atom_2to1_subdivision_k2')}"
                     f" s_block={rec.get('s_block_consistent')}")
        if 'MO6' in rec:
            m6 = rec['MO6']
            line += (f" | MO6(SZ4): r*={m6['r_star']}=={m6['published_r']}"
                     f" sizes={m6['fixed_block_size']}/{m6['pair_block_size']}"
                     f" zerosum={m6['both_zero_sum']} match={m6['match']}")
        print(line, flush=True)
    with open('outputs/mod6_orbits.json', 'w') as f:
        json.dump(out, f, indent=1)
    print('ALL DONE', flush=True)


if __name__ == '__main__':
    main()
