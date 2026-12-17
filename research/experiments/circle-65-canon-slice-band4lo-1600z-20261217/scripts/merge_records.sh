#!/bin/bash
# merge_records.sh : combine lane records into output/band4lo-records.jsonl (dedup by rep, lane order A then B)
# usage: ./merge_records.sh
mkdir -p output
cat records-laneA.jsonl records-laneB.jsonl 2>/dev/null | jq -c '.' | jq -s 'unique_by(.rep) | sort_by(.rep)' | jq -c '.[]' > output/band4lo-records.jsonl
wc -l output/band4lo-records.jsonl
