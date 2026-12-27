#!/usr/bin/env python3
"""Finalize machine-readable statuses and certificates for task-152."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parents[1]
def sha(b): return hashlib.sha256(b).hexdigest()
def mask_sha(m): return sha(m.to_bytes(50,'little'))
def lines_sha(L): return sha(' '.join(str(x) for x in L).encode('ascii'))
val=json.loads((HERE/'results'/'validation_raw.json').read_text())
recs=val['records']
# map by c + tuple(X)
rmap={(r['c'],tuple(r['X'])):r for r in recs}
# parse spwalk
outside=[r for r in recs if not r['known10080_member']]
te=Path('research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt')
known1428=set(line.strip() for line in te.read_text().splitlines() if line.strip())
assert len(known1428)==1428
walk={}
for line in (HERE/'results'/'spwalk_membership.tsv').read_text().splitlines():
    if not line.startswith('SPWALK\t'): continue
    cols=line.split('\t'); idx=int(cols[1]); hit=int(cols[2]); maxs=int(cols[3]); el=float(cols[4]); term=[int(x) for x in cols[5].split()]
    assert len(term)==100 and len(set(term))==100
    m=sum(1<<l for l in term); h=f'{m:0100x}'
    walk[idx]=dict(index=idx,hit_step=hit,max_steps=maxs,hit=hit>0,elapsed_ms=el,terminal_lines=term,terminal_hex=h,terminal_literal_known1428=h in known1428)
assert len(walk)==len(outside)==3
# known10080 masks file for validation of completion membership
oc=json.loads(Path('research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
masks=[int(h,16) for h in oc['mask_hex']]
for i,r in enumerate(outside):
    w=walk[i]; assert w['hit']; assert w['terminal_literal_known1428']
    r['known1428_membership']=w
# certificates outside literal known10080
for i,r in enumerate(outside):
    r['direction']='outside_literal_known10080_inside_known1428_Sp_orbit'
    r['mask_sha256']=mask_sha(int(r['U_hex'],16))
    r['lines_sha256']=lines_sha(r['U_lines'])
    r['statement']='New explicit non-B-fixed 100-line 2-cover completing the lex-first known10080 pair core; NOT a new orbit/profile/asymmetric cover (positive Sp walk to known1428).'
# third completions that are other literal known10080 masks
inside_other=[r for r in recs if r['known10080_member'] and r['equals_known_residual_X'] is None]
known_other=[]
for r in inside_other:
    known_other.append(dict(c=r['c'],lex_pair=r['pair'],known10080_index=r['known10080_index'],U_hex=r['U_hex'],mask_sha256=mask_sha(int(r['U_hex'],16)),
                            b_fixed=r['b_fixed'],manual_load_ok=r['manual_load_ok'],matrix_load_ok=r['matrix_load_ok'],
                            classification='additional literal known10080 completion (not new cover)'))
(HERE/'results'/'candidates_new_explicit.json').write_text(json.dumps(dict(
    warning='All three are outside literal tracked known10080 but positive Sp-walk into known1428; known orbit transports, not new orbit/profile discoveries.',
    count=len(outside), candidates=outside),indent=1)+'\n')
(HERE/'results'/'additional_known10080_completions.json').write_text(json.dumps(dict(count=len(known_other),completions=known_other),indent=1)+'\n')
# core status union
allres=[]
for fn in ['third_top10_enum_60s.json','third_remaining59_enum_15s.json']:
    d=json.loads((HERE/'results'/fn).read_text())
    for r in d['results']:
        r=dict(r); r['source_file']=fn; allres.append(r)
assert len(allres)==69 and len({r['c'] for r in allres})==69
rows=[]
for r in sorted(allres,key=lambda x:-x['c']):
    c=r['c']; n=len(r['solutions'])
    assert r['exclude_known'] is True
    kinds=[]
    for X in r['solutions']:
        v=rmap[(c,tuple(X))]
        if v['known10080_member']: kinds.append(dict(kind='known10080',index=v['known10080_index']))
        else: kinds.append(dict(kind='outside_known10080_known1428_orbit',hit_step=v['known1428_membership']['hit_step']))
    if r['status']=='INFEASIBLE':
        assert n==0; verdict='ONLY_TWO_KNOWN_COMPLETIONS_exact_INFEASIBLE'; complete=True
    elif r['status']=='OPTIMAL':
        assert n>=1; verdict=f'{n}_additional_completion(s)_enumerated_complete_OPTIMAL'; complete=True
    elif r['status']=='FEASIBLE':
        verdict=f'bounded_{n}_additional_completion(s)_found_ENUMERATION_INCOMPLETE_FEASIBLE'; complete=False
    elif r['status']=='UNKNOWN':
        assert n==0; verdict='UNKNOWN_timeout_no_verdict'; complete=False
    else: raise ValueError(r['status'])
    rows.append(dict(c=c,lex_pair=r['pair'],r=r['r'],candidates=r['candidates'],status=r['status'],elapsed_s=r['elapsed_s'],branches=r['branches'],conflicts=r['conflicts'],
                     additional_solutions_count=n,additional_solution_kinds=kinds,verdict=verdict,exact_complete_for_this_core=complete,
                     known_residuals=r['known_residuals']))
(HERE/'results'/'status_by_core.json').write_text(json.dumps(dict(
    convention='Known residuals R_s=s\\C=N and R_t=t\\C=P of the lex-first pair for each overlap c. CP-SAT model excludes both; solutions listed are ADDITIONAL completions beyond these two.',
    caveat='Feasible/UNKNOWN are time-bounded; not negative proofs. Exact INFEASIBLE/OPTIMAL are solver-certified statuses for these exact models.',
    rows=rows),indent=1)+'\n')
with (HERE/'results'/'status_by_core.tsv').open('w',encoding='utf-8') as f:
    f.write('overlap\tvolume_a\tlex_s\tlex_t\tresidual_r\tcandidate_lines\tstatus\texact_complete\tadditional_count\telapsed_s\tbranches\tconflicts\tadditional_kinds\n')
    for x in rows:
        ks = ';'.join(str(k['kind']) + ':' + str(k.get('index', k.get('hit_step'))) for k in x['additional_solution_kinds'])
        vals = [x['c'], 100-x['c'], x['lex_pair'][0], x['lex_pair'][1], x['r'], x['candidates'], x['status'], x['exact_complete_for_this_core'], x['additional_solutions_count'], x['elapsed_s'], x['branches'], x['conflicts'], ks]
        f.write('\t'.join(str(v) for v in vals) + '\n')
print('outside',[(r['c'],r['pair'],r['known1428_membership']['hit_step'],r['known1428_membership']['terminal_literal_known1428'],r['mask_sha256']) for r in outside])
print('inside other',[(r['c'],r['known10080_index']) for r in known_other])
print('status counts',Counter(r['status'] for r in rows))
print('exact complete',sum(r['exact_complete_for_this_core'] for r in rows),'of',len(rows))
print('additional solutions',sum(r['additional_solutions_count'] for r in rows),'cores with additional',[r['c'] for r in rows if r['additional_solutions_count']])
