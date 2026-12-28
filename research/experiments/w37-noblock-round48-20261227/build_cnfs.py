"""Round48 independent rebuild of exact round45/46 no-new-block CNFs.

Reads tracked artifacts read-only; writes only scratch/noblock-round48.
Construction (matching round47 REPORT):
  residual.cnf clauses + 12 fixed-P pair units (pv order)
  + unique short singleton-block clauses (first-appearance block order)
  + full 96-literal known-model blocking clauses (known_models.json order).
allvars = residual + units + full blockers (no short clauses).
"""
import os, sys, json, hashlib, itertools

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R41 = os.path.join(ROOT, 'research', 'experiments', 'w37-known-anchor-census-round41-20261227')
KNOWN = os.path.join(ROOT, 'research', 'experiments', 'w37-noblock-round46-20261227', 'known_models.json')
BLOCKS = os.path.join(ROOT, 'research', 'experiments', 'w37-pair-count-round44-20261227', 'known_blocks.json')
OUT = os.path.dirname(os.path.abspath(__file__))

EXPECTED = {
    57: {'allvars': ('1568c82d9021cdccb6f78f0737a461081781a9c320bb9c0bcb554faad4433797', 20732, 364928),
         'both': ('7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303', 20734, 365078)},
    16: {'allvars': ('80fa4d3163ebf5bc98acbfdb05ab534eb751f9c7751c35564c3ade634838d597', 20738, 367685),
         'both': ('02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24', 20752, 368884)},
    18: {'allvars': ('9754d6a12b0783b0b636b2ff0d1d4033d4ad455094f591dadcd3e768ef5f25c7', 20738, 367700),
         'both': ('614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560', 20752, 368898)},
}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def main():
    meta = json.load(open(os.path.join(R40, 'cnf_meta.json')))
    raw_orig = open(os.path.join(R40, 'residual.cnf'), 'rb').read()
    raw = raw_orig.replace(b'\r\n', b'\n')
    assert sha(raw_orig) == meta['cnf_sha256'] == 'cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd'
    assert raw.startswith(b'p cnf 372 20712\n')
    body = raw.split(b'\n', 1)[1]
    res_clauses = body.split(b'\n')
    if res_clauses[-1] == b'':
        res_clauses.pop()
    assert len(res_clauses) == 20712
    for c in res_clauses:
        assert c.endswith(b' 0') and c.count(b' 0') == 1
    lines = meta['lines']; cand = meta['cand']; dem = meta['dem']
    assert len(lines) == 400 and len(cand) == 372 and len(dem) == 400
    inc = [[] for _ in range(400)]
    for j, l in enumerate(cand):
        for p in lines[l]:
            inc[p].append(j)
    d1hits = [sum(1 for p in lines[cand[j]] if dem[p] == 1) for j in range(372)]
    pv = [j for j in range(372) if d1hits[j] == 2]
    sing = [j for j in range(372) if d1hits[j] == 1]
    assert len(pv) == 12 and len(sing) == 144
    # orbit table for pm
    pm_expected = {}
    for line in open(os.path.join(R41, 'pairline_orbit_census_round42.tsv')):
        if line.startswith('#') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        pm_expected[int(p[0])] = int(p[2])
    known = json.load(open(KNOWN))
    block_meta = json.load(open(BLOCKS))
    manifest = {}
    for idx in (57, 16, 18):
        models = known[str(idx)]
        assert len(models) == {57: 8, 16: 14, 18: 14}[idx]
        pm = pm_expected[idx]
        # Validate each known model: 96 sorted selected candidate vars, pair-mask
        # match, residual satisfaction, exact 2-load on all 400 points.
        sel_sets = []
        for m in models:
            sel = m['sel']
            assert len(sel) == 96 and len(set(sel)) == 96 and sel == sorted(sel)
            assert all(0 <= v <= 371 for v in sel)
            # known_models.json 'sel' stores zero-based candidate variable
            # indices j in 0..371 (CNF variable number is j+1).
            sset = set(sel)
            sel_sets.append(sset)
            pm_model = sum(1 << i for i, j in enumerate(pv) if j in sset)
            assert pm_model == pm, (idx, m['ki'], pm_model, pm)
            for c in res_clauses:
                lits = [int(x) for x in c.split()[:-1]]
                if not any((v > 0 and (v - 1) in sset) or (v < 0 and (-v - 1) not in sset) for v in lits):
                    raise AssertionError(('residual clause unsatisfied', idx, m['ki'], c))
            loads = [0] * 400
            for l in meta['anchor_lines']:
                for p in lines[l]:
                    loads[p] += 1
            for j in sset:
                for p in lines[cand[j]]:
                    loads[p] += 1
            assert all(x == 2 for x in loads), (idx, m['ki'], sorted(set(loads)))
        units = [((str(j + 1)) if (pm >> i) & 1 else ('-' + str(j + 1))) + ' 0\n' for i, j in enumerate(pv)]
        full = [' '.join('-' + str(j + 1) for j in m['sel']) + ' 0\n' for m in models]
        # Short clauses: for each known singleton block (round44
        # known_blocks.json), negate the selected singleton-type variables
        # common to all known models in that block.
        groups = []
        for blk in block_meta[str(idx)]:
            start = blk['rep_known_index']; size = blk['size']
            idxs = list(range(start, start + size))
            assert len(idxs) == size and all(models[i]['lab'] in blk['labels'] for i in idxs)
            common = set.intersection(*[set(j for j in sel_sets[i] if j in sing) for i in idxs])
            short = [' '.join('-' + str(j + 1) for j in sorted(common)) + ' 0\n']
            groups.append((blk['block_index'], blk['labels'], idxs, len(common), short))
        shorts = [s for _, _, _, _, ss in groups for s in ss]
        print('idx', idx, 'pm', pm, 'n_blocks', len(groups), 'per_model_singles', [[len([j for j in sel_sets[i] if j in sing]) for i in g[2]] for g in groups],
              'block_common_counts', [g[3] for g in groups],
              'n_short', len(shorts), 'short_lengths', [len(s.split()) - 1 for s in shorts])
        for mode, clauses in (('allvars', units + full), ('both', units + shorts + full)):
            head = ('p cnf 372 %d\n' % (len(res_clauses) + len(clauses))).encode()
            data = head + b''.join(c + b'\n' for c in res_clauses) + ''.join(clauses).encode()
            h = sha(data); n = len(res_clauses) + len(clauses)
            exp = EXPECTED[idx][mode]
            ok = (h == exp[0] and n == exp[1] and len(data) == exp[2])
            print(' ', mode, 'clauses', n, 'bytes', len(data), 'sha256', h, 'MATCH' if ok else 'MISMATCH expected %s' % (exp,))
            if not ok:
                raise SystemExit('hash mismatch')
            path = os.path.join(OUT, 'idx%d_%s.cnf' % (idx, mode))
            with open(path, 'wb') as f:
                f.write(data)
            manifest[os.path.basename(path)] = dict(idx=idx, mode=mode, pm=pm, clauses=n, bytes=len(data),
                                                     sha256=h, known_models=len(models), short_clauses=len(shorts),
                                                     short_lengths=[len(s.split()) - 1 for s in shorts])
    open(os.path.join(OUT, 'formula_manifest.json'), 'w').write(json.dumps(manifest, indent=1))
    print('ALL SIX HASHES MATCH')

if __name__ == '__main__':
    main()
