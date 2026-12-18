#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for p in "$@"; do
  echo "== p=$p start $(date -u +%H:%M:%S)"
  rm -f edges/.tmp_opt_${p}_*
  ./forbidden_edges_opt "$p"
  cat edges/.tmp_opt_${p}_* | LC_ALL=C sort -n -k1,1 -k2,2 -k3,3 -k4,4 > edges/edges_${p}.txt
  rm -f edges/.tmp_opt_${p}_*
  wc -l edges/edges_${p}.txt
  sha256sum edges/edges_${p}.txt
  echo "== p=$p done $(date -u +%H:%M:%S)"
done
