#!/bin/bash
# runall44.sh — full publication run for the s44-prescan kit (k=23).
# Sequential windows (parallel window runs contend ~4x on this 2-core host).
# run-1: ep- then ep+ (append-only JSONL); run-2: same, fresh JSONLs (determinism).
# MERGE mode dedups duplicate spots (slice-rerun safety, identical in K2730/K2735/K2739/K2740 kits).
set -e
cd "$(dirname "$0")"
rm -f outputs/run2-epminus.jsonl outputs/run2-epplus.jsonl
echo "== run-2 epminus =="
SPOTJSONL=outputs/run2-epminus.jsonl WINDOWS=epminus node prescan44.js >> outputs/run2-epminus.log 2>&1
echo "== run-2 epplus =="
SPOTJSONL=outputs/run2-epplus.jsonl WINDOWS=epplus node prescan44.js >> outputs/run2-epplus.log 2>&1
echo "== merge run-1 =="
MERGE=1 SPOTJSONL=outputs/run1-epminus.jsonl,outputs/run1-epplus.jsonl node prescan44.js > outputs/prescan44.json
echo "== merge run-2 =="
MERGE=1 SPOTJSONL=outputs/run2-epminus.jsonl,outputs/run2-epplus.jsonl node prescan44.js > outputs/prescan44-run2.json
echo "== done =="
