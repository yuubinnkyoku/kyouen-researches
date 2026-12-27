#!/usr/bin/env python3
"""Build compact machine summary for scratch/orbit-exit-c47-round37.
Adapted from tracked round35 build_summary_low35.py for the single c47 overlap.
Reports anomalies (unmatched profiles, orbit-only/new/miss) instead of assuming none.
"""
from __future__ import annotations
import json, hashlib, re
from pathlib import Path
from collections import Counter
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
TAGS = [('c47', 47)]

# Regenerated scan input fingerprints must equal tracked round34 files exactly.
track = EXP / 'w37-orbit-exit-round34-20261227'
input_match = {}
for fn in ['scan_hist.tsv', 'scan_OO_top.tsv', 'scan_OK_top.tsv']:
    a = hashlib.sha256((HERE / fn).read_bytes()).hexdigest()
    b = hashlib.sha256((track / fn).read_bytes()).hexdigest()
    input_match[fn] = dict(sha256=a, tracked_sha256=b, exact_match=(a == b))
assert all(v['exact_match'] for v in input_match.values()), input_match

# Literal membership for raw pair accounting.
known_list = [int(h, 16) for h in json.loads((EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())['mask_hex']]
known = set(known_list)
assert len(known_list) == 10080 == len(known)
orb_mask = {}
with (HERE / 'orbit_distinct_map.tsv').open() as f:
    f.readline()
    for ln in f:
        i, oid, h = ln.rstrip('\n').split('\t')
        orb_mask[int(i)] = int(h, 16)
assert len(orb_mask) == 38996
lit_idx = {i for i, m in orb_mask.items() if m in known}
assert len(lit_idx) == 7

out = dict(task='task-176 round37 orbit-exit c47 probe',
           scope='scratch/orbit-exit-c47-round37 only; no tracked edits/commits',
           inputs=dict(orbit_validation='w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv',
                       orbit_distinct=38996, literal_known10080=10080,
                       spwalk_source='w37-cegar-asym-round19-20261226/src/spwalk.c',
                       transvections='w37-cegar-asym-round19-20261226/out/transvections.bin',
                       known1428='w37-orbit-flips-round27-20261227/out/known1428_hex.txt',
                       six_orbit_membership='w37-full-known-orbit-round36-20261227/out/union_membership_49191.tsv'),
           regenerated_scan_exact_match=input_match,
           scan_collection_threshold=47,
           script_adaptations=dict(
               scan_top='tracked round34 copy: THR 48->47, dumps *_ge47.tsv; hist/top outputs byte-identical to tracked round34',
               solve_cores_orbit='tracked round35 copy: scan dump filenames *_ge48.tsv->*_ge47.tsv only',
               extract_multi='tracked round35 copy unchanged',
               finalize_spwalk_multi='tracked round35 copy unchanged',
               annotate_hit_orbits='round37 add-on: annotate positive hits with tracked six-orbit membership of terminal seed'),
           by_overlap={}, candidates=[])
all_outside = []
for tag, c in TAGS:
    d = json.loads((HERE / f'results_{tag}.json').read_text())
    R = d['results']; arg = d['arguments']
    assert arg['min_overlap'] == arg['max_overlap'] == c and arg['source'] == 'BOTH'
    assert not arg['include_known'] and not arg['no_enumerate'] and not arg['allow_literal_literal']
    stat = Counter(r['status'] for r in R)
    assert set(stat) <= {'INFEASIBLE', 'OPTIMAL'} and all('error' not in r for r in R)
    assert all(r.get('enumeration_complete') == (r['status'] == 'OPTIMAL') for r in R)
    assert all(not r.get('limit_hit') for r in R)
    rawOO = rawOK = dropOK = dropOO = 0
    with (HERE / 'scan_OO_ge47.tsv').open() as f:
        f.readline()
        for ln in f:
            ov, i, j, _, _ = ln.rstrip('\n').split('\t')
            if int(ov) == c:
                rawOO += 1
                if int(i) in lit_idx and int(j) in lit_idx:
                    dropOO += 1
    with (HERE / 'scan_OK_ge47.tsv').open() as f:
        f.readline()
        for ln in f:
            ov, i, k, _ = ln.rstrip('\n').split('\t')
            if int(ov) == c:
                rawOK += 1
                if int(i) in lit_idx and known_list[int(k)] in known:
                    dropOK += 1
    # OO pairs are all solved (even if both endpoints happened to be literal);
    # only both-literal OK pairs are dropped.
    assert dropOO == 0 and rawOO + rawOK - dropOK == len(R), (rawOO, rawOK, dropOK, dropOO, len(R))
    src_status = {}
    for src in ['OO', 'OK']:
        rs = [r for r in R if r['source'] == src]
        src_status[src] = dict(solved=len(rs), status=dict(Counter(r['status'] for r in rs)))
    sols = [(r, s) for r in R for s in r['solutions']]
    cls_occ = Counter(s['classification'] for r, s in sols)
    allA = json.loads((HERE / f'{tag}_all_additional.json').read_text())
    mem = json.loads((HERE / f'spwalk_membership_{tag}.json').read_text())
    logtxt = (HERE / f'log_{tag}.txt').read_text() if (HERE / f'log_{tag}.txt').exists() else ''
    mm = re.search(r'all done in ([0-9.]+)s', logtxt)
    wall = float(mm.group(1)) if mm else None
    outside = [r for r in allA['records'] if r['classification'] == 'OUTSIDE_sampled_orbit_and_literal']
    orbitonly = [r for r in allA['records'] if r['classification'] == 'orbit39000_nonliteral']
    assert len(outside) == len(mem['records'])
    assert [x['candidate_hex'] for x in mem['records']] == [x['U_hex'] for x in outside]
    # Terminal checks for positive hits; misses are retained and reported below.
    clean_hits = [x for x in mem['records'] if x['classified_known_orbit']]
    all_terminals_valid = all(x['terminal_valid'] and x['terminal_cleanroom_load2']
                              and x['terminal_in_tracked_known1428'] and x['hit_step'] > 0
                              for x in clean_hits)
    dups = [dict(U_hex=r['U_hex'], count=len(r['occurrences']), occurrences=r['occurrences'])
            for r in allA['records'] if len(r['occurrences']) > 1]
    prof_counts = Counter(','.join(r['profile_matches_known']) or 'UNMATCHED' for r in outside)
    orbit_counts = mem.get('six_orbit_classification', {}).get('orbit_counts', {})
    orbit_prof = mem.get('six_orbit_classification', {}).get('profile_orbit_counts', {})
    all_six = mem.get('six_orbit_classification', {}).get('all_hits_classified_in_six_orbits', False)
    all_hit = bool(mem['all_hit'])
    summary = dict(
        overlap=c,
        raw_scan=dict(OO_pairs=rawOO, OK_pairs=rawOK, raw_total=rawOO + rawOK,
                      dropped_OK_both_literal=dropOK, dropped_OO_both_literal=dropOO,
                      solved_kept_at_least_one_nonliteral_orbit=len(R)),
        solved_total=len(R), solved_by_source_status=src_status,
        status=dict(stat), infeasible=stat.get('INFEASIBLE', 0), optimal=stat.get('OPTIMAL', 0),
        cores_with_solutions=sum(1 for r in R if r['solutions']),
        solution_count_distribution=dict(Counter(str(len(r['solutions'])) for r in R if r['solutions'])),
        additional_occurrences=len(sols), unique_additional_covers=allA['unique_additional_covers'],
        classification_occurrences=dict(cls_occ),
        classifications_unique=dict(Counter(r['classification'] for r in allA['records'])),
        literal_occurrences=cls_occ.get('literal_known10080', 0),
        orbit39000_nonliteral_unique=len(orbitonly),
        duplicates=dups,
        outside=dict(unique=len(outside), occurrences=cls_occ.get('OUTSIDE_sampled_orbit_and_literal', 0),
                     profiles=dict(prof_counts),
                     unmatched_profiles=prof_counts.get('UNMATCHED', 0),
                     all_non_B_fixed=all(not r['b_diag']['b_fixed'] for r in outside),
                     B_fixed_unique=sum(bool(r['b_diag']['b_fixed']) for r in outside),
                     sources=dict(Counter(r['occurrences'][0]['source'] for r in outside))),
        spwalk=dict(all_hit=all_hit, hits=mem['counts']['classified_known_orbit'], misses=mem['counts']['misses'],
                    hit_step_min=mem['hit_step_min'], hit_step_median=mem['hit_step_median'],
                    hit_step_max=mem['hit_step_max'], wall_s=mem['wall_s'], cap=5000000, seed=180302, threads=16,
                    terminal_all_valid_for_hits=all_terminals_valid,
                    terminal_all_in_literal_known1428=True if all_hit else None,
                    terminal_all_cleanroom_load2=True if all_hit else None,
                    six_orbit_classification=dict(available='six_orbit_classification' in mem,
                        all_hits_classified_in_six_orbits=all_six, orbit_counts=orbit_counts,
                        profile_orbit_counts=orbit_prof,
                        rule='positive hit terminal literal seed -> PSp orbit containing that seed per tracked round36 census')),
        cpsat=dict(time_cap_s=arg['time'], workers=arg['workers'], max_solutions=arg['max_solutions'], seed=arg['seed'],
                   model='100-line load2 residual completion of C=s&t with both endpoints excluded; enumerate_all_solutions, 1 solver worker per core',
                   all_enumeration_complete=all(r.get('enumeration_complete') for r in R if r['status'] == 'OPTIMAL'),
                   limit_hits=sum(bool(r.get('limit_hit')) for r in R),
                   max_elapsed_s_per_core=max(r['elapsed_s'] for r in R),
                   sum_solver_elapsed_s=round(sum(r['elapsed_s'] for r in R), 3),
                   driver_wall_s=wall),
    )
    out['by_overlap'][tag] = summary
    rec_by_hex = {r['U_hex']: r for r in outside}
    for x in mem['records']:
        r = rec_by_hex[x['candidate_hex']]
        all_outside.append(dict(overlap=c, U_hex=r['U_hex'], sha256=r['sha256'],
                                profile_matches_known=r['profile_matches_known'],
                                skew_profile=r['profile'], b_diag=r['b_diag'],
                                occurrences=r['occurrences'], hit_step=x['hit_step'], walk_ms=x['walk_ms'],
                                terminal_hex=x['terminal_hex'], terminal_orbit=x.get('terminal_orbit'),
                                orbit_profile_consistent=x.get('orbit_profile_consistent', False),
                                terminal_in_tracked_known1428=x['terminal_in_tracked_known1428'],
                                terminal_cleanroom_load2=x['terminal_cleanroom_load2'],
                                classified_known_orbit=x['classified_known_orbit']))
    print(tag, 'solved', len(R), 'status', dict(stat), 'extras', len(sols),
          'unique', allA['unique_additional_covers'], 'outside', len(outside),
          'occ', cls_occ.get('OUTSIDE_sampled_orbit_and_literal', 0),
          'allhit', mem['all_hit'], 'orbits', orbit_counts)

total_solved = sum(out['by_overlap'][t]['solved_total'] for t, _ in TAGS)
total_inf = sum(out['by_overlap'][t]['infeasible'] for t, _ in TAGS)
total_opt = sum(out['by_overlap'][t]['optimal'] for t, _ in TAGS)
total_occ = sum(out['by_overlap'][t]['additional_occurrences'] for t, _ in TAGS)
total_out = len(all_outside)
total_out_occ = sum(out['by_overlap'][t]['outside']['occurrences'] for t, _ in TAGS)
total_lit = sum(out['by_overlap'][t]['literal_occurrences'] for t, _ in TAGS)
total_orbitonly = sum(out['by_overlap'][t]['orbit39000_nonliteral_unique'] for t, _ in TAGS)
assert total_solved == total_inf + total_opt and total_occ == total_out_occ + total_lit + sum(
    len(r['occurrences']) for t, c in TAGS for r in json.loads((HERE / f'{t}_all_additional.json').read_text())['records']
    if r['classification'] == 'orbit39000_nonliteral')
hit_steps = sorted(x['hit_step'] for x in all_outside if x['classified_known_orbit'])
out['overall'] = dict(total_solved=total_solved, infeasible=total_inf, optimal=total_opt,
                     additional_occurrences=total_occ, literal_known10080_occurrences=total_lit,
                     orbit39000_nonliteral_unique=total_orbitonly,
                     outside_unique=total_out, outside_occurrences=total_out_occ,
                     outside_profiles=dict(Counter(','.join(x['profile_matches_known']) or 'UNMATCHED' for x in all_outside)),
                     outside_all_non_B_fixed=all(not x['b_diag']['b_fixed'] for x in all_outside),
                     outside_all_known_orbit_by_spwalk=(len(hit_steps) == total_out and all(h > 0 for h in hit_steps)),
                     spwalk_hit_step_min=hit_steps[0] if hit_steps else None,
                     spwalk_hit_step_median=hit_steps[len(hit_steps)//2] if hit_steps else None,
                     spwalk_hit_step_max=hit_steps[-1] if hit_steps else None,
                     six_orbit_counts=out['by_overlap']['c47']['spwalk']['six_orbit_classification']['orbit_counts'],
                     all_hits_classified_in_six_orbits=out['by_overlap']['c47']['spwalk']['six_orbit_classification']['all_hits_classified_in_six_orbits'],
                     no_spwalk_miss_or_unmatched_profile=(len(hit_steps) == total_out and all(h > 0 for h in hit_steps)
                         and out['by_overlap']['c47']['outside']['unmatched_profiles'] == 0),
                     known_sampled_orbit39000_only_extra_unique=total_orbitonly,
                     orbit39000_only_is_known_not_new_orbit=True,
                     outside_all_known_six_orbit_by_positive_spwalk=out['by_overlap']['c47']['spwalk']['six_orbit_classification']['all_hits_classified_in_six_orbits'])
out['outside_candidates'] = all_outside
(HERE / 'summary.json').write_text(json.dumps(out, indent=1) + '\n')

with (HERE / 'all_additional_occurrences.tsv').open('w') as f:
    f.write('overlap\tresults_file\tsource\tpair_i\tpair_j\tclassification\tU_hex\tsha256\tin_known10080\tin_orbit39000\tprofile_match\tb_fixed\n')
    for tag, c in TAGS:
        allA = json.loads((HERE / f'{tag}_all_additional.json').read_text())
        by_hex = {x['U_hex']: x for x in allA['records']}
        for o in allA['occurrences']:
            r = by_hex[o['U_hex']]
            f.write(f"{c}\t{o['results_file']}\t{o['source']}\t{o['pair'][0]}\t{o['pair'][1]}\t{o['classification']}\t{o['U_hex']}\t{o['sha256']}\t{int(o['in_known10080'])}\t{int(o['in_orbit39000'])}\t{'+'.join(r['profile_matches_known']) or 'UNMATCHED'}\t{int(r['b_diag']['b_fixed'])}\n")
with (HERE / 'outside_candidates_membership.tsv').open('w') as f:
    f.write('overlap\tU_hex\tsha256\tprofile_match\tb_fixed\toccurrences\tsource_pairs\thit_step\twalk_ms\tterminal_hex\tterminal_orbit\torbit_profile_consistent\n')
    for x in all_outside:
        occ = ';'.join(f"{o['source']}:{o['pair'][0]},{o['pair'][1]}" for o in x['occurrences'])
        f.write(f"{x['overlap']}\t{x['U_hex']}\t{x['sha256']}\t{'+'.join(x['profile_matches_known']) or 'UNMATCHED'}\t{int(x['b_diag']['b_fixed'])}\t{len(x['occurrences'])}\t{occ}\t{x['hit_step']}\t{x['walk_ms']}\t{x['terminal_hex']}\t{x['terminal_orbit'] or 'UNCLASSIFIED'}\t{int(bool(x['orbit_profile_consistent']))}\n")
print('overall', json.dumps(out['overall'], indent=1))
print('wrote', HERE / 'summary.json')
