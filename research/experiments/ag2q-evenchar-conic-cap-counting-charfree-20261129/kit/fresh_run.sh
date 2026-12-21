#!/bin/bash
# K1429 kit fresh run: regenerate every output in out/ from scratch and verify against
# the pinned expectations of the declaration. Usage: ./fresh_run.sh [step ...]
# Steps: conic census mult normal c6q4 c6q8 sample verify check
set -e
cd "$(dirname "$0")"
mkdir -p ../out
run_step() {
  case "$1" in
    conic)   node conic_enum.js 2 3 4 > ../out/conic_census.json ;;
    census)  node census.js > ../out/cap_census.json ;;
    mult)    node mult_check.js 2 3 > ../out/mult_check.json ;;
    normal)  node normal_forms.js 2 3 4 > ../out/normal_forms.json ;;
    c6q4)    node classify6.js q4 > ../out/classify6_q4.json ;;
    c6q8)    node classify6.js q8 > ../out/classify6_q8.json ;;
    sample)  node sample_q8.js 10000 > ../out/sample_q8.json ;;
    verify)  python3 verify_k1429.py all > ../out/verify_k1429.json ;;
    check)   node check.js ;;
    *) echo "unknown step $1" >&2; exit 2 ;;
  esac
}
ALL="conic census mult normal c6q4 c6q8 sample verify check"
if [ "$#" -eq 0 ]; then set -- $ALL; fi
for s in "$@"; do
  echo "=== step: $s"
  run_step "$s"
done
