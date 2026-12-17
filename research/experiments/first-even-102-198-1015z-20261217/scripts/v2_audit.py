#!/usr/bin/env python3
"""v2 audit: witness-M 2-adic valuation across ALL published first-table rows
(q0=1..100, K2554/K2557 tables) + the new even band Q=102..198 (results.json).

Findings (see K2575 addendum):
  - odd q0:        all recorded witnesses odd  (41/41)
  - q0 = 4k:       all recorded witnesses odd  (21/21)
  - q0 = 4k+2:     witness v2 = 1              (13/14 published + 25/25 new;
                   the single exception q0=30 has an ODD witness M=811801,
                   confirmed genuine by complete winner enumeration at s=60:
                   all 9 winning circles have M=811801 = 901^2 = 17^2*53^2,
                   a square-M axis-symmetric (type c/d) class)
Usage: v2_audit.py first-table-1-80.json first-table-81-100.json results.json
"""
import json
import sys


def v2(n):
    v = 0
    while n % 2 == 0:
        v += 1
        n //= 2
    return v


def main():
    t1 = json.load(open(sys.argv[1]))
    t2 = json.load(open(sys.argv[2]))
    rows = t1["rows"] + t2["rows"]
    new = json.load(open(sys.argv[3]))

    audit = {"oddDenom": [], "denom2mod4": [], "denom0mod4": []}
    for r in rows:
        q0 = r["q0"]
        wm = r["witnessM"]
        if not wm:
            continue
        rec = {"q0": q0, "first": r["first"], "v2": [v2(m) for m in wm],
               "witnessM": wm}
        if q0 % 2 == 1:
            audit["oddDenom"].append(rec)
        elif q0 % 4 == 2:
            audit["denom2mod4"].append(rec)
        else:
            audit["denom0mod4"].append(rec)

    newband = [{"Q": r["Q"], "v2": v2(r["M"]), "winM": r["M"]} for r in new]

    s = {
        "oddDenom": {
            "n": len(audit["oddDenom"]),
            "allOdd": all(all(v == 0 for v in x["v2"]) for x in audit["oddDenom"]),
        },
        "denom0mod4": {
            "n": len(audit["denom0mod4"]),
            "allOdd": all(all(v == 0 for v in x["v2"]) for x in audit["denom0mod4"]),
            "rows": audit["denom0mod4"],
        },
        "denom2mod4": {
            "n": len(audit["denom2mod4"]),
            "v1": [x for x in audit["denom2mod4"] if all(v == 1 for v in x["v2"])],
            "exceptions": [x for x in audit["denom2mod4"]
                           if not all(v == 1 for v in x["v2"])],
        },
        "newBand102_198": {
            "n": len(newband),
            "allV2eq1": all(x["v2"] == 1 for x in newband),
            "rows": newband,
        },
        "q30Exception": {
            "q0": 30,
            "witnessM": 811801,
            "factorization": "901^2 = 17^2 * 53^2",
            "confirmedGenuine": "complete winner enumeration at s=60 (outputs/q30-s60.json): all 9 winning circles have M=811801 (odd); no even-M circle achieves span <= 60 for q0=30",
            "symmetry": "all 9 winners are type c/d axis-symmetric (centers on x=0 / y=0; e.g. g=(0,901) -> center (0, 901/30))",
        },
    }
    json.dump(s, open("v2-audit.json", "w"), indent=1, sort_keys=True)
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "rows"}
                     for k, v in s.items()}, indent=1))


if __name__ == "__main__":
    main()
