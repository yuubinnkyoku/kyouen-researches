import json, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
m=json.load(open(os.path.join(HERE,'lex_meta.json'))); a=json.load(open(os.path.join(HERE,'analyze.json'))); v=json.load(open(os.path.join(HERE,'verify_encoding.json')))
summary={
 "task":"task-197 orbit-symbreak-round41",
 "status":"BOUNDED / UNKNOWN: no outside-known SAT model, no UNSAT, no completeness claim",
 "timestamp_jst":"2026-12-28T07:41+09:00",
 "tracked_edits":False,"commits":False,"scratch_dir":"scratch/orbit-symbreak-round41","scratch_bytes_before_report":4929392,
 "inputs":{"residual_cnf_sha256":"cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd","residual_vars":372,"residual_clauses":20712,
           "Hcand_sha256":"7007e12d717fcbf9..."},
 "validation":{
   "H_rows_permutations_closed_inverses":True,"H_candidate_orbit_sizes":[12,36,36,72,72,72,72],
   "baseline":{"raw118":118,"distinct_orbits":87,"raw_union":12132,"size_hist":a["baseline"]["orbit_size_hist"]},
   "known91":{"distinct_orbits":91,"raw_union":12708,"size_hist":a["known91"]["orbit_size_hist"],"new_info":a["known91"]["new_info"]},
   "complete_known_six_census":{"source":"scratch/known-anchor-gen-round41/generated_orbits.tsv","orbits":286,"raw_masks":37296,
       "weight_hist":{"144":238,"72":36,"36":12},"label_orbits":{"O1":29,"O2":29,"O3":23,"O4":91,"O5":23,"O6":91},
       "independently_validated":"all 286 reps and all 37296 members geometry-validated; every orbit size==weight and weight*stab==144; raw mask set equals generated_raw_masks.tsv; known91 subset; labels/summary matched",
       "H_orbits_distinct":True},
   "lex_direct":{"canonical_count":286,"canonical_satisfy_all_143":286,"noncanonical_count":37010,"noncanonical_violating_at_least_one":37010,"noncanonical_zero_violations":0,
                 "canonical_aux_extensions_all_satisfy":True,"all_known_37296_raw_satisfy_residual_cnf":True,
                 "noncanonical_violated_constraints_histogram":m["direct_validation"]["violated_constraints_hist_noncanon"]},
   "encoding_truth_table":{"tests":v["verify_encoding_tested"],"exhaustive_m_1_to_6":5460,"random_m_20_100_200_372":160,"mismatches":0}},
 "lex_cnf":{"order":"natural candidate index 0..371, bits 0<1","constraints":"x <=lex row_r(x) for all 143 nonidentity rows of H",
   "aux_vars":m["aux_vars"],"total_vars":m["nvars"],"lex_clauses":m["lex_clauses"],"total_clauses":m["nclauses"],
   "bytes":m["lex_cnf_bytes"],"sha256":m["lex_cnf_sha256"],"row_moved_stats":m["row_moved_stats"],
   "build_and_validate_seconds":371.82,"build_log":"build_lex.log","encoding_proof":"per-row compressed prefix-equality encoding; exhaustively checked for m=1..6 and random up to m=372"},
 "main_runs":{
   "note":"All runs launched on shared 16-logical-CPU machine during heavy contention (38 python processes, 100% CPU load observed). Construct_s is internal Solver construction only; wall is launch-to-kill and includes census/CNF load. Soft --time checked only between solve() calls; first solve never returned. PySAT exposes no mid-call conflicts, so no conflict counts available.",
   "lex_all286_preblocked":[
     {"tag":"lex_cad195_none_all286","solver":"cadical195","phases":"none","preblock":"all286 canonical reps","construct_s":3.008,"preblock_s":0.215,"start":"07:19:25","killed":"07:39:49","wall_s":1224,"cpu_s":716.41,"models":0,"result":"NO MODEL, NO UNSAT (killed mid first solve)"},
     {"tag":"lex_cad195_y0_all286","solver":"cadical195","phases":"y0","preblock":"all286 canonical reps","construct_s":2.051,"preblock_s":0.036,"start":"07:19:26","killed":"07:39:49","wall_s":1223,"cpu_s":752.69,"models":0,"result":"NO MODEL, NO UNSAT (killed mid first solve)"},
     {"tag":"lex_cad195_ck_all286","solver":"cadical195","phases":"canonical_known","preblock":"all286 canonical reps","construct_s":3.758,"preblock_s":0.039,"start":"07:19:26","killed":"07:39:49","wall_s":1223,"cpu_s":732.84,"models":0,"result":"NO MODEL, NO UNSAT (killed mid first solve)"},
     {"tag":"lex_cad300_none_all286","solver":"cadical300","phases":"none","preblock":"all286 canonical reps","construct_s":5.742,"preblock_s":0.197,"start":"07:19:26","killed":"07:39:49","wall_s":1223,"cpu_s":721.78,"models":0,"result":"NO MODEL, NO UNSAT (killed mid first solve)"},
     {"tag":"lex_glucose42_none_all286","solver":"glucose42","phases":"none","preblock":"all286 canonical reps","construct_s":3.309,"preblock_s":0.035,"start":"07:19:26","killed":"07:39:49","wall_s":1223,"cpu_s":770.52,"models":0,"result":"NO MODEL, NO UNSAT (killed mid first solve)"}
   ],
   "plain_control":{"tag":"plain_cad195_y0_all286","cnf":"residual.cnf","solver":"cadical195","phases":"y0","preblock":"all286 orbit members (37296 binary clauses)","construct_s":0.563,"preblock_s":1.201,"start":"07:35:08","killed":"07:39:49","wall_s":281,"cpu_s":224.02,"models":0,"result":"NO MODEL, NO UNSAT (killed mid first solve)"}
 },
 "counts":{"known_before_this_run":{"orbits":91,"raw":12708},"known_census_curated_external":{"orbits":286,"raw":37296},"new_outside_known_found_this_run":0,"new_inside_known_found_this_run":0,"unsat_proven":False,"completeness_claim":False},
 "diag":{"file":"diag.log","parse_s":5.77,"construct_cadical195_s":1.18,"construct_cadical300_s":0.94,"construct_glucose42_s":0.47},
 "artifacts":["common.py","analyze.py","analyze.log","analyze.json","lexcnf.py","verify_encoding.py/log/json","census.py","census.log","build_lex.py","build_lex.log","lex_natural.cnf","lex_meta.json","census_canonical286.tsv","run_sat.py","processes_at_kill.txt","*_models.tsv","*.log"],
 "honest_conclusion":"Direct lex-leader symmetry breaking is sound and validated exhaustively on all 37296 known raw models: exactly 286 canonical models survive, each satisfying all 143 H-lex constraints; all 37010 noncanonical members violate at least one constraint. However, with all 286 known H-orbits preblocked, five lex-broken solver configurations and one plain orbit-blocking control found neither a SAT outside-known model nor an UNSAT proof in their bounded runs. Therefore classification completeness is NOT established by this run; no outside-known witness and no excess found."
}
json.dump(summary, open(os.path.join(HERE,'summary.json'),'w'), indent=1)
print('summary written')
