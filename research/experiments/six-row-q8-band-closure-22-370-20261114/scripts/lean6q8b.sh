#!/bin/bash
# lean6q8b.sh — one (6,m,8) def-mode band instance, adapted from the published
# lean6q8.sh (same record format; adds CNF sha256 sidecar + 1500s INDET retry).
# Usage: ./lean6q8b.sh W M Q OUTDIR
set -u
W=$1; M=$2; Q=$3; OUT=$4
SCR=/home/user/work6q8
KS=$SCR/bin/kissat
DV="$SCR/decode_verify.js"
VW="$SCR/verify_witness.py"
export SEVEN_SCRIPTS=$SCR/seven
mkdir -p "$OUT"
TAG="s${W}x${M}q${Q}_none"
CNF="$OUT/$TAG.cnf"
KSOUT="$OUT/$TAG.kissat.txt"
META=$(node --max-old-space-size=6144 "$SCR/genfast3.js" "$W" "$M" "$Q" --deficient "$CNF")
echo "$META" > "$OUT/$TAG.meta.json"
SHA=$(sha256sum "$CNF" | awk '{print $1}')
echo "$TAG $SHA" >> "$OUT/cnf-sha256.txt"
T0=$(date +%s.%N)
timeout 230 "$KS" "$CNF" > "$KSOUT" 2>&1
KSRC=$?
if [ "$KSRC" != "10" ] && [ "$KSRC" != "20" ]; then
  # disclosed extension: one 1500s retry on the same CNF
  timeout 1500 "$KS" "$CNF" > "$KSOUT" 2>&1
  KSRC=$?
fi
T1=$(date +%s.%N)
KSEC=$(echo "$T1 $T0" | awk '{printf "%.1f", $1-$2}')
KCONF=$(grep -E "^c conflicts" "$KSOUT" | tail -1 | awk '{print $3}')
if [ "$KSRC" = "10" ]; then KRES=SAT; elif [ "$KSRC" = "20" ]; then KRES=UNSAT; else KRES=INDET; fi
VARS=$(echo "$META" | jq -r '.vars')
REC="{\"w\":$W,\"m\":$M,\"q\":$Q,\"lex\":\"none\",\"generator\":\"genfast3\",\"vars\":$VARS,\"clauses\":$(echo "$META" | jq -r '.clauses'),\"curves\":$(echo "$META" | jq -r '.curves'),\"kissat\":{\"result\":\"$KRES\",\"rc\":$KSRC,\"conflicts\":${KCONF:-null},\"sec\":$KSEC}"
if [ "$KRES" = "SAT" ]; then
  grep "^v " "$KSOUT" > "$OUT/$TAG.model.txt"
  DVO=$(node "$DV" "$W" "$M" "$Q" "$OUT/$TAG.model.txt")
  echo "$DVO" > "$OUT/$TAG.witness.json"
  STONES=$(echo "$DVO" | jq -c '.stones')
  PY=$(printf '%s' "$STONES" | python3 "$VW" "$W" "$M" "$Q")
  JSOK=$(echo "$DVO" | jq -c '{ok: .jsVerify.ok, size: .jsVerify.size, rows: .jsVerify.rows}')
  PYOK=$(printf '%s' "$PY" | jq -c '{ok, n, rows, min_row}')
  REC="$REC,\"witness\":$DVO,\"jsVerify\":$JSOK,\"pyVerify\":$PYOK"
  echo "SAT_WITNESS $TAG"
fi
REC="$REC,\"date\":\"$(date -u +%FT%TZ)\"}"
echo "$REC" >> "$OUT/records.jsonl"
echo "$REC"
rm -f "$CNF"