#!/bin/bash
# watcher4725.sh [deadline_epoch] — watches the class-4725 lane log and runs
# 60M side escalations for rows the lane leaves unresolved at its 30M cap:
#   (a) gate-indef-30m rows  -> full escalation (gate 60M 4-pass + third pair)
#   (b) gate-resolved / third-INDET-at-30M rows -> third-only 60M battery
# Adapted from the published 4137 watcher4137.sh for the 175th-lane class-4725
# segment (rows 2332..2387). Processes one row at a time (sequential, 1 core on
# top of the lane driver). Resume-safe: .esc.done / .esc.indef60 / .esc.CONFLICT
# / .esc.busy markers. Reads the lane log with full cat reads (stale-cache
# lesson). Never writes to the lane dir.
set -u
W=/home/user/kwork/esc4725
L=/home/user/knowledge/kyouen-research/_n11-175th-class4725-lane
LOG=$L/output/lane4725.log
DEADLINE=${1:-$(( $(date +%s) + 12000 ))}
mkdir -p "$W"
echo "$(date -u '+%F %T') WATCHER4725_START pid=$$ deadline=$DEADLINE bin_pin=$(sha256sum "$L/bin/host_bin" 2>/dev/null | cut -c1-16)" >> "$W/watcher.log"

handled () {  # $1=row
  [ -f "$W/r$1/r$1.esc.done" ] || [ -f "$W/r$1/r$1.esc.indef60" ] || [ -f "$W/r$1/r$1.esc.CONFLICT" ]
}

while [ "$(date +%s)" -lt "$DEADLINE" ]; do
  snap=$(cat "$LOG" 2>/dev/null)
  if [ -z "$snap" ]; then sleep 60; continue; fi

  # (a) gate-indef rows, once the lane has finished the row (third INDET or third pair line)
  for row in $(printf '%s\n' "$snap" | grep -aoE 'r[0-9]{4} 30M 4/4 node-exact INDET \(gate-indef-30m\)' | grep -oE '[0-9]{4}' | sort -u); do
    { [ "$row" -ge 2332 ] && [ "$row" -le 2387 ]; } || continue
    handled "$row" && continue
    [ -f "$W/r$row/r$row.esc.busy" ] && continue
    { printf '%s\n' "$snap" | grep -aq "r$row third INDET at 30M" || printf '%s\n' "$snap" | grep -aq "r$row third pair node-identical"; } || continue
    mkdir -p "$W/r$row"; touch "$W/r$row/r$row.esc.busy"
    echo "$(date -u '+%F %T') dispatch r$row mode=full" >> "$W/watcher.log"
    bash "$W/esc_one4725.sh" "$row" full >> "$W/r$row/esc.log" 2>&1
    rc=$?
    rm -f "$W/r$row/r$row.esc.busy"
    echo "$(date -u '+%F %T') finished r$row mode=full rc=$rc" >> "$W/watcher.log"
  done

  # (b) third-only rows: gate resolved, third INDET at 30M, and NOT gate-indef
  for row in $(printf '%s\n' "$snap" | grep -aoE 'r[0-9]{4} third INDET at 30M' | grep -oE '[0-9]{4}' | sort -u); do
    { [ "$row" -ge 2332 ] && [ "$row" -le 2387 ]; } || continue
    printf '%s\n' "$snap" | grep -aq "r$row 30M 4/4 node-exact INDET (gate-indef-30m)" && continue
    handled "$row" && continue
    [ -f "$W/r$row/r$row.esc.busy" ] && continue
    mkdir -p "$W/r$row"; touch "$W/r$row/r$row.esc.busy"
    echo "$(date -u '+%F %T') dispatch r$row mode=thirdonly" >> "$W/watcher.log"
    bash "$W/esc_one4725.sh" "$row" thirdonly >> "$W/r$row/esc.log" 2>&1
    rc=$?
    rm -f "$W/r$row/r$row.esc.busy"
    echo "$(date -u '+%F %T') finished r$row mode=thirdonly rc=$rc" >> "$W/watcher.log"
  done

  sleep 60
done
echo "$(date -u '+%F %T') WATCHER4725_END (deadline)" >> "$W/watcher.log"
