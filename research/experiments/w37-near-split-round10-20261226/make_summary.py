import json,hashlib,statistics
from collections import Counter
from pathlib import Path
HERE=Path('scratch/neardefect-round10')
recs=[json.loads(l) for l in (HERE/'canonical835_sa_fixed.jsonl').read_text().splitlines() if l.strip()]
Ds=Counter(r['fixed100']['D'] for r in recs)
low=sorted(recs,key=lambda r:(r['fixed100']['D'],r['idx']))
repair=[json.loads(l) for l in (HERE/'repair_cpsat.jsonl').read_text().splitlines() if l.strip()][0]
known=json.loads((HERE/'pseudo1428_masks.json').read_text())
bench=[json.loads(l) for l in (HERE/'bench8.jsonl').read_text().splitlines() if l.strip()]
long4=json.loads((HERE/'sa_intensive4.json').read_text())
summary=dict(
 task='task-44 near-splitting defect and repair of round9 new1670 m4 covers',
 status='bounded exploration; no exact optimum proven; one repaired 2-cover found and identified as known1428 Sp-orbit (not new)',
 exact_minima_proven=0,
 defect_definition='D(C)=min_{h in {0,1}^200} sum_{p in 400} |sum_{l in C: p in l} h_l - 2|; fixed100 adds sum h=100',
 note_fixed100='For |H|=100 total deviation is 0, so D=2E with E=sum_p max(load_p-2,0)=n3+2n4; all SA values obey this.',
 step1_cpsat_naive=dict(
   script='defect_scan.py', setup='AddAbsEquality, 1 worker per solve, 8 parallel processes, timelimit10s, canonical idx0..7',
   optimal=0, feasible=16, note='all status FEASIBLE (not optimal); best objective values and bounds are weak, NOT minima',
   free=[dict(idx=r['idx'],D=r['D'],bound=r['best_bound'],wall_s=r['wall_s'],n=r['n_selected']) for r in bench if not r['fix_size']],
   fixed100=[dict(idx=r['idx'],D=r['D'],bound=r['best_bound'],wall_s=r['wall_s'],loads=r['loads']) for r in bench if r['fix_size']]),
 step1_cpsat_tuned=dict(script='cpsat_v2.py', setup='fixed100, symmetry h[C[0]]=0, hint from SA, 8 workers', probes=[
   dict(idx=0,variant='positive_excess_linear_channel',time_s=20.259,status='FEASIBLE',obj_E=41,D=82,obj_bound_E=4.0),
   dict(idx=0,variant='abs_AddAbsEquality',time_s=25.108,status='FEASIBLE',obj_D=82,obj_bound_D=8.0)],
   note='no improvement over planted SA hint; dual bounds far below incumbent, so not tight. RC2 MaxSAT probes were unresponsive even on a tiny random test and abandoned; no RC2 evidence used.'),
 step1_sa_heuristic=dict(
   script='local_defect.py / batch_sa.py', status='heuristic upper bounds only, not optimality proofs',
   intensive_canonical_idx0_3=[dict(idx=r['idx'],D=r['fixed100']['D'],E=r['fixed100']['E'],loads=r['fixed100']['loads']) for r in long4],
   partial_canonical835_scan=dict(covers_scanned=len(recs), index_range=[min(r['idx'] for r in recs),max(r['idx'] for r in recs)], planned=835,
     settings='fixed100 swap SA, 2 restarts x 120000 steps, T0=2.0,T1=0.05, 8 procs; stopped at lead wrap request',
     D_distribution={str(k):v for k,v in sorted(Ds.items())}, min_D=min(Ds), max_D=max(Ds), mean_D=round(statistics.mean(r['fixed100']['D'] for r in recs),3), median_D=statistics.median(r['fixed100']['D'] for r in recs),
     lowest=[dict(idx=r['idx'],mask_hex=r['mask_hex'],D=r['fixed100']['D'],E=r['fixed100']['E'],loads=r['fixed100']['loads']) for r in low[:8]]),
   free_bench4=[dict(idx=r['idx'],D=r['free']['D'],n_selected=r['free']['n'],loads=r['free']['loads']) for r in json.loads((HERE/'sa_bench4.json').read_text())]),
 step2_repair=dict(
   cpsat=dict(script='repair_cpsat.py', start='near-half H0 for canonical idx1 from sa_long4 fixed100 (D=64,E=32)', workers=8, timelimit_s=30,
     status=repair['status'], wall_s=repair['wall_s'], hamming_distance_to_H0=repair['dist'], dist_bound=repair['dist_bound'],
     valid_2cover=True, n_lines=100, loads={'2':400}, overlap_H0=repair['overlap_H0'], overlap_C=repair['overlap_C'], H_hex=repair['H_hex'],
     profile='H_A', profile_hist={'0':2356,'1':1664,'2':456,'3':72,'4':2}, overlap_Y0=28, subset_C=False,
     direct_in_known1428=False, direct_in_round6_candidate_files=False,
     sp_walk_hit=dict(known_set='reconstructed tracked pseudo_full_240.log known1428 (1428 unique, all verified; H_A586,H_B428,Y0_type414)', hit=True, step=251226, steps_run=251226, elapsed_s=22.58, seed=20261226, transvection_table='transvections_2400x400.npy copied byte-exact from scratch/switch-closure-round10'),
     conclusion='valid 2-cover but positive random Sp-transport hit to known1428; existing pseudo-involution orbit, known H_A profile, overlap Y0=28. NOT new; not disjoint from Y0; no split witness.'),
   local_search=dict(script='repair_ls.py', start='near-half H0 canonical idx1 (sa_long4)', neighborhood='all400 lines, 100 selected, swap SA minimizing P=sum(load-2)^2', restarts=4, steps_per_restart=250000, wall_s=7.03, best_P=48, best_D=48, valid_2cover_hit=False,
     note='bounded heuristic only; allowing outside-C lines improved D from H0 64 to 48 but no P=0 hit; not an infeasibility proof.'),
   not_attempted='repair from partial-scan D=32 covers idx35,128,190,229 and full1670/complement scan were not run before wrap.'),
 artifacts=dict(
   known1428_reconstructed=dict(file='pseudo1428_masks.json', n=known['n'], unique=known['unique'], all_verified=known['all_verified'], profile_label_counts=known['profile_label_counts']),
   transvection_table_sha256=hashlib.sha256((HERE/'transvections_2400x400.npy').read_bytes()).hexdigest()))
(HERE/'results_summary.json').write_text(json.dumps(summary,indent=1)+'\n')
print('wrote results_summary.json', (HERE/'results_summary.json').stat().st_size)
tot=sum(f.stat().st_size for f in HERE.rglob('*') if f.is_file())
print('scratch bytes',tot,'MB',round(tot/1048576,2))

