#!/usr/bin/env python3
"""Build output/fresh-live-winrows-data.json from the live/ raw outputs of the
202nd-host fresh re-measurement (k18cal + WIN rows 1292/1321/1332 + r1331 pp1).
Records carry the exact file text and its sha256; the SHV driver re-checks both
and compares node-exact against the 198th-kit transcripts."""
import hashlib
import json
import os

K = "/home/user/knowledge/kyouen-research/_n11-202nd-8956shv"
L = os.path.join(K, "live")
OUT = os.path.join(K, "kit", "output", "fresh-live-winrows-data.json")


def rec(path):
    with open(path, "r") as f:
        t = f.read()
    return {"text": t, "sha256": hashlib.sha256(t.encode()).hexdigest()}


def main():
    data = {
        "pins": {
            "host_bin_sha256": "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb",
            "third_impl_sha256": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
            "gate_protocol": "fresh-cold passes @15M: host_bin --n=11 --memo=22 --only=5 --exact-order=count --exact-replay=<row csv> --exact-replay-budget=15000000",
            "third_protocol": "node third_impl.js --lo=<lo> --hi=<hi> --stones=5 --legal=<legal> --row=<row> --cap=15000000 (A/B pair)",
        },
        "meta": {
            "host": "203rd-host session (long-term lane), 2026-12-07",
            "nice": 19,
            "note": "fresh independent re-measurement on a third host; k18 calibration, the three WIN rows of the 198th kit, and the r1331 pp1 restoration cross-check. Verdicts NOT consumed; all rows remain adoption-pending scratch.",
        },
        "k18cal": {
            "pp1": rec(os.path.join(L, "k18cal.pp1.out")),
            "pp2": rec(os.path.join(L, "k18cal.pp2.out")),
            "third": rec(os.path.join(L, "k18cal.third.txt")),
        },
        "rows": {},
        "r1331_pp1": rec(os.path.join(L, "r1331.pp1.out")),
    }
    for r in (1292, 1321, 1332):
        data["rows"][str(r)] = {
            **{f"pp{i}": rec(os.path.join(L, f"r{r}.pp{i}.out")) for i in (1, 2, 3, 4)},
            "third_A": rec(os.path.join(L, f"r{r}.third.A")),
            "third_B": rec(os.path.join(L, f"r{r}.third.B")),
        }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
        f.write("\n")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()

