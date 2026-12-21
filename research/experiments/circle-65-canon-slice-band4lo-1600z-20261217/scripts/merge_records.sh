#!/bin/bash
# merge_records.sh : combine published records + lane records + 1545z contribution into output/band4lo-records.jsonl
# dedup by rep (published > lane > contributed precedence; values agree deterministically)
# records-published.jsonl = the latest PUBLISHED band4lo-records.jsonl fetched from the repo (reset-resume baseline)
# usage: ./merge_records.sh
mkdir -p output
cat records-published.jsonl records-laneA.jsonl records-laneB.jsonl tier4low-1545z-records.jsonl 2>/dev/null | jq -c '.' | jq -s 'unique_by(.rep) | sort_by(.rep)' | jq -c '.[]' > output/band4lo-records.jsonl
wc -l output/band4lo-records.jsonl
