"""Independent verification of the k=9 (d=1094) SAT witness.

Reads the witness point set from the w65 repro receipt, checks it against the
full W64 forbidden-quadruple list (edges_2207.txt, sha256 pinned), the class
(1,1,3), size 1102, and the forced complete pair d=1094.  No solver or encoder
code is imported.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
EDGES = REPO / "research/experiments/w64-c4-encoding-independence-omp-20261213/edges_2207.txt"
RECEIPT = (REPO / "research/experiments/w65-c4-unknown-1m-repro-omp-20261214"
           / "output/kissat/d1094/receipt_budget1000000.json")
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
P, H, SIZE, K, D = 2207, 1103, 1102, 9, 1094


def main() -> int:
    raw_edges = EDGES.read_bytes()
    assert hashlib.sha256(raw_edges).hexdigest() == EDGES_SHA
    edges = [tuple(map(int, line.split()))
             for line in raw_edges.decode("ascii").splitlines()]
    rec = json.loads(RECEIPT.read_text(encoding="utf-8"))
    assert rec["k"] == K and rec["d"] == D and rec["status"] == "SAT"
    pts = sorted(set(rec["points"]))
    S = set(pts)
    both = [i for i in range(1, H + 1) if i in S and (P - i) in S]
    neither = [i for i in range(1, H + 1) if i not in S and (P - i) not in S]
    bad = [q for q in edges if set(q) <= S]
    out = {
        "source_receipt": str(RECEIPT.relative_to(REPO)),
        "edges": len(edges),
        "edges_sha256": EDGES_SHA,
        "k": K, "d": D,
        "witness_size": len(S),
        "contains_0": 0 in S,
        "complete_pairs": both,
        "empty_pairs": neither,
        "contains_d_and_p_minus_d": (D in S and (P - D) in S),
        "forbidden_quadruples_contained": len(bad),
        "verdict": ("WITNESS_VERIFIED" if (len(S) == SIZE and 0 in S
                    and both == [D] and len(neither) == 3 and not bad)
                    else "WITNESS_FAILED"),
    }
    (HERE / "output").mkdir(exist_ok=True)
    dst = HERE / "output/witness_d1094_verify.json"
    dst.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))
    return 0 if out["verdict"] == "WITNESS_VERIFIED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
