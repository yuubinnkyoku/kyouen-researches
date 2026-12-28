"""Validate new round47 sound cuts against all 37,296 known census masks.
Cut families (all exact sums of point equations or F2 rowspace consequences):
 (P1) E0A even and E0B even (E0A=sum E over O6 pairs in block A, E0B likewise).
 (P2) Let SA8 = the 72 off-pair degree-8 points lying on O6A E-neutral lines
      (equivalently whose unique O6 candidate is in O6A), SB8 = complement 72.
      zA = number of selected zero-meet neutrals covering 4 points of SA8
      (36 of the 72 Z candidates have weight4 on SA8, 36 have weight0).
      EoB = sum E_{pr} over E\\O6 pairs pr contained in block B.
      Then 2*E0A + EoB + 2*zA = 48 + 2k.
      Symmetrically 2*E0B + EoA + 2*zB = 48 + 2k.
"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M

O6A = sorted(pr for pr in M.O6 if pr[0] < 6)
O6B = sorted(pr for pr in M.O6 if pr[0] >= 6)
EoA_pairs = sorted(pr for pr in M.Ecross - M.O6 if pr[0] < 6)
EoB_pairs = sorted(pr for pr in M.Ecross - M.O6 if pr[0] >= 6)
inc = {p: [j for j in range(372) if p in M.h1[j] or p in M.h2[j]] for p in range(400)}
onpair = set(p for q in range(12) for p in M.pairs[q]['d2_points'])
deg8 = set(p for p in M.D2 if p not in onpair and len(inc[p]) == 8)
SA8 = set(p for pr in O6A for j in M.E_var[pr] for p in M.h2[j]) & deg8
SB8 = set(p for pr in O6B for j in M.E_var[pr] for p in M.h2[j]) & deg8
assert len(SA8) == 72 and len(SB8) == 72 and not (SA8 & SB8) and SA8 | SB8 == deg8
Z_SA = [j for j in M.ZVars if sum(1 for p in M.h2[j] if p in SA8) == 4]
Z_SB = [j for j in M.ZVars if j not in set(Z_SA)]
assert len(Z_SA) == 36 and len(Z_SB) == 36
assert all(sum(1 for p in M.h2[j] if p in SB8) == 4 for j in Z_SB)
# Check the incidence weights underlying the derivation.
for pr in O6A:
    assert all(sum(1 for p in M.h2[j] if p in SA8) == 4 for j in M.E_var[pr])
for pr in O6B:
    assert all(sum(1 for p in M.h2[j] if p in SA8) == 0 for j in M.E_var[pr])
for pr in EoA_pairs:
    assert all(sum(1 for p in M.h2[j] if p in SA8) == 0 for j in M.E_var[pr])
for pr in EoB_pairs:
    assert all(sum(1 for p in M.h2[j] if p in SA8) == 2 for j in M.E_var[pr])
for j in M.svars:
    assert sum(1 for p in M.h2[j] if p in SA8) == 2
for j in M.MM_var.values():
    assert sum(1 for p in M.h2[j] if p in SA8) == 0

def main():
    R41 = os.path.join(M.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv')
    masks = []
    with open(R41) as f:
        for line in f:
            if line.startswith('#') or not line.strip(): continue
            _, hx = line.rstrip('\n').split('\t'); masks.append(int(hx, 16))
    t0 = time.time(); bad = {}
    dist = {'E0A': {}, 'E0B': {}, 'EoA': {}, 'EoB': {}, 'zA': {}, 'zB': {}}
    def bump(name, v): dist[name][str(v)] = dist[name].get(str(v), 0) + 1
    def fail(name): bad[name] = bad.get(name, 0) + 1
    for mask in masks:
        sel = [(mask >> M.cand[j]) & 1 for j in range(372)]
        k = sum(sel[q] for q in M.pvar)
        e0A = sum(sel[j] for pr in O6A for j in M.E_var[pr]); e0B = sum(sel[j] for pr in O6B for j in M.E_var[pr])
        EoA = sum(sel[j] for pr in EoA_pairs for j in M.E_var[pr]); EoB = sum(sel[j] for pr in EoB_pairs for j in M.E_var[pr])
        zA = sum(sel[j] for j in Z_SA); zB = sum(sel[j] for j in Z_SB)
        for name, v in [('E0A', e0A), ('E0B', e0B), ('EoA', EoA), ('EoB', EoB), ('zA', zA), ('zB', zB)]: bump(name, v)
        if e0A % 2: fail('E0A_even')
        if e0B % 2: fail('E0B_even')
        if EoA % 2: fail('EoA_even')
        if EoB % 2: fail('EoB_even')
        if 2 * e0A + EoB + 2 * zA != 48 + 2 * k: fail('SA8_equation')
        if 2 * e0B + EoA + 2 * zB != 48 + 2 * k: fail('SB8_equation')
        if e0A + e0B != 12: fail('E0_split_sum')
        if zA + zB != sum(sel[j] for j in M.ZVars): fail('z_split_sum')
    print('masks', len(masks), 'elapsed', round(time.time() - t0, 2))
    for name in dist: print(name, dict(sorted(dist[name].items(), key=lambda kv: int(kv[0]))))
    print('failures', bad if bad else 'NONE (all identities hold on all masks)')
    json.dump({'n': len(masks), 'failures': bad, 'dist': dist,
               'EoA_pairs': EoA_pairs, 'EoB_pairs': EoB_pairs,
               'Z_SA_lines': Z_SA, 'Z_SB_count': len(Z_SB)}, open(os.path.join(HERE, 'newcuts_validation.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
