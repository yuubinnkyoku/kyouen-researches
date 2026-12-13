"""Assemble a board entry in output/go_search2.json from a parasat2 sound
output file (one JSON line per k) plus a verified greedy witness file.

Usage: python update_record.py <n> <sound_out_path> <minimal_json_path>
Requires: every k=3..9 line present with exhausted=true, found=false;
witness file has min_size_found == 10 and verified=true.
Sets s=10, s_exact=true.  Updates README sha256 for go_search2.json.
"""

import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "output"


def main():
    n = int(sys.argv[1])
    sound_path = pathlib.Path(sys.argv[2])
    minimal_path = pathlib.Path(sys.argv[3])
    lines = [json.loads(l) for l in sound_path.read_text().splitlines() if l.strip()]
    by_k = {r["k"]: r for r in lines}
    assert sorted(by_k) == list(range(3, 10)), sorted(by_k)
    for k, r in by_k.items():
        assert r["exhausted"] and not r["found"], (k, r)
    minimal = json.load(open(minimal_path))
    assert minimal["min_size_found"] == 10 and minimal["verified"], minimal

    gp = OUT / "go_search2.json"
    d = json.load(open(gp))
    inst = json.load(open(HERE / "solver" / f"instance_n{n}.json"))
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
    d["boards"][f"n{n}"] = {
        "n": n,
        "points": len(inst["points"]),
        "forbidden": len(inst["quads"]),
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
    print(f"n{n} record updated; go_search2 sha256 =", h)


if __name__ == "__main__":
    main()
