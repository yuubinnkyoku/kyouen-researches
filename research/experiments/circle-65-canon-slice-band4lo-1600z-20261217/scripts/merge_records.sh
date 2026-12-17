#!/bin/bash
# merge_records.sh : combine lane records + 1545z contributed records into output/band4lo-records.jsonl
# dedup by rep (my lane records take precedence over contributed; values agree deterministically - xcheck 13/13)
# usage: ./merge_records.sh
mkdir -p output
cat records-laneA.jsonl records-laneB.jsonl tier4low-1545z-records.jsonl 2>/dev/null | jq -c '.' | jq -s 'unique_by(.rep) | sort_by(.rep)' | jq -c '.[]' > output/band4lo-records.jsonl
wc -l output/band4lo-records.jsonl
