"""Assemble the n=33 entry of output/go_search2.json from the detached
parasat2 output file (%TEMP%/para33_sound.out: one JSON line per k=3..9)
plus the verified greedy size-10 witness (output/minimal33.json).

Requires all k=3..9 lines present with exhausted=true, found=false.
Sets s=10, s_exact=true when the witness verifies.  Updates README sha.
Run after the detached search finishes.
"""

import hashlib
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "output"
SRC = pathlib.Path(os.environ.get("TEMP", "")) / "para33_sound.out"


def main():
    lines = [json.loads(l) for l in SRC.read_text().splitlines() if l.strip()]
    by_k = {r["k"]: r for r in lines}
    assert sorted(by_k) == list(range(3, 10)), sorted(by_k)
    for k, r in by_k.items():
        assert r["exhausted"] and not r["found"], (k, r)
    minimal = json.load(open(OUT / "minimal33.json"))
    assert minimal["min_size_found"] == 10 and minimal["verified"]

    gp = OUT / "go_search2.json"
    d = json.load(open(gp))
    searches = {
        str(k): {"found": False, "exhausted": True, "nodes": by_k[k]["nodes"]}
        for k in range(3, 10)
    }
    searches["10"] = {
        "found": True,
        "exhausted": False,
        "nodes": None,
        "witness_t": minimal["witness_t"],
        "source": "randomized greedy (minmax_parabola.py), verified both predicates",
    }
    d["boards"]["n33"] = {
        "n": 33,
        "points": 67,
        "forbidden": 7810,
        "s": 10,
        "s_exact": True,
        "searches": searches,
        "erratum": "sound 128-bit-mask solver2 exhaustions (k<=9); earlier uint64-mask claims discarded",
    }
    with open(gp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(d, fh, indent=1, sort_keys=True)
        fh.write("\n")
    h = hashlib.sha256(gp.read_bytes()).hexdigest()
    readme = HERE / "README.md"
    t = readme.read_text(encoding="utf-8")
    t2 = re.sub(r"[0-9a-fA-F]{64}(?=  output/go_search2\.json)", h, t)
    readme.write_text(t2, encoding="utf-8")
    print("n33 record updated; go_search2 sha256 =", h)
    print("readme updated:", h in t2)


if __name__ == "__main__":
    main()
