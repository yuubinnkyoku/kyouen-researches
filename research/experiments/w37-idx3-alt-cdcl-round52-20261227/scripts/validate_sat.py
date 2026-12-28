"""Immediate independent SAT-model validation + classification for round51.

Checks the full fixed CNF clauses, exact 100-line 2-cover geometry, tracked
residual demand, target pair pattern, and classifies the full 400-bit mask
against the tracked round41 known anchored-completion catalogue (37,296 masks).
Usage: python validate_sat.py <jobdir>   (reads result.json + sat_model.json)
Writes <jobdir>/validation.json. Exit 0 for VALID_KNOWN/VALID_OUTSIDE_KNOWN/INVALID
as long as validation completed; prints JSON.
"""
import collections, json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R41 = os.path.join(ROOT, 'research', 'experiments', 'w37-known-anchor-census-round41-20261227')
R44 = os.path.join(ROOT, 'research', 'experiments', 'w37-pair-hard-round44-20261227')


def load_known():
    km = {}
    with open(os.path.join(R41, 'generated_raw_masks.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            lab, hx = line.rstrip('\n').split('\t')
            km[int(hx, 16)] = lab
    return km


def main():
    rdir = os.path.abspath(sys.argv[1])
    meta = json.load(open(os.path.join(R40, 'cnf_meta.json')))
    lines = meta['lines']
    cand = list(map(int, meta['cand']))
    dem = list(map(int, meta['dem']))
    anchors = list(meta['anchor_lines'])
    y0mask = int(meta['y0_full_mask_hex'], 16)
    res = json.load(open(os.path.join(rdir, 'result.json')))
    sm = json.load(open(os.path.join(rdir, 'sat_model.json')))
    idx = int(res['idx'])
    if 'idx' in sm:
        assert int(sm['idx']) == idx
    model = list(sm.get('model_true_vars') or sm.get('model') or [])
    true_vars = set(int(v) for v in model if int(v) > 0)
    checks = {}
    errors = []

    # 1) full fixed CNF clause satisfaction (all 20724 clauses)
    cnfpath = os.path.join(rdir, 'fixed.cnf')
    nclauses = 0; unsat_clauses = 0; bad_format = 0
    header = None
    with open(cnfpath, encoding='utf-8') as f:
        for line in f:
            if not line.strip() or line.startswith('c'):
                continue
            if line.startswith('p'):
                header = line.strip(); continue
            parts = line.split()
            nclauses += 1
            if parts[-1] != '0':
                bad_format += 1; continue
            lits = [int(x) for x in parts[:-1]]
            if not any((lit > 0 and lit in true_vars) or (lit < 0 and (-lit) not in true_vars) for lit in lits):
                unsat_clauses += 1
    checks['fixed_cnf_header'] = header
    checks['fixed_cnf_clauses_checked'] = nclauses
    checks['fixed_cnf_unsatisfied_clauses'] = unsat_clauses
    checks['fixed_cnf_bad_format'] = bad_format
    if header != 'p cnf 372 20724':
        errors.append('unexpected fixed header %r' % (header,))
    if nclauses != 20724 or unsat_clauses or bad_format:
        errors.append('model does not satisfy fixed CNF (%d checked, %d unsat, %d bad)' % (nclauses, unsat_clauses, bad_format))
    checks['model_true_count'] = len(true_vars)
    checks['model_true_vars_out_of_range'] = sorted(v for v in true_vars if not (1 <= v <= 372))
    if any(not (1 <= v <= 372) for v in true_vars):
        errors.append('model true var out of range')

    # 2) exact geometry: 96 residual candidate vars + 4 anchors = 100 distinct lines
    sel = sorted(v for v in true_vars if 1 <= v <= 372)
    checks['n_residual_selected'] = len(sel)
    if len(sel) != 96:
        errors.append('expected 96 residual selected vars, got %d' % len(sel))
    chosen_res = [cand[j - 1] for j in sel]
    chosen = anchors + chosen_res
    checks['anchor_lines'] = anchors
    checks['n_full_lines'] = len(chosen)
    checks['n_distinct_full_lines'] = len(set(chosen))
    if len(chosen) != 100 or len(set(chosen)) != 100:
        errors.append('full cover is not 100 distinct lines')
    if set(anchors) & set(chosen_res):
        errors.append('anchor line also selected as residual candidate')

    loads = [0] * 400
    bad_line = False
    for L in chosen:
        if not (0 <= L < 400) or len(lines[L]) != 8:
            bad_line = True; continue
        for p in lines[L]:
            if not (0 <= p < 400):
                bad_line = True; continue
            loads[p] += 1
    if bad_line:
        errors.append('invalid line/point index')
    checks['load_hist'] = {str(k): v for k, v in sorted(collections.Counter(loads).items())}
    if any(x != 2 for x in loads):
        errors.append('full-cover loads are not all 2')
    rloads = [0] * 400
    for L in chosen_res:
        for p in lines[L]:
            rloads[p] += 1
    checks['residual_load_equals_demand'] = (rloads == dem)
    if rloads != dem:
        errors.append('residual loads differ from tracked demand')

    # 3) 12 pair variables, target pattern
    pvs = [j for j in range(372) if sum(1 for p in lines[cand[j]] if dem[p] == 1) == 2]
    checks['pair_var_indices_0based'] = pvs
    if len(pvs) != 12:
        errors.append('pair variable count != 12')
    selvars0 = set(v - 1 for v in sel)
    pattern = 0
    for i, j in enumerate(pvs):
        if j in selvars0:
            pattern |= 1 << i
    checks['pair_pattern'] = pattern
    checks['pair_pattern_target'] = res.get('mask')
    checks['pair_pattern_OK'] = (pattern == res.get('mask'))
    if pattern != res.get('mask'):
        errors.append('pair pattern mismatch: model %d target %r' % (pattern, res.get('mask')))
    checks['pair_true_var_indices_0based'] = [pvs[i] for i in range(12) if (pattern >> i) & 1]

    # 4) full mask and known-catalogue classification
    fullmask = 0
    for L in chosen:
        fullmask |= (1 << L)
    mask_hex = '%0100x' % fullmask
    checks['full_mask_hex'] = mask_hex
    checks['full_mask_popcount'] = bin(fullmask).count('1')
    if bin(fullmask).count('1') != 100:
        errors.append('full mask popcount != 100')
    checks['equals_Y0'] = (fullmask == y0mask)
    known = load_known()
    checks['known_catalog_size'] = len(known)
    label = known.get(fullmask)
    checks['known_exact_mask_match'] = label is not None
    checks['known_label'] = label
    known_same_pattern = 0
    for kmask in known:
        kp = 0
        for i, j in enumerate(pvs):
            if (kmask >> cand[j]) & 1:
                kp |= 1 << i
        if kp == pattern:
            known_same_pattern += 1
    checks['known_masks_same_pair_pattern'] = known_same_pattern
    rows = []
    with open(os.path.join(R44, 'root_pair_orbits.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            p = line.rstrip('\n').split('\t')
            rows.append(dict(idx=int(p[0]), k=int(p[1]), mask=int(p[2]), pairs=p[3],
                             orbit_size=int(p[4]), known=int(p[5]), count=int(p[6])))
    row = rows[idx]
    checks['orbit_row'] = row
    checks['orbit_table_known_count_matches_scan'] = (row['count'] == known_same_pattern)

    if errors:
        verdict = 'INVALID'
    elif label is not None:
        verdict = 'VALID_KNOWN'
    else:
        verdict = 'VALID_OUTSIDE_KNOWN'
    out = dict(verdict=verdict, errors=errors, idx=idx, tag=res.get('tag'),
               solver=res.get('solver'), config=res.get('config'), status=res.get('status'),
               validated_at=time.strftime('%Y-%m-%d %H:%M:%S'), checks=checks,
               note='Valid model of fixed idx3 CNF. VALID_OUTSIDE_KNOWN would mean a genuine '
                    'completion with excluded pair pattern 5 not among the 37,296 tracked known masks; '
                    'INVALID means model or geometry check failed.')
    with open(os.path.join(rdir, 'validation.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1)
    print(json.dumps(dict(verdict=verdict, errors=errors, idx=idx,
                          pair_pattern=pattern, loads=checks.get('load_hist'),
                          known_exact_mask_match=checks['known_exact_mask_match'],
                          known_same_pair_pattern=known_same_pattern,
                          full_mask_hex=mask_hex), indent=1), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
