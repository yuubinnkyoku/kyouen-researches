#!/usr/bin/env bash
# Reproduces all outputs/*.json for the K1492 verification kit.
set -euo pipefail
mkdir -p outputs

# 1. model sanity (GQ params + explicit-conjugate model-B isomorphism)
node w37kit.js models > outputs/models_check.json

# 2. calibration: q=3 exact DFS (tau=11: K=10 absent / K=11 present)
node w37kit.js exact 3 10  > outputs/exact_q3_k10.json
node w37kit.js exact 3 11  > outputs/exact_q3_k11.json

# 3. q=5 published witness compatibility (K1487 29-point indices)
node w37kit.js w5check > outputs/w5_witness_check.json

# 4. plane-minus-radical construction (blocking, tau <= q^2+q; pencil k=0 analog)
node w37kit.js plane 7 > outputs/plane7_construction.json

# 5. SA at the exact minimum sizes (seed-deterministic).
#    Successes: q=3 k=11 (seed 1), q=5 k=29 (seed 4242), q=7 k=55 (seeds 101, 404).
node w37kit.js sa 3 11 1 10000      > outputs/sa_q3_k11.json
node w37kit.js sa 5 29 4242 20000  > outputs/sa_q5_k29_seed4242.json
node w37kit.js sa 7 55 101 20000  > outputs/sa_q7_k55_seed101.json
node w37kit.js sa 7 55 404 30000  > outputs/sa_q7_k55_seed404.json
#    Failures within the 83 s budget (SA is stochastic; not non-existence evidence):
#    k=55 with seeds 202/303/505/606/808/909 (best 6..15 uncovered),
#    k=54 with seed 101 (best 19 uncovered), k=53 with seed 101 (best 24 uncovered).
for s in 202 303 505 606 808 909; do
  node w37kit.js sa 7 55 $s 83000 > outputs/sa_q7_k55_seed$s.json
done
node w37kit.js sa 7 54 101 83000 > outputs/sa_q7_k54_seed101.json
node w37kit.js sa 7 53 101 83000 > outputs/sa_q7_k53_seed101.json

# 5b. witness index lists (reference form used by the commands below)
jq -c .set outputs/sa_q7_k55_seed101.json | sed 's/,/, /g' > outputs/witness_q7_1.json
jq -c .set outputs/sa_q7_k55_seed404.json | sed 's/,/, /g' > outputs/witness_q7_2.json
jq -c .set outputs/sa_q5_k29_seed4242.json | sed 's/,/, /g' > outputs/witness_q5_sa.json

# 6. witness verification (model A + model B) and structure
node w37kit.js verifyset 7 "$(cat outputs/witness_q7_1.json)" > outputs/verify_witness1.json
node w37kit.js verifyset 7 "$(cat outputs/witness_q7_2.json)" > outputs/verify_witness2.json
node w37kit.js structure 7 "$(cat outputs/witness_q7_1.json)" > outputs/structure_witness1.json
node w37kit.js structure 7 "$(cat outputs/witness_q7_2.json)" > outputs/structure_witness2.json

# 7. LNS shrink attempt 55 -> 54 (destroy + exact repair; all repairs failed)
printf '{"best":%s}' "$(cat outputs/witness_q7_1.json)" > outputs/lns_ckpt.json
node w37kit.js lns 7 101 83000 3 9 outputs/lns_ckpt.json > outputs/lns_q7_shrink_seed101.json

# 8. pencil family (K1490): independent enumeration + membership + blocking verification
#    q=3: 2,880 / q=5: 140,400 all verified; q=7: k=1 subfamily (156,800) verified,
#    membership of both SA witnesses resolved over the full 2,822,400-instance family.
node pencil.js 3 "[$(jq -c .witness outputs/exact_q3_k11.json),$(jq -c .set outputs/sa_q3_k11.json)]" all > outputs/pencil_q3_membership.json
node pencil.js 5 "[$(jq -c .set outputs/sa_q5_k29_seed4242.json),[1,7,14,19,20,24,35,39,44,47,49,57,62,67,69,72,73,85,90,95,99,103,108,112,113,123,125,131,141]]" all > outputs/pencil_q5_membership.json
node pencil.js 7 "[$(cat outputs/witness_q7_1.json),$(cat outputs/witness_q7_2.json)]" k1 > outputs/pencil_q7_membership.json
