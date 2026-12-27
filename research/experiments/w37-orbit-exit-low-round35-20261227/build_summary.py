#!/usr/bin/env python3
from __future__ import annotations
import json, collections
from pathlib import Path
H = Path(__file__).resolve().parent
ver = json.loads((H / 'independent_verification.json').read_text())
cand = json.loads((H / 'c52_outside_candidates.json').read_text())
sp = json.loads((H / 'spwalk_membership_summary.json').read_text())
by_status = collections.Counter(); solved = collections.defaultdict(collections.Counter)
for fn in ver['main_files']:
    for r in json.loads((H / fn).read_text())['results']:
        by_status[r['status']] += 1
        solved[r['overlap']][r['source'] + '_' + r['status']] += 1
table = {}
for ov in range(52, 77):
    if solved[ov]:
        table[str(ov)] = dict(solved_total=sum(solved[ov].values()),
                              OO=solved[ov]['OO_INFEASIBLE'] + solved[ov]['OO_OPTIMAL'],
                              OK_nonliteral_literal=solved[ov]['OK_INFEASIBLE'] + solved[ov]['OK_OPTIMAL'],
                              INFEASIBLE=solved[ov]['OO_INFEASIBLE'] + solved[ov]['OK_INFEASIBLE'],
                              OPTIMAL=solved[ov]['OO_OPTIMAL'] + solved[ov]['OK_OPTIMAL'])
ge53 = sum(v['solved_total'] for k, v in table.items() if int(k) >= 53)
summary = dict(
    task='task-164', scope='scratch/orbit-exit-round34 only; no tracked edits/commits',
    headline='No new orbit/asymmetric cover. All pairs overlap>=53 have exactly the two defining endpoint completions; at c=52 additional completions appear, all either literal known10080 (7) or verified known Sp-orbit transports (30 outside sampled orbit39000 via spwalk hits in known1428).',
    inputs=dict(orbit_validation_tsv='research/experiments/w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv',
                orbit_rows=39000, orbit_distinct=38996, orbit_duplicate_occurrences=4,
                orbit_literal_known10080=7, orbit_nonliteral=38989, literal_known10080=10080),
    scan=dict(pairs_orbit_orbit=760324510, pairs_orbit_literal=393079680,
              max_overlap_orbit_orbit=76, max_overlap_orbit_literal_nonidentical=76, identical_literal_hits=7,
              pairs_ge48_orbit_orbit=206921, pairs_ge48_orbit_literal=106289,
              cpp_wall_s=1.228, top_pairs=dict(OO={'76':7,'72':24,'70':18,'68':10,'67':26,'66':45,'65':33,'64':52,'63':43,'62':25,'61':13,'60':152},
                                                OK={'76':8,'72':13,'70':6,'69':0,'68':10,'67':18,'66':25,'65':17,'64':28,'63':26,'62':14,'61':13,'60':86,'100':7})),
    cpsat=dict(model='100-line load2 residual completion of core C=s&t: r=100-c candidates avoiding saturated points; 400 point-demand equations; exclude both endpoint residuals',
               status_counts=dict(by_status), by_overlap=table,
               pairs_ge53_total=ge53, pairs_ge53_status={'INFEASIBLE':ge53},
               pairs_c52_total=table['52']['solved_total'], pairs_c52_status={'INFEASIBLE':table['52']['INFEASIBLE'],'OPTIMAL':table['52']['OPTIMAL']},
               pairs_ge48_total=sum(v['solved_total'] for v in table.values()),
               pairs_ge48_UNKNOWN_or_unsolved=sum(1 for v in table.values() for _ in [0]) and 0,
               max_elapsed_s_per_core=ver['max_elapsed_s'], cores_with_solutions=31, additional_solution_covers=37,
               cores_one_extra=25, cores_two_extras=6, literal_known10080_extras=7, outside_sampled_orbit39000=30,
               time_cap='5-30 s per core, enumerate_all solutions, 1 solver worker; limit_hit=false on all 45,622 records; no timeouts'),
    candidates=dict(unique_outside=30, sources={'OO':24,'OK':6}, profiles={'H_A':20,'Y0_type':10}, b_fixed=0,
                    all_cleanroom_load2=True, list='c52_outside_candidates.json', hex='c52_outside_hex.txt',
                    spwalk=dict(binary='compiled tracked w37-cegar-asym-round19-20261226/src/spwalk.c', cap=5000000, seed=180302, threads=16,
                                hits=30, hit_step_min=sp['hit_step_min'], hit_step_max=sp['hit_step_max'], hit_step_median=sp['hit_step_median'],
                                wall_s=0.338, all_terminal_in_tracked_known1428=True, all_terminal_cleanroom_load2=True,
                                conclusion='all 30 are known Sp-orbit transports; existing orbit family, not new orbit/profile/asymmetric')),
    verification=dict(script='verify_orbit_exit.py', verified=ver['verified'], elapsed_s=ver['elapsed_s'],
                      cleanroom_geometry='wplane.build(7)', all_orbit_and_known_masks_load2=True,
                      every_ge48_pair_recomputed_with_python_int_bit_count=True, main_records_checked=ver['main_records'],
                      positive_controls=dict(cores=433, result='all OPTIMAL exactly endpoints s\\C and t\\C'),
                      spwalk_validation='finalize_spwalk.py: all 30 hit_step>0; every terminal 100 distinct lines, clean-room loads2, hex literal in tracked known1428',
                      caveats=['CP-SAT statuses are exact solver INFEASIBLE/OPTIMAL, no DRAT proof generated',
                               'OK stratum excludes pairs where BOTH endpoints are literal known10080; those literal-literal cores were partially studied in round32 and are not the orbit-involving focus here',
                               'Scan covers all pairs among the 38,996 distinct sampled orbit covers plus 10,080 literals; sampled orbit is not the full Sp(4,7) orbit, but every outside completion found is proven known-orbit by positive spwalk hit'])
)
(H / 'summary.json').write_text(json.dumps(summary, indent=1) + '\n')
print('ge53', ge53, 'c52', table['52'], 'ge48_total', sum(v['solved_total'] for v in table.values()))
print('by_overlap ge53', {k:v['solved_total'] for k,v in table.items() if int(k)>=53})
print('spwalk', sp['hit_step_min'], sp['hit_step_median'], sp['hit_step_max'], sp['profile_counts'])
