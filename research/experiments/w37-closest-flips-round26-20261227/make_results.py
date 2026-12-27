import json,math,os
rows=[]
for fn in ['fast_ge45.txt','fast_lt45.txt']:
    for line in open('scratch/closest-flips-round26/'+fn):
        if line.startswith('ov='):
            d={k:int(v) for k,v in (x.split('=') for x in line.split())}; rows.append(d)
rows.sort(key=lambda r:-r['ov'])
hist={str(r['ov']):r['pairs'] for r in rows}
res={
 'task':'task-122 closest-cover component flips from known10080 via B-orbit decomposition',
 'scope':'scratch only; no commits; no tracked edits',
 'known_masks':{'source':'research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json mask_hex','n':10080,'distinct':10080,'size':100,'loads':{'2':400},'B_fixed':True,'fixed_lines':[180,186,223,241,272,290,327,333],'matches_S_known':10080},
 'pair_enumeration':{'unordered_pairs':math.comb(10080,2),'pairs_scanned_all_support':sum(r['pairs'] for r in rows),'pairs_scanned_cross_sign':sum(r['pairs'] for r in rows),'max_overlap':max(r['ov'] for r in rows),'min_overlap':min(r['ov'] for r in rows),'closest_distance':48,'min_trade_volume_a':24,'pairs_at_overlap76':hist['76'],'overlap_histogram':hist,'zero_count_overlaps':sorted(set(range(1,101))-set(int(k) for k in hist))},
 'all_support_components':{'connected_pairs':sum(r['connected'] for r in rows),'disconnected_pairs':sum(r['disconnected'] for r in rows),'non_b_stable_pairs':sum(r['nonstable_pairs'] for r in rows),'non_b_stable_components':sum(r['nonstable_comps'] for r in rows),'component_count_for_every_pair':1,'signature_all':'single connected component = full support; automatically B-stable'},
 'cross_sign_components':{'connected_pairs':50798160,'disconnected_pairs':0,'non_b_stable_pairs':0,'non_b_stable_components':0,'component_count_for_every_pair':1,'note':'edges only between opposite-sign support lines sharing a point; finer graph, still connected for every pair'},
 'candidates':{'count':0,'non_B_fixed_covers':0,'spwalk_invoked':False,'reason':'unique component is full support; flipping gives t from s or s from t, both literal known10080 and B-fixed'},
 'independent_checks':{'python_random_pairs_both_graphs_connected':400,'python_targeted_low_overlap_pairs_both_graphs_connected':60,'targeted_overlap_range':[1,8],'python_nearest_ov76_pairs_both_graphs_connected':5712,'nearest_B_stable_and_flip_equals_t':True,'spwalk_compiled':True,'transvections_sha256':'864964C94B0E574B616F2F30A38A2EFD46E6E2F4C83568874EBF8989300417B1'},
 'limits':['Exhaustive only over unordered pairs of literal known10080 masks and the two specified incidence component graphs.','Does not rule out conformal balanced sub-trades not aligned with incidence components, non-B-fixed covers outside this census, or other families.','No timeouts: full scans completed.'],
 'files':['README.md','REPORT.md','results.json','build_assets.py','pairs.cpp','analyze.cpp','fastdecomp.cpp','fastcross.cpp','verify.py','histogram.txt','fast_ge45.txt','fast_lt45.txt','cross_ge45.txt','cross_lt45.txt','nearest_ov76.tsv','verify.log']
}
json.dump(res,open('scratch/closest-flips-round26/results.json','w'),indent=1)
print('wrote results.json; keys',list(res))

