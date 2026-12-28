"""Independent combinatorial validation + classification for final2-round45 CP-SAT solutions.

A feasible residual assignment selects 96 of the 372 candidate variables.  The full cover is
the 4 tracked anchor lines plus those 96 candidate lines (100 distinct lines).  We verify
every one of the 400 points has line load exactly 2, verify the fixed 12-pair pattern, then
classify the full 400-bit mask against the tracked round41 known anchored-completion catalogue.
"""
import collections, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R41 = os.path.join(ROOT, 'research', 'experiments', 'w37-known-anchor-census-round41-20261227')
R44 = os.path.join(ROOT, 'research', 'experiments', 'w37-pair-hard-round44-20261227')


def load_known():
    km = {}
    path = os.path.join(R41, 'generated_raw_masks.tsv')
    with open(path) as f:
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
    sol = json.load(open(os.path.join(rdir, 'solution.json')))
    res = json.load(open(os.path.join(rdir, 'result.json')))
    idx = sol['idx']
    sel = sorted(set(int(j) for j in sol['sel']))
    checks = {}
    errors = []

    checks['n_residual_selected'] = len(sel)
    if len(sel) != 96:
        errors.append('expected 96 residual selected vars, got %d' % len(sel))
    if not all(0 <= j < 372 for j in sel):
        errors.append('residual var index out of range')
    chosen_res = [cand[j] for j in sel]
    chosen = anchors + chosen_res
    checks['anchor_lines'] = anchors
    checks['n_full_lines'] = len(chosen)
    checks['n_distinct_full_lines'] = len(set(chosen))
    if len(chosen) != 100 or len(set(chosen)) != 100:
        errors.append('full cover is not 100 distinct lines')
    if set(anchors) & set(chosen_res):
        errors.append('anchor line also selected as residual candidate')

    # full-cover point loads (anchors included)
    loads = [0] * 400
    bad_line = False
    for L in chosen:
        if not (0 <= L < 400) or len(lines[L]) != 8:
            bad_line = True
            continue
        for p in lines[L]:
            if not (0 <= p < 400):
                bad_line = True
                continue
            loads[p] += 1
    if bad_line:
        errors.append('invalid line/point index')
    checks['load_hist'] = {str(k): v for k, v in sorted(collections.Counter(loads).items())}
    if any(x != 2 for x in loads):
        errors.append('full-cover loads are not all 2')

    # also check residual-only load equals tracked demand
    rloads = [0] * 400
    for L in chosen_res:
        for p in lines[L]:
            rloads[p] += 1
    checks['residual_load_equals_demand'] = (rloads == dem)
    if rloads != dem:
        errors.append('residual loads differ from tracked demand')

    # derive the 12 pair variables and verify fixed mask
    pvs = []
    for j, l in enumerate(cand):
        if sum(1 for p in lines[l] if dem[p] == 1) == 2:
            pvs.append(j)
    checks['pair_var_indices'] = pvs
    assert len(pvs) == 12
    selvars = set(sel)
    pattern = 0
    for i, j in enumerate(pvs):
        if j in selvars:
            pattern |= 1 << i
    checks['pair_pattern'] = pattern
    checks['pair_pattern_target'] = sol['mask']
    checks['pair_pattern_OK'] = (pattern == sol['mask'])
    if pattern != sol['mask']:
        errors.append('pair pattern mismatch')
    checks['pair_true'] = [pvs[i] for i in range(12) if (pattern >> i) & 1]

    fullmask = 0
    for L in chosen:
        fullmask |= (1 << L)
    mask_hex = '%0100x' % fullmask
    checks['full_mask_hex'] = mask_hex
    checks['full_mask_popcount'] = bin(fullmask).count('1')
    if bin(fullmask).count('1') != 100:
        errors.append('full mask popcount != 100')
    checks['equals_Y0'] = (fullmask == y0mask)

    # classification against the tracked 37296-mask known anchored-completion catalogue
    known = load_known()
    checks['known_catalog_size'] = len(known)
    label = known.get(fullmask)
    checks['known_exact_mask_match'] = label is not None
    checks['known_label'] = label
    # number of known anchored masks with this pair-subset pattern (from exact masks)
    known_same_pattern = 0
    for kmask in known:
        kp = 0
        for i, j in enumerate(pvs):
            if (kmask >> cand[j]) & 1:
                kp |= 1 << i
        if kp == pattern:
            known_same_pattern += 1
    checks['known_masks_same_pair_pattern'] = known_same_pattern
    # sanity: tracked orbit table row counts must agree with direct scan for this pattern
    rows = []
    with open(os.path.join(R44, 'root_pair_orbits.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            p = line.rstrip('\n').split('\t')
            rows.append(dict(idx=int(p[0]), k=int(p[1]), mask=int(p[2]), pairs=p[3], orbit_size=int(p[4]), known=int(p[5]), count=int(p[6])))
    row = rows[idx]
    checks['orbit_row'] = row
    checks['orbit_table_known_count_matches_scan'] = (row['count'] == known_same_pattern)
    checks['known_count_matches'] = (row['count'] == known_same_pattern)

    if errors:
        verdict = 'INVALID'
    elif label is not None:
        verdict = 'VALID_KNOWN'
    else:
        verdict = 'VALID_OUTSIDE_KNOWN'
    out = dict(verdict=verdict, errors=errors, idx=idx, tag=res.get('tag'), seed=res.get('seed'),
               status=res.get('status'), checks=checks,
               note='Outside known catalogue = not among the 37,296 tracked anchored-completion raw masks from the six known PSp(4,7) orbits O1..O6.')
    json.dump(out, open(os.path.join(rdir, 'validation.json'), 'w'), indent=1)
    print(json.dumps(dict(verdict=verdict, errors=errors, idx=idx, pair_pattern=pattern,
                          loads=checks['load_hist'], known_exact_mask_match=checks['known_exact_mask_match'],
                          known_same_pair_pattern=known_same_pattern,
                          full_mask_hex=mask_hex), indent=1))


if __name__ == '__main__':
    main()
