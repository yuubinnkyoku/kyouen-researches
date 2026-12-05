#!/bin/bash
cd /home/user/work/kfast
M=$1; S=$2
mkdir -p output/fullperm_m${M}_s${S}
for P in $(seq 0 $(python3 -c "import sys; sys.path.insert(0,'.'); from verify_mu6_census import arrangements; print(len(arrangements($M,$S))-1)")); do
  python3 verify_mu6_census.py fullperm $M $S $P > output/fullperm_m${M}_s${S}/perm$P.json 2> output/fullperm_m${M}_s${S}/perm$P.err || echo "PERM $P FAIL" >> output/fullperm_m${M}_s${S}/FAILED
done
echo DONE > output/fullperm_m${M}_s${S}/DONE
