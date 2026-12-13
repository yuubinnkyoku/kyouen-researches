#!/usr/bin/env python3
# verdict_xcheck.py — third-method cross-check of the congruence scanner
# against the PUBLISHED pin (b1moment.mjs, main@06130da0, unmodified) on the
# virgin window k = 10001..12000 (never scanned by any prior session).
#
# The pin iterates S in [-Smax, Smax] per board (O(k) per board); the
# congruence scanner solves 2A*S^2 = -N (mod D) directly. Exact per-board
# verdict agreement on a virgin window is the strongest available check that
# the two formulations compute the same predicate.
#
# The two RAW input files (pin log ~130KB, scanner JSONL ~189KB) are NOT
# archived in this kit; both regenerate deterministically from published
# scripts (see README §9) and their sha256 digests are recorded there and in
# the kit MANIFEST. This script prints a compact per-k comparison table
# (the archived evidence) plus a summary line.
#
# Inputs (paths relative to this kit):
#   ../output/pin_b1moment_10001_12000.log  — pin run log (regenerate: see §9)
#   ../output/my_10001_12000.jsonl          — congruence scanner, mode=all
# Usage: python3 verdict_xcheck.py [--quiet]   (--quiet: summary only)
import json, os, sys

quiet = "--quiet" in sys.argv
here = os.path.dirname(os.path.abspath(__file__))
pin_log = os.path.join(here, "..", "output", "pin_b1moment_10001_12000.log")
my_log = os.path.join(here, "..", "output", "my_10001_12000.jsonl")

pin = {}
for line in open(pin_log):
    line = line.strip()
    if line.startswith("#") or not line.startswith("k="):
        continue
    k = int(line.split(" ")[0][2:].rstrip(":"))
    if "MOMENT-KILL" in line:
        pin[k] = "kill"
    elif "survives moment" in line:
        pin[k] = "survive"

mine = {}
for line in open(my_log):
    r = json.loads(line)
    mine[r["k"]] = r["verdict"]

assert set(pin) == set(mine), "key set mismatch!"
bad = 0
for k in sorted(pin):
    ok = pin[k] == mine[k]
    if not ok:
        bad += 1
    if not quiet:
        print(f"k={k} pin={pin[k]} scan={mine[k]} {'OK' if ok else 'MISMATCH'}")
print(f"pin boards: {len(pin)}, congruence boards: {len(mine)}, "
      f"disagreements: {bad}")
print("VERDICTS MATCH EXACTLY" if bad == 0 else f"DISAGREE at {bad} boards")
sys.exit(0 if bad == 0 else 1)
