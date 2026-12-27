#!/usr/bin/env python3
"""Extract and clean-room validate all additional completions from one or more
orbit-exit results_*.json files (scratch/orbit-exit-low-round35).

Adapted from tracked round34 extract_candidates.py; supports c51/c50/c49 etc.
- Every returned CP-SAT solution is an additional completion beyond the two
  defining endpoints (solver excludes both endpoint residuals).
- Independently recompute membership in literal known10080 and sampled orbit39000.
- Clean-room check: residual X avoids C, matches 2-inc_C, and U=C|X has 100
  distinct lines with manual point loads all 2 (wplane.build(7) geometry).
- Exact skew-common-neighbour profile and B-fixed diagnostic for each unique
  nonliteral candidate.
Outputs (tag from --tag):
  {tag}_all_additional.json          every solution occurrence + union records
  {tag}_outside_candidates.json      candidates outside BOTH sampled sets
  {tag}_outside_hex.txt             their masks in first-occurrence order (spwalk input)
  {tag}_nonliteral_candidates.json   candidates outside literal (orbit-only + outside both)
  {tag}_nonliteral_hex.txt           their masks (optional control spwalk input)
"""
from __future__ import annotations
import argparse, json, sys, hashlib
from pathlib import Path
from collections import Counter, OrderedDict
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
sys.path.insert(0, str(EXP / 'w37-3ovoid-plane-20261205'))
sys.path.insert(0, str(EXP / 'w37-bminus-round24-20261227'))
import wplane

geom = wplane.build(7)
lines = [tuple(sorted(int(p) for p in L)) for L in geom['iso_lines']]
through = geom['lines_through']
lp = np.load(EXP / 'w37-bminus-round24-20261227/out/line_perm_B.npy').astype(int)
assert np.array_equal(lp[lp], np.arange(400))
adj = [0] * 400
for p in range(400):
    for l in through[p]:
        adj[l] |= sum(1 << m for m in through[p] if m != l)
assert all(a.bit_count() == 56 for a in adj)


def lines_of(m):
    return [l for l in range(400) if (m >> l) & 1]


def loads_manual(m):
    loads = [0] * 400
    for l in lines_of(m):
        for p in lines[l]:
            loads[p] += 1
    return loads


def profile(m):
    L = lines_of(m)
    hist = Counter()
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            a, b = L[i], L[j]
            if (adj[a] >> b) & 1:
                continue
            hist[(adj[a] & adj[b] & m).bit_count()] += 1
    return {str(k): hist[k] for k in sorted(hist)}, sum(hist.values())


def b_diag(m):
    fixed = [l for l in range(400) if lp[l] == l]
    sel_fixed = sum(1 for l in fixed if (m >> l) & 1)
    mixed = both = neither = 0
    for l in range(400):
        if lp[l] > l:
            a = (m >> l) & 1
            b = (m >> int(lp[l])) & 1
            if a != b:
                mixed += 1
            elif a:
                both += 1
            else:
                neither += 1
    return dict(selected_fixed_lines=sel_fixed, mixed_pairs=mixed,
                both_selected_pairs=both, neither_pairs=neither,
                b_fixed=(mixed == 0))


known_profiles = {
    'H_A': {'0': 2356, '1': 1664, '2': 456, '3': 72, '4': 2},
    'H_B': {'0': 2296, '1': 1744, '2': 476, '3': 32, '4': 2},
    'Y0_type': {'0': 2422, '1': 1592, '2': 416, '3': 104, '4': 16},
}

# Parse tracked orbit validation TSV and literal closure.
val = EXP / 'w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv'
orbit = {}
by_mask = {}
with val.open() as f:
    hdr = f.readline().rstrip('\n').split('\t')
    for ln in f:
        c = ln.rstrip('\n').split('\t')
        d = dict(zip(hdr, c))
        m = int(d['mask_hex'], 16)
        oid = int(d['orbit_cover_id'])
        orbit[oid] = m
        by_mask.setdefault(m, []).append(oid)
        assert d['popcount'] == '100' and d['loads_all2'] == '1' and m.bit_count() == 100
oc = json.loads((EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
known = [int(h, 16) for h in oc['mask_hex']]
assert len(known) == 10080 == len(set(known))
orbit_set = set(by_mask)
known_set = set(known)
orbit_mask = [0] * 38996
with (HERE / 'orbit_distinct_map.tsv').open() as f:
    f.readline()
    for ln in f:
        a, b, h = ln.rstrip('\n').split('\t')
        orbit_mask[int(a)] = int(h, 16)
assert len(orbit_set) == 38996 and set(orbit_mask) == orbit_set


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--results', nargs='+', required=True)
    ap.add_argument('--tag', required=True)
    ap.add_argument('--outdir', default=str(HERE))
    args = ap.parse_args()
    outdir = Path(args.outdir)
    occurrences = []
    unique = OrderedDict()  # U -> record, insertion = first occurrence
    file_summaries = []
    for rp in args.results:
        rp = Path(rp).resolve()
        d = json.loads(rp.read_text())
        R = d['results']
        arg = d.get('arguments', {})
        # Reject any UNKNOWN/timeout/error: extraction only applies to complete runs.
        st = Counter(r.get('status', 'ERROR:' + str(r.get('error'))) for r in R)
        bad = [r for r in R if r.get('status') not in ('INFEASIBLE', 'OPTIMAL') or 'error' in r]
        assert not bad, (rp, len(bad), bad[:1])
        n_sol_rec = 0
        for r in R:
            assert 'solutions' in r, r
            for s in r['solutions']:
                n_sol_rec += 1
                U = int(s['U_hex'], 16)
                X = s['X']
                # pair masks
                if r['source'] == 'OO':
                    sm = orbit_mask[int(r['pair'][0])]
                    tm = orbit_mask[int(r['pair'][1])]
                elif r['source'] == 'OK':
                    sm = orbit_mask[int(r['pair'][0])]
                    tm = known[int(r['pair'][1])]
                else:
                    raise AssertionError(r['source'])
                C = sm & tm
                assert C.bit_count() == r['overlap'], (r, C.bit_count())
                assert r['overlap'] + r['r'] == 100
                # clean-room residual and cover checks using manual geometry
                C_lines = lines_of(C)
                Xset = set(X)
                assert len(X) == len(set(X)) == r['r'], (len(X), len(set(X)), r['r'])
                assert Xset == set(lines_of(U & ~C))
                assert not (Xset & set(lines_of(C))) and U == (C | sum(1 << l for l in X))
                Rs = set(lines_of(sm & ~C))
                Rt = set(lines_of(tm & ~C))
                assert len(Rs) == len(Rt) == r['r'] and Rs != Rt
                # Endpoint residuals are excluded as complete selections, not linewise;
                # an additional completion may reuse some endpoint lines.
                outside_endpoints = (Xset != Rs) and (Xset != Rt)
                incC = [0] * 400
                for l in C_lines:
                    for p in lines[l]:
                        incC[p] += 1
                assert min(incC) >= 0 and max(incC) <= 2
                incX = [0] * 400
                for l in X:
                    for p in lines[l]:
                        incX[p] += 1
                residual_manual_ok = all(incC[p] + incX[p] == 2 for p in range(400))
                L = lines_of(U)
                loads = loads_manual(U)
                in_known = U in known_set
                in_orbit = U in orbit_set
                cls = ('literal_known10080' if in_known else
                       'orbit39000_nonliteral' if in_orbit else
                       'OUTSIDE_sampled_orbit_and_literal')
                checks = dict(size100=len(L) == 100 and len(set(L)) == 100,
                              load2_manual=loads == [2] * 400,
                              raw_popcount=U.bit_count() == 100,
                              residual_size_r=len(X) == r['r'] and len(set(X)) == r['r'],
                              residual_loads_manual=residual_manual_ok,
                              outside_endpoints=outside_endpoints,
                              matches_solver_classification=(cls == s['classification']),
                              not_in_sampled_orbit=not in_orbit,
                              not_in_literal=not in_known)
                # solver's own booleans should all have been true
                assert s['manual_load_ok'] and s['matrix_load_ok'] and s['residual_load_ok'], (rp, r['pair'], s['U_hex'])
                assert all(v for k, v in checks.items() if k not in ('not_in_sampled_orbit', 'not_in_literal'))
                occ = dict(results_file=rp.name, source=r['source'], pair=r['pair'], overlap=r['overlap'],
                           a_kind=r.get('a_kind'), b_kind=r.get('b_kind'), a_id=r.get('a_id'), b_id=r.get('b_id'),
                           residual=X, U_hex=f'{U:0100x}',
                           sha256=hashlib.sha256(U.to_bytes(50, 'little')).hexdigest(),
                           in_known10080=in_known, in_orbit39000=in_orbit, classification=cls,
                           checks=checks)
                occurrences.append(occ)
                if U not in unique:
                    prof, npairs = profile(U)
                    match = [nm for nm, pv in known_profiles.items() if pv == prof]
                    unique[U] = dict(U_hex=f'{U:0100x}', U_mask=str(U),
                                     sha256=occ['sha256'], in_known10080=in_known,
                                     in_orbit39000=in_orbit, classification=cls,
                                     profile=prof, skew_pairs=npairs,
                                     profile_matches_known=match, b_diag=b_diag(U),
                                     occurrences=[])
                unique[U]['occurrences'].append(dict(results_file=rp.name, source=r['source'],
                                                     pair=r['pair'], overlap=r['overlap'], residual=X))
        file_summaries.append(dict(file=rp.name, total=len(R), status=dict(st),
                                   cores_with_solutions=sum(1 for r in R if r['solutions']),
                                   additional_solutions=n_sol_rec,
                                   time_cap_s=arg.get('time'), workers=arg.get('workers'),
                                   seed=arg.get('seed'),
                                   max_solutions=arg.get('max_solutions'),
                                   max_elapsed_s=max(r['elapsed_s'] for r in R),
                                   total_solver_elapsed_s=round(sum(r['elapsed_s'] for r in R), 3),
                                   limit_hits=sum(bool(r.get('limit_hit')) for r in R),
                                   enumeration_complete=sum(bool(r.get('enumeration_complete')) for r in R)))
    recs = list(unique.values())
    outdir.mkdir(parents=True, exist_ok=True)
    tag = args.tag
    # All additional occurrences
    all_out = dict(files=file_summaries, total_additional_occurrences=len(occurrences),
                   unique_additional_covers=len(recs),
                   classification_occurrences=dict(Counter(o['classification'] for o in occurrences)),
                   records=recs, occurrences=occurrences)
    (outdir / f'{tag}_all_additional.json').write_text(json.dumps(all_out, indent=1) + '\n')
    nonliteral = [c for c in recs if c['classification'] != 'literal_known10080']
    outside = [c for c in recs if c['classification'] == 'OUTSIDE_sampled_orbit_and_literal']
    orbit_only = [c for c in recs if c['classification'] == 'orbit39000_nonliteral']
    (outdir / f'{tag}_nonliteral_candidates.json').write_text(json.dumps(dict(count=len(nonliteral), candidates=nonliteral), indent=1) + '\n')
    (outdir / f'{tag}_outside_candidates.json').write_text(json.dumps(dict(count=len(outside), candidates=outside), indent=1) + '\n')
    if outside:
        (outdir / f'{tag}_outside_hex.txt').write_text('\n'.join(c['U_hex'] for c in outside) + '\n')
    else:
        (outdir / f'{tag}_outside_hex.txt').write_text('')
    if nonliteral:
        (outdir / f'{tag}_nonliteral_hex.txt').write_text('\n'.join(c['U_hex'] for c in nonliteral) + '\n')
    else:
        (outdir / f'{tag}_nonliteral_hex.txt').write_text('')
    print('files', file_summaries)
    print('total additional occurrences', len(occurrences), 'unique', len(recs))
    print('classification occurrences', dict(Counter(o['classification'] for o in occurrences)))
    print('classification unique', dict(Counter(c['classification'] for c in recs)))
    print('orbit-only outside literal', len(orbit_only), 'outside both', len(outside))
    print('outside profiles', dict(Counter(json.dumps(c['profile'], sort_keys=True) for c in outside)))
    print('outside profile matches', dict(Counter(tuple(c['profile_matches_known']) for c in outside)))
    print('outside B fixed', dict(Counter(c['b_diag']['b_fixed'] for c in outside)))
    print('orbit-only profile matches', dict(Counter(tuple(c['profile_matches_known']) for c in orbit_only)))
    if orbit_only:
        for c in orbit_only:
            print('ORBIT_ONLY', c['U_hex'][:24], c['profile_matches_known'], c['b_diag'], c['occurrences'])
    for c in outside:
        print('OUTSIDE', c['occurrences'][0]['source'], c['occurrences'][0]['pair'], c['U_hex'][:24],
              'nocc', len(c['occurrences']), 'profile_match', c['profile_matches_known'], 'bd', c['b_diag'])
    print('wrote', outdir / f'{tag}_outside_candidates.json', 'and', f'{tag}_nonliteral_candidates.json')


if __name__ == '__main__':
    main()
