#!/bin/bash
# make_worklists.sh : split band 1e10<e<=4e10 (208 orbits, e-ascending) into 2 lane worklists by index parity
# requires plan65.jsonl (canon-plan65 output) in cwd
jq -r 'select((.e|tonumber) > 1e10 and (.e|tonumber) <= 4e10) | .rep' plan65.jsonl | awk 'NR%2==1' > laneA.reps
jq -r 'select((.e|tonumber) > 1e10 and (.e|tonumber) <= 4e10) | .rep' plan65.jsonl | awk 'NR%2==0' > laneB.reps
wc -l laneA.reps laneB.reps
