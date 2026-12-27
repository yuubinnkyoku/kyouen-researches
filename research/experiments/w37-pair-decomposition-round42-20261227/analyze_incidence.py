import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze
import numpy as np

A = analyze()
lines = A['lines']; cand = A['cand']; dem = A['dem']
pvs = [j for j, l in A['pair_vars']]
svs = [j for j, l in A['sing_vars']]
nvs = [j for j, l in A['neut_vars']]
D1 = A['D1']; D2 = A['D2']; d1idx = A['d1idx']
# pair line point sets (8 points each)
pair_pts = {j: set(lines[cand[j]]) for j in pvs}
# number of pair-lines meeting each candidate line (point intersection)
meet = {}
for j in range(372):
    pts = set(lines[cand[j]])
    if j in pvs:
        meet[j] = sum(1 for q in pvs if q != j and pts & pair_pts[q])
    else:
        meet[j] = sum(1 for q in pvs if pts & pair_pts[q])
print('meet counts neutral', collections.Counter(meet[j] for j in nvs))
print('meet counts singleton', collections.Counter(meet[j] for j in svs))
# for singleton, separate own pair intersection at D1 vs D2
own_pair = {}
for j in svs:
    u = A['line_hits_D1'][j][0]
    # which pair line has endpoint u
    q = [q for q in pvs if u in set(A['line_hits_D1'][q])][0]
    own_pair[j] = q
    pts = set(lines[cand[j]])
    inter = pts & pair_pts[q]
    # print unusual
print('singleton meet with own pair', collections.Counter((meet[j], len(set(lines[cand[j]]) & pair_pts[own_pair[j]])) for j in svs))
# For each point p in D2, which pair-lines cover it? (only G8b points)
onpair = {p: [] for p in D2}
for q in pvs:
    for p in lines[cand[q]]:
        if dem[p] == 2:
            onpair[p].append(q)
print('D2 points on >1 pairline', [(p,v) for p,v in onpair.items() if len(v)>1][:5], 'count on1', sum(1 for v in onpair.values() if len(v)==1))
# Count for each line how many of its D2 points lie on pair-lines
emp = {}
for j in nvs:
    emp[j] = sum(1 for p in A['line_hits_D2'][j] if len(onpair[p])==1)
for j in svs:
    u = A['line_hits_D1'][j][0]
    # D2 hits on pair lines includes own pair's D2 points; but meeting own pair at D1 already counted in meet
    # count D2 points on any pairline
    d = sum(1 for p in A['line_hits_D2'][j] if len(onpair[p])==1)
    assert meet[j] == 1 + d, (j, meet[j], d)
print('neutral points-on-pairline distribution', collections.Counter(emp[j] for j in nvs))
print('singleton D2-points-on-pairline distribution', collections.Counter(meet[j]-1 for j in svs))
# For each D2 point p, its incident neutral/singleton lines; print group intersections with pair lines
# check for any linear relation: weight of variable maybe based on onpair + singleton
# Also analyze neutral line intersections among themselves: each neutral line has 8 D2 pts; count other neutral lines it meets
print('pair line weights intersections: ')
for q in pvs:
    print('q', q, 'line', cand[q], 'D1 ends', [d1idx[p] for p in A['line_hits_D1'][q]], 'D2', A['line_hits_D2'][q])
