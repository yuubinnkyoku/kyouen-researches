"""Census aggregate distributions + F2 rowspace parity membership tests.
Read-only tracked inputs. Writes results JSON in same scratch dir.
"""
import sys, os, json, collections, itertools, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base_model as M

def mask_values(mask):
    sel = [(mask >> M.cand[j]) & 1 for j in range(372)]
    E = {pr: sum(sel[j] for j in js) for pr, js in M.E_var.items()}
    ZV = sum(sel[j] for j in M.ZVars)
    mvals = {ab: sel[j] for ab, j in M.MM_var.items()}
    S = {q: sum(sel[j] for j, meta in M.sing_meta.items() if meta[2] == q) for q in range(12)}
    sOT = {key: sum(sel[j] for j in js) for key, js in M.OT.items()}
    return sel, E, ZV, mvals, S, sOT

def main():
    t0 = time.time()
    R41 = os.path.join(M.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv')
    masks = []
    with open(R41) as f:
        for line in f:
            if line.startswith('#') or not line.strip(): continue
            lab, hx = line.rstrip('\n').split('\t')
            masks.append(int(hx, 16))
    O6A = sorted(pr for pr in M.O6 if pr[0] < 6)
    O6B = sorted(pr for pr in M.O6 if pr[0] >= 6)
    Eo_pairs = sorted(M.Ecross - M.O6)
    dist = collections.defaultdict(collections.Counter)
    # value distributions for named aggregates
    def add(name, val): dist[name][val] += 1
    for mask in masks:
        sel, E, ZV, mvals, S, sOT = mask_values(mask)
        k = sum(sel[q] for q in M.pvar)
        e0A = sum(E[p] for p in O6A); e0B = sum(E[p] for p in O6B)
        Eo = sum(E[p] for p in Eo_pairs)
        EA = sum(E[p] for p in E if p[0] < 6); EB = sum(E[p] for p in E if p[0] >= 6)
        MM = sum(mvals.values())
        add('k', k); add('E0A', e0A); add('E0B', e0B); add('Eo', Eo)
        add('EA', EA); add('EB', EB); add('Z', ZV); add('MM', MM)
        for pr in sorted(E): add('E[%d,%d]' % pr, E[pr])
        for q in range(12): add('S%d' % q, S[q])
        for key in sorted(sOT): add('s_%d_%d' % key, sOT[key])
        for ab in sorted(mvals):
            pass
        # MM row/col sums and colour-block sums
        for a in M.MA:
            add('MMrow_%d%d' % a, sum(mvals[(a, b)] for b in M.MB))
        for b in M.MB:
            add('MMcol_%d%d' % b, sum(mvals[(a, b)] for a in M.MA))
        MMXXA = sum(mvals[(a, b)] for a in M.MA if a[0] in M.XA for b in M.MB)
        MMYYA = sum(mvals[(a, b)] for a in M.MA if a[0] in M.YA for b in M.MB)
        MMXXB = sum(mvals[(a, b)] for b in M.MB if b[0] in M.XB for a in M.MA)
        MMYYB = sum(mvals[(a, b)] for b in M.MB if b[0] in M.YB for a in M.MA)
        add('MMXXA', MMXXA); add('MMYYA', MMYYA); add('MMXXB', MMXXB); add('MMYYB', MMYYB)
    out = {k: {str(v): c for v, c in sorted(cnt.items())} for k, cnt in dist.items()}
    print('census masks', len(masks), 'elapsed', time.time() - t0)
    for name in ['k', 'E0A', 'E0B', 'Eo', 'EA', 'EB', 'Z', 'MM', 'MMXXA', 'MMYYA', 'MMXXB', 'MMYYB'] + \
                ['E[%d,%d]' % pr for pr in sorted(M.Ecross)] + ['S%d' % q for q in range(12)] + \
                ['MMrow_%d%d' % a for a in M.MA] + ['MMcol_%d%d' % b for b in M.MB]:
        print(name, out[name])
    json.dump({'n': len(masks), 'dist': out}, open(os.path.join(HERE, 'census_dist.json'), 'w'), indent=1)

    # ---------- F2 rowspace ----------
    # rows: 400 point equations over 372 vars. Build bit vectors as Python ints for Gaussian elim.
    rows = []
    for p in range(400):
        v = 0
        for j in range(372):
            if p in M.h1[j] or p in M.h2[j]:
                v |= 1 << j
        rows.append(v)
    # row-echelon basis keyed by highest bit
    basis = [0] * 372
    def reduce_vec(v, basis):
        for b in range(371, -1, -1):
            if (v >> b) & 1:
                if basis[b]:
                    v ^= basis[b]
                else:
                    return v, b
        return v, -1
    b2 = [0] * 372
    rank = 0
    for v in rows:
        r, b = reduce_vec(v, b2)
        if b >= 0:
            b2[b] = r; rank += 1
    # fully reduced basis for unique normal form
    # eliminate pivot bits from higher rows
    for b in range(372):
        if b2[b]:
            for c in range(b + 1, 372):
                if b2[c] and ((b2[c] >> b) & 1):
                    b2[c] ^= b2[b]
    # now reducing with pivots low->high gives unique normal form? use row echelon with lowest pivot
    # redo: pivots as lowest set bit for normal form
    red = [0] * 372
    for v in rows:
        # reduce existing
        x = v
        for piv in range(372):
            if (x >> piv) & 1 and red[piv]:
                x ^= red[piv]
        if x:
            piv = (x & -x).bit_length() - 1
            # eliminate piv from existing rows
            for q in range(372):
                if red[q] and ((red[q] >> piv) & 1):
                    red[q] ^= x
            red[piv] = x
    rank2 = sum(1 for x in red if x)
    def in_rowspace(v):
        x = v
        for piv in range(372):
            if (x >> piv) & 1:
                if red[piv]: x ^= red[piv]
                else: return None
        return 0
    print('F2 rank', rank, rank2)
    # constants: need y over points such that combination gives parity const = sum y_p dem[p].
    # Determine parity by building augmented rows with RHS bit at position372.
    # Augmented rows with RHS in bit 372 (highest bit); highest-bit echelon basis.
    red_aug = [0] * 373
    for p in range(400):
        x = 0
        for j in range(372):
            if p in M.h1[j] or p in M.h2[j]: x |= 1 << j
        if M.dem[p] % 2: x |= 1 << 372
        while x:
            piv = x.bit_length() - 1
            if red_aug[piv]: x ^= red_aug[piv]
            else:
                red_aug[piv] = x
                break
    def parity_if_forced(v):
        x = v
        while x and x != (1 << 372):
            piv = x.bit_length() - 1
            if red_aug[piv]: x ^= red_aug[piv]
            else: return None
        return 1 if x else 0
    # (basis[372] may be an ordinary row whose highest bit is the RHS bit;
    #  a pure RHS-only row would signal inconsistency, checked below.)
    assert red_aug[372] != (1 << 372), 'parity system inconsistent?'
    # Build group indicators
    def vec_js(js):
        v = 0
        for j in js: v |= 1 << j
        return v
    groups = {}
    for pr, js in M.E_var.items(): groups['E[%d,%d]' % pr] = vec_js(js)
    for q in range(12):
        groups['S%d' % q] = vec_js([j for j, meta in M.sing_meta.items() if meta[2] == q])
    for key, js in M.OT.items(): groups['s_%d_%d' % key] = vec_js(js)
    for ab, j in M.MM_var.items(): groups['m_%d%d_%d%d' % (ab[0][0], ab[0][1], ab[1][0], ab[1][1])] = 1 << j
    groups['Z'] = vec_js(M.ZVars)
    # derived combos
    def xor(*names):
        v = 0
        for n in names: v ^= groups[n]
        return v
    combos = {}
    combos['E0A'] = xor(*['E[%d,%d]' % pr for pr in O6A])
    combos['E0B'] = xor(*['E[%d,%d]' % pr for pr in O6B])
    combos['EA'] = xor(*['E[%d,%d]' % pr for pr in sorted(E for E in M.Ecross if E[0] < 6)])
    combos['EB'] = xor(*['E[%d,%d]' % pr for pr in sorted(E for E in M.Ecross if E[0] >= 6)])
    combos['Eo'] = xor(*['E[%d,%d]' % pr for pr in Eo_pairs])
    for a in M.MA:
        parts = ['m_%d%d_%d%d' % (a[0], a[1], b[0], b[1]) for b in M.MB]
        combos['MMrow_%d%d' % a] = xor(*parts)
    for b in M.MB:
        parts = ['m_%d%d_%d%d' % (a[0], a[1], b[0], b[1]) for a in M.MA]
        combos['MMcol_%d%d' % b] = xor(*parts)
    combos['MM'] = xor(*[k for k in groups if k.startswith('m_')])
    combos['MMXXA'] = xor(*['m_%d%d_%d%d' % (a[0], a[1], b[0], b[1]) for a in M.MA if a[0] in M.XA for b in M.MB])
    combos['MMYYA'] = xor(*['m_%d%d_%d%d' % (a[0], a[1], b[0], b[1]) for a in M.MA if a[0] in M.YA for b in M.MB])
    combos['MMXXB'] = xor(*['m_%d%d_%d%d' % (a[0], a[1], b[0], b[1]) for b in M.MB if b[0] in M.XB for a in M.MA])
    combos['MMYYB'] = xor(*['m_%d%d_%d%d' % (a[0], a[1], b[0], b[1]) for b in M.MB if b[0] in M.YB for a in M.MA])
    combos['S_tot'] = xor(*['S%d' % q for q in range(12)])
    combos['S_A'] = xor(*['S%d' % q for q in M.A])
    combos['S_B'] = xor(*['S%d' % q for q in M.B])
    combos['S_XA'] = xor(*['S%d' % q for q in M.XA]); combos['S_YA'] = xor(*['S%d' % q for q in M.YA])
    combos['S_XB'] = xor(*['S%d' % q for q in M.XB]); combos['S_YB'] = xor(*['S%d' % q for q in M.YB])
    res = {}
    for name, v in list(groups.items()) + list(combos.items()):
        if name.startswith('m_'):
            # individual MM variables not meaningful parity; skip to avoid huge
            continue
        res[name] = parity_if_forced(v)
    # Also rowspace membership without RHS check
    print('--- parity forced? (None=not in rowspace, 0/1 = forced parity) ---')
    for name in sorted(res, key=lambda s: (res[s] is None, s)):
        if res[name] is not None:
            print('FORCED', name, '=', res[name])
    print('not forced:', sum(1 for v in res.values() if v is None), 'of', len(res))
    json.dump({'rank': rank2, 'parity': {k: v for k, v in res.items()}}, open(os.path.join(HERE, 'parity_result.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
