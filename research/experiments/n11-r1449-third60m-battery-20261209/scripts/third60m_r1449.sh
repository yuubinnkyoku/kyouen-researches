#!/bin/bash
# third60m_r1449.sh <deadline-epoch> -- third-60M escalation battery for r1449
# ONLY (class 5160, 167th lane row; key 1747396724139229184:65536, legal 102).
# ERRATUM context: the 10:50Z r1399+r1449 prereg (20480378) listed r1399 as a
# second open row, but r1399 was ALREADY closed on 2026-12-08 by the 224th kit
# (commit baf9aa52: third LOSS(2) @31,336,736 @60M, A/B node-identical,
# two-impl agreement with gate LOSS(2) @25,884,778 @30M; independently
# re-parsed ALL PASS, n11-224th-kit-reparse-20261208). r1449 is therefore
# class 5160's ONLY two-impl-open row. This battery supersedes the
# r1399+r1449 battery (killed by the ~11:22Z env reset with zero output;
# its r1399 A side was redundant work, nice-starved, no verdict lines).
# r1449 measured state (5160 lane raws): gate 30M 4/4 node-exact WIN(1)
# @26,964,405 (r1449.done "1 26964405 30000000"); third A @30M runlimit:cap
# (field8=15,310,523, wall 85.55s, ttOverwrites=25,805,688;
# r1449.third.done "0 30000001 30000000 indef"; no B runs).
# Same 30M signature as r1016/r5919/r5931/r5952/r5796 (and r1399) before
# their batteries; all resolved at the 60M cap. This battery re-runs the
# pinned third_impl.js pair (A/B independent runs) at the 60M cap.
# NO nice: this sandbox is cgroup-capped at 1 CPU core (cpu.max
# 100000/100000, measured ~1.06 cores busy); nice -n 19 starves a battery
# to ~1.6% CPU against normal-priority lane gates (r1399 A got 28.8s CPU
# in 29 min before the reset). All heavy procs run at normal priority and
# share the core. Staged by the ~11:25Z 2026-12-09 session. Resume-safe
# (per-side .out skipped if it already ends with a verdict line);
# reset-safe (outputs on the knowledge mount; engine restored from the
# battery third/). Verdicts NOT consumed; row remains adoption-pending
# scratch. 11x11 empty board UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-r1449-third60m-battery-20261209
WORK=/home/user/kwork/n1449t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/third60m.log
CAP=60000000

echo "$(date -u +%F' '%T) THIRD60M_R1449_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

run_row () {
  local row=$1 lo=$2 hi=$3 legal=$4
  for side in A B; do
    local out="$BAT/output/r${row}.third.${side}.${CAP}"
    if [ -s "$out" ] && grep -aq "^third," "$out"; then
      echo "$(date -u +%T) r${row} $side SKIP (done)" >> "$LOG"
      continue
    fi
    if [ "$(date +%s)" -ge "$DL" ]; then
      echo "$(date -u +%T) r${row} $side DEADLINE-STOP" >> "$LOG"
      return 1
    fi
    ( cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$CAP \
      > "$out" 2> "$out.err" )
    echo "$(date -u +%T) r${row} $side done: $(head -c 120 "$out")" >> "$LOG"
  done
  return 0
}

run_row 1449 1747396724139229184 65536 102

# summary
{
  echo "third-60m summary (r1449)"
  for side in A B; do
    echo "r1449 $side: $(cat "$BAT/output/r1449.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r1449.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/output/r1449.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r1449 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r1449.third.A.${CAP}")"
  else
    echo "r1449 third pair PENDING or MISMATCH"
  fi
} >> "$LOG"
echo "$(date -u +%T) THIRD60M_R1449_ALL_COMPLETE" >> "$LOG"
