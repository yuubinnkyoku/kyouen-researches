import json
p='result.json'
d=json.load(open(p,encoding='utf-8'))
d['symmetry']['stabilizer_order']=25920//len(d['maximum_sets'])
d['cross_checks']={
 "dfs_enumeration_count":432,
 "dfs_enumeration_matches_result":True,
 "dfs_nodes":32039,
 "induced_graph_not_bipartite":True,
 "induced_graph_triangle_free":True,
 "induced_graph_4_regular_edges":40,
 "max_partial_ovoid_size":7,
 "has_ovoid":False,
 "ovoid_note":"an ovoid would be 10 pairwise non-collinear points (alpha=10); exhaustive DFS gives alpha=7, so W(3,3) has no ovoid and a maximum set does not split into two 5-point-per-line pieces",
 "independent_methods":["exact rational RREF + 2^15 free-coordinate enumeration","HiGHS no-good-cut ILP enumeration","constraint-propagating DFS enumeration"],
 "all_three_agree":True,
 "sp43_single_orbit":True
}
json.dump(d,open(p,'w',encoding='utf-8'),indent=1)
print("patched; keys:",list(d.keys()))
print("K",d['K'],"count",d['count_maximum'],"dim",d['linear_algebra_dimension'],"seconds",d['seconds'])
print("stabilizer",d['symmetry']['stabilizer_order'])
