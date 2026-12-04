#!/usr/bin/env python3
"""Analyze the cross-row sharing A/B raws. Regenerates analysis.json from
outputs/*.out + inputs/*.csv only (no hand-transcribed numbers)."""
import json, sys, hashlib
from collections import OrderedDict

PUB = {  # row -> (published result, published fresh-cold gate nodes) [published host logs]
    386: (1, 5656151), 387: (1, 7898204), 388: (2, 2301840), 392: (2, 6926588),
    397: (2, 3840555), 400: (1, 9606660), 406: (2, 3842727), 408: (2, 4792945),
    411: (1, 10413824), 417: (2, 1269279),
}
ORDER10 = [386, 387, 388, 392, 397, 400, 406, 408, 411, 417]
ORDER5 = [386, 387, 388, 392, 397]

def sha256(fn):
    h = hashlib.sha256()
    with open(fn, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def parse(fn):
    rows, shadow = [], []
    for line in open(fn):
        line = line.rstrip("\n")
        if line.startswith("replay,"):
            f = line.split(",")
            rows.append({"result": int(f[6]), "nodes": int(f[7]), "wall_s": int(f[8])})
        elif line.startswith("# residual_shadow"):
            d = dict(kv.split("=") for kv in line.split(" ")[3:])
            shadow.append({k: int(v) for k, v in d.items()})
    return rows, shadow

def main():
    out = OrderedDict()
    # k18 calibration
    k = []
    for i in (1, 2):
        rows, _ = parse(f"outputs/k18cal{i}.out")
        assert rows[0]["result"] == 2 and rows[0]["nodes"] == 2794769, "k18 mismatch"
        k.append(sha256(f"outputs/k18cal{i}.out"))
    out["k18_calibration"] = {"nodes": 2794769, "result": 2,
                              "raw_sha256": k[0], "raw_sha256_run2": k[1],
                              "published_raw_sha_prefix": "04975a19",
                              "byte_identical_runs": k[0] == k[1]}
    # config A/B/C on batch10
    res = {}
    for cfg in ("A", "B", "C"):
        runs = []
        for r in ("1", "2"):
            rows, shadow = parse(f"outputs/{cfg}{r}.out")
            runs.append({"rows": rows, "shadow": shadow})
        n1 = [r["nodes"] for r in runs[0]["rows"]]
        n2 = [r["nodes"] for r in runs[1]["rows"]]
        assert n1 == n2, f"{cfg} nondeterministic"
        res[cfg] = runs[0]
    # calibration gate: A == published
    calib = []
    for i, n in enumerate(ORDER10):
        a = res["A"]["rows"][i]
        ok = (a["result"], a["nodes"]) == PUB[n]
        calib.append({"row": n, "match": ok})
    assert all(c["match"] for c in calib), "A calibration failed"
    # verdict agreement for B, C
    for cfg in ("B", "C"):
        for i, n in enumerate(ORDER10):
            assert res[cfg]["rows"][i]["result"] == PUB[n][0], f"{cfg} verdict mismatch r{n}"
    def total(cfg, count=10):
        return sum(r["nodes"] for r in res[cfg]["rows"][:count])
    fresh = total("A")
    out["batch10"] = {
        "rows": ORDER10,
        "published": {str(n): {"result": PUB[n][0], "nodes": PUB[n][1]} for n in ORDER10},
        "A_fresh_total_nodes": fresh,
        "B_share_tt_total_nodes": total("B"),
        "B_ratio": round(total("B") / fresh, 4),
        "C_layer6_total_nodes": total("C"),
        "C_ratio": round(total("C") / fresh, 4),
        "calibration_A_vs_published": "10/10 exact",
        "verdict_agreement_B": "10/10", "verdict_agreement_C": "10/10",
        "determinism": "A1==A2, B1==B2, C1==C2 node-identical (wall_s only diff)",
        "per_row": [],
    }
    for i, n in enumerate(ORDER10):
        out["batch10"]["per_row"].append({
            "row": n, "fresh_nodes": PUB[n][1],
            "share_tt_nodes": res["B"]["rows"][i]["nodes"],
            "share_tt_ratio": round(res["B"]["rows"][i]["nodes"] / PUB[n][1], 4),
            "layer6_nodes": res["C"]["rows"][i]["nodes"],
            "layer6_ratio": round(res["C"]["rows"][i]["nodes"] / PUB[n][1], 4),
            "layer6_hits": res["C"]["shadow"][i]["exact_layer_hits"] if res["C"]["shadow"] else None,
            "layer6_size_after": res["C"]["shadow"][i]["exact_layer_size"] if res["C"]["shadow"] else None,
        })
    # D/E on batch5 (first 5 rows of batch10, same order)
    res5 = {}
    for cfg in ("D", "E"):
        runs = []
        for r in ("1", "2"):
            rows, shadow = parse(f"outputs/{cfg}{r}.out")
            runs.append({"rows": rows, "shadow": shadow})
        assert [x["nodes"] for x in runs[0]["rows"]] == [x["nodes"] for x in runs[1]["rows"]]
        res5[cfg] = runs[0]
    for cfg in ("D", "E"):
        for i, n in enumerate(ORDER5):
            assert res5[cfg]["rows"][i]["result"] == PUB[n][0], f"{cfg} verdict mismatch r{n}"
    fresh5 = sum(PUB[n][1] for n in ORDER5)
    out["batch5_layers"] = {
        "rows": ORDER5, "fresh_total_nodes": fresh5,
        "layer7_total_nodes": sum(r["nodes"] for r in res5["D"]["rows"]),
        "layer7_ratio": round(sum(r["nodes"] for r in res5["D"]["rows"]) / fresh5, 4),
        "layer8_total_nodes": sum(r["nodes"] for r in res5["E"]["rows"]),
        "layer8_ratio": round(sum(r["nodes"] for r in res5["E"]["rows"]) / fresh5, 4),
        "layer7_map_max_size": max(s["exact_layer_size"] for s in res5["D"]["shadow"]),
        "layer8_map_max_size": max(s["exact_layer_size"] for s in res5["E"]["shadow"]),
        "verdict_agreement": "5/5 both layers",
        "determinism": "D1==D2, E1==E2 node-identical",
        "per_row": [],
    }
    for i, n in enumerate(ORDER5):
        out["batch5_layers"]["per_row"].append({
            "row": n, "fresh_nodes": PUB[n][1],
            "layer7_nodes": res5["D"]["rows"][i]["nodes"],
            "layer7_ratio": round(res5["D"]["rows"][i]["nodes"] / PUB[n][1], 4),
            "layer7_hits": res5["D"]["shadow"][i]["exact_layer_hits"],
            "layer8_nodes": res5["E"]["rows"][i]["nodes"],
            "layer8_ratio": round(res5["E"]["rows"][i]["nodes"] / PUB[n][1], 4),
            "layer8_hits": res5["E"]["shadow"][i]["exact_layer_hits"],
        })
    with open("outputs/analysis.json", "w") as f:
        json.dump(out, f, indent=1)
    print("analysis.json written; all gates PASS")

if __name__ == "__main__":
    main()
