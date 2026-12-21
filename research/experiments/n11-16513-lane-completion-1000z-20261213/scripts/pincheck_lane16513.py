#!/usr/bin/env python3
"""pincheck_lane16513.py -- automated publish-obligation pin checks for the
class-16513 lane (probe worklist rows 651..703).

Automates the two pin obligations the lane README lists as manual
publish evidence:

  (1) r668 MUST reproduce r1136's pins (205th SHV rederivation, itself
      mirroring the 173rd kit): gate result=1 @5,638,052 nodes @15M;
      third result=1 @6,602,327 pair-identical. r703 MUST reproduce
      r1137's pins: gate result=1 @3,306,094 @15M; third result=1
      @3,804,765 pair-identical. (Pin values independently re-verified
      against the published 205th SHV rederivation-data.json at
      2026-12-07 ~19:5xZ by the 213th-nominal session; keys also
      match the lane facts file.)

  (2) Every resolved third pair MUST reproduce the 131st premeasure
      pin (verdict AND nodes at the pinned cap) from
      input/third-pins-131st-premeasure.csv (sha-verified byte-exact
      against the published 131st kit results CSV, 54/54 lines).
      indet30m rows (660/695) must record third INDET at 30M.

Reads only the lane's own output/ raws (.done markers and third.A
files) plus the two pinned input files. Rows not yet measured are
reported PENDING (not BAD): the lane assembles mid-progress by
design. Exit 0 iff no BAD.
"""
import os, sys

LANE = "/home/user/knowledge/kyouen-research/_n11-209th-class16513-lane"
OUT = os.path.join(LANE, "output")
PINS = os.path.join(LANE, "input", "third-pins-131st-premeasure.csv")
ROWS = list(range(651, 704))

# 205th SHV rederivation pins (class-34263 lane rows), verified 2026-12-07
GATE_PINS = {
    668: {"gate": (1, 5638052, 15000000), "third": (1, 6602327, 15000000)},
    703: {"gate": (1, 3306094, 15000000), "third": (1, 3804765, 15000000)},
}

def read_done(row):
    """Return (gate_result, gate_nodes, gate_cap) or None."""
    p = os.path.join(OUT, f"r{row}.done")
    if not os.path.exists(p):
        return None
    with open(p) as f:
        parts = f.read().split()
    # format: result nodes cap [indef]
    if len(parts) < 3:
        return None
    return int(parts[0]), int(parts[1]), int(parts[2]), parts[3] if len(parts) > 3 else ""

def read_third_done(row):
    p = os.path.join(OUT, f"r{row}.third.done")
    if not os.path.exists(p):
        return None
    with open(p) as f:
        parts = f.read().split()
    if len(parts) < 3:
        return None
    return int(parts[0]), int(parts[1]), int(parts[2]), parts[3] if len(parts) > 3 else ""

def load_pins():
    pins = {}
    with open(PINS) as f:
        header = f.readline()
        for line in f:
            parts = line.strip().split(",")
            if len(parts) != 9:
                continue
            row = int(parts[0])
            pins[row] = {
                "key": parts[1], "legal": int(parts[2]), "cap": int(parts[3]),
                "verdict": int(parts[4]), "nodes": int(parts[5]),
                "ttHits": int(parts[6]), "ttOverwrites": int(parts[7]),
                "pair": parts[8],
            }
    return pins

def main():
    pins = load_pins()
    bad, pending, checked = [], [], 0
    for row in ROWS:
        g = read_done(row)
        t = read_third_done(row)
        if g is None or t is None:
            pending.append(row)
            continue
        checked += 1
        # (1) gate pins for r668 / r703
        if row in GATE_PINS:
            gp = GATE_PINS[row]
            if (g[0], g[1], g[2]) != gp["gate"]:
                bad.append(f"r{row}: gate pin MISMATCH got {g[:3]} want {gp['gate']}")
            else:
                print(f"r{row}: gate pin PASS {g[:3]}")
            if (t[0], t[1], t[2]) != gp["third"]:
                bad.append(f"r{row}: third pin MISMATCH got {t[:3]} want {gp['third']}")
            else:
                print(f"r{row}: third pin PASS {t[:3]}")
        # (2) 131st third pin-diff
        pin = pins.get(row)
        if pin is None:
            bad.append(f"r{row}: no 131st pin row (input file incomplete?)")
            continue
        if pin["pair"] == "indet30m":
            # expected third INDET at 30M cap
            if not (t[0] == 0 and t[2] == 30000000 and t[3] == "indef"):
                bad.append(f"r{row}: expected third indef-30m, got {t}")
            else:
                print(f"r{row}: 131st indet30m reproduced (third indef @30M)")
        else:
            if (t[0], t[1], t[2]) != (pin["verdict"], pin["nodes"], pin["cap"]):
                bad.append(f"r{row}: 131st third pin DIFF got ({t[0]},{t[1]},{t[2]}) want ({pin['verdict']},{pin['nodes']},{pin['cap']})")
            elif t[3] != "pair-identical":
                bad.append(f"r{row}: third pair not identical: {t[3]}")
            else:
                print(f"r{row}: 131st third pin PASS v={t[0]} nodes={t[1]} cap={t[2]}")
    print(f"\nchecked={checked} pending={len(pending)} BAD={len(bad)}")
    if pending:
        print(f"pending_rows={pending}")
    for b in bad:
        print("BAD: " + b)
    return 0 if not bad else 1

if __name__ == "__main__":
    sys.exit(main())
