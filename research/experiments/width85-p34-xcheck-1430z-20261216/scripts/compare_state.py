#!/usr/bin/env python3
"""compare_state.py — width85 xcheck (1430z): compare a fresh re-run state with the
published state_w85_L18.json, excluding only elapsedMs (machine timing).

Usage: python3 compare_state.py <published.json> <rerun.json>
Exit 0 iff byte-identical after removing the elapsedMs key from both.
Also prints verdict-critical fields for the record.
"""
import json, sys

def main():
    pub_path, rerun_path = sys.argv[1], sys.argv[2]
    pub = json.load(open(pub_path))
    rer = json.load(open(rerun_path))
    checks, bad = [], []

    def chk(name, ok, detail=""):
        checks.append(f"{'PASS' if ok else 'BAD'} {name} {detail}")
        if not ok:
            bad.append(name)

    # byte-identity modulo elapsedMs
    pub_ne = {k: v for k, v in pub.items() if k != "elapsedMs"}
    rer_ne = {k: v for k, v in rer.items() if k != "elapsedMs"}
    chk("BYTE-IDENTICAL-modulo-elapsedMs", json.dumps(pub_ne, sort_keys=True) == json.dumps(rer_ne, sort_keys=True))
    # verdict-critical fields
    for f in ("w", "L", "done", "from", "totalNodes", "survivors", "leaves", "capEscalations"):
        chk(f"field-{f}", pub.get(f) == rer.get(f), f"pub={pub.get(f)} rerun={rer.get(f)}")
    chk("chunks-length", len(pub["chunks"]) == len(rer["chunks"]), f"pub={len(pub['chunks'])} rerun={len(rer['chunks'])}")
    n = min(len(pub["chunks"]), len(rer["chunks"]))
    mism = [i for i in range(n) if pub["chunks"][i] != rer["chunks"][i]]
    chk("chunks-array-identical", not mism and len(pub["chunks"]) == len(rer["chunks"]), f"first-mismatch={mism[0] if mism else 'none'}")
    print("\n".join(checks))
    print(f"SUMMARY: PASS={len(checks)-len(bad)} BAD={len(bad)}")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
