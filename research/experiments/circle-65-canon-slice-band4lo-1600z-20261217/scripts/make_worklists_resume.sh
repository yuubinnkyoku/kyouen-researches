#!/bin/bash
# make_worklists_resume.sh <records.jsonl> : build RESUME worklists excluding already-completed reps
# IMPORTANT: writes to laneA-resume.reps / laneB-resume.reps (NEVER overwrite lane*.reps in place -
# a running drive_lane.sh holds the file open and an in-place truncate causes premature EOF - 1600z own-bug)
# usage: ./make_worklists_resume.sh output/band4lo-records.jsonl
# then: setsid nohup bash drive_lane.sh A laneA-resume.reps < /dev/null > /dev/null 2>&1 &
recs=$1
jq -r 'select((.e|tonumber) > 1e10 and (.e|tonumber) <= 4e10) | .rep' plan65.jsonl | \
  grep -vxF -f <(jq -r '.rep' "$recs") | awk 'NR%2==1' > laneA-resume.reps
jq -r 'select((.e|tonumber) > 1e10 and (.e|tonumber) <= 4e10) | .rep' plan65.jsonl | \
  grep -vxF -f <(jq -r '.rep' "$recs") | awk 'NR%2==0' > laneB-resume.reps
wc -l laneA-resume.reps laneB-resume.reps
