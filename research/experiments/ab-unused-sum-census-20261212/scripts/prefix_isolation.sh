#!/bin/sh
# prefix_isolation.sh — driver for the prefix-isolation experiment on the
# published (2,6)@20 column-full witness (K2151 kit, u=21).
#
# Fixes the first k columns of the published witness via ABSEARCH_PREFIX and
# asks the FORCE-U engine (absearch_u.js) for a completion with unused sum u.
# Complete UNSAT (timeout=false) rigorously proves: no column-full witness with
# these first k columns has unused sum u. u values already used by a prefix
# column's pair sums fail trivially (prefix conflict); genuine targets are
# u in {13,21,25,29,33} minus the prefix's own sums.
#
# usage: sh prefix_isolation.sh   (from the scripts/ directory; ~6 min total)
set -e
P12="7,49,98,17920,393728,794624,896,267264,573440,655362,324,12289"
P10="7,49,98,17920,393728,794624,896,267264,573440,655362"
P9="7,49,98,17920,393728,794624,896,267264,573440"
P8="7,49,98,17920,393728,794624,896,267264"
P5="7,49,98,17920,393728"
run() { # run <tag> <prefix> <u> <sec>
  ABSEARCH_FORCE_U=$3 ABSEARCH_PREFIX="$2" node absearch_u.js 2 6 20 "$4" "../output/prefix_isolation/$1.json"
}
run replay_u21 "$P12" 21 60    # full replay sanity (expect found, 12 nodes)
for u in 13 25; do run "p10_u$u" "$P10" "$u" 40; done
for u in 13 25; do run "p9_u$u"  "$P9"  "$u" 40; done
for u in 13 25 29 33; do run "p8g_u$u" "$P8" "$u" 100; done
run p5_u21 "$P5" 21 60         # expect: re-finds the identical witness
for u in 13 25 29 33; do run "p5g_u$u" "$P5" "$u" 55; done
# summary: output/prefix_isolation.json (hand-curated from these runs; the
# timeout flags and node counts are machine values from the JSONs above)
