#!/usr/bin/env python3
# b1win_dump.py — per-k JSONL dump of the published b1sweep.py scan()
# (byte-format-compatible with b1big_scan.mjs range mode, for cross-lineage
# file comparison). k % 4 == 1 rows are emitted as verdict "skip".
# Usage: python3 b1win_dump.py KLO KHI OUTJSONL
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b1sweep import scan

def main():
    klo, khi, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    lines = []
    for k in range(klo, khi + 1):
        if k % 4 == 1:
            lines.append(json.dumps({"k": k, "verdict": "skip"}, separators=(",", ":")))
            continue
        v, info = scan(k)
        if v == "SURVIVE":
            surv = [{"S": str(S), "Q": str(Q)} for (S, Q) in sorted(info)]
            lines.append(json.dumps({"k": k, "verdict": "survive", "survivors": surv},
                                   separators=(",", ":")))
        else:
            lines.append(json.dumps({"k": k, "verdict": "kill", "why": info},
                                    separators=(",", ":")))
    with open(out, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"wrote {len(lines)} rows for k={klo}..{khi}")

if __name__ == "__main__":
    main()
