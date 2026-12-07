"""Deterministic driver for the maximum-cap census of W(3,q).

Everything printed here is either an exhaustive enumeration (complete=true) or
a count of a witness family.  Output is written byte-stable: sorted keys,
LF line endings, no timestamps.

Run: python run_all.py
"""
import itertools
import json
import os
import struct
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "enum_max.exe")
OUT = os.path.join(HERE, "output")

# (q, K, mu or None) -- K = mu(q) enumerates the maximum caps; K = mu+1 must
# return 0 and is an independent upper-bound proof of mu(q).
CASES = [(2, 5), (3, 7), (5, 18), (2, 6), (3, 8), (5, 19), (3, 4)]
PINNED = [(2, 5), (3, 7), (5, 18)]


def run(args):
    r = subprocess.run([ENGINE] + args, capture_output=True, text=True, cwd=HERE)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return json.loads(r.stdout.strip().splitlines()[-1])


def cap_file(q, K):
    path = os.path.join(HERE, f"caps{K}_q{q}.bin")
    if not os.path.exists(path):
        run(["--q", str(q), "--k", str(K), "--out", path])
    return path


def load_caps(q, K):
    path = cap_file(q, K)
    blob = open(path, "rb").read()
    words = {2: 1, 3: 1, 5: 3}[q]
    step = words * 8
    caps = []
    for off in range(0, len(blob) - step + 1, step):
        if words == 1:
            caps.append(struct.unpack_from("<Q", blob, off)[0])
        else:
            w = struct.unpack_from("<3Q", blob, off)
            caps.append(w[0] | (w[1] << 64) | (w[2] << 128))
    return caps


def main():
    os.makedirs(OUT, exist_ok=True)
    res = {"cases": {}, "pinned": {}, "intersection_q3": {}, "packing": {}}
    for q, K in CASES:
        res["cases"][f"q{q}_K{K}"] = run(["--q", str(q), "--k", str(K)])
    for q, K in PINNED:
        res["pinned"][f"q{q}_K{K}"] = run(["--q", str(q), "--k", str(K), "--pin0"])
    total = {(q, K): res["cases"][f"q{q}_K{K}"]["found"] for q, K in PINNED}
    # consistency: through a fixed point the count must be N*K/v
    for q, K in PINNED:
        v = {2: 15, 3: 40, 5: 156}[q]
        per = res["pinned"][f"q{q}_K{K}"]["found"]
        res["pinned"][f"q{q}_K{K}"]["predicted_from_total"] = total[(q, K)] * K // v
        res["pinned"][f"q{q}_K{K}"]["agrees"] = per == total[(q, K)] * K // v

    # q=3: full intersection spectrum of the 2880 maximum caps
    caps = load_caps(3, 7)
    inter = {}
    for a, b in itertools.combinations(caps, 2):
        k = bin(a & b).count("1")
        inter[k] = inter.get(k, 0) + 1
    res["intersection_q3"] = {
        "caps": len(caps),
        "pairs": len(caps) * (len(caps) - 1) // 2,
        "spectrum": {str(k): inter[k] for k in sorted(inter)},
        "sum_check": sum(inter.values()),
    }

    # packing numbers (witness families, deterministic seeds)
    import random

    def best_disjoint(q, K, restarts, seed, miss_limit=1000):
        """Largest pairwise-disjoint family of maximum caps found; a witness
        family, so the value is a lower bound for the packing number."""
        caps = load_caps(q, K)
        rng = random.Random(seed)
        best = 0
        for _ in range(restarts):
            used = 0
            fam = 0
            miss = 0
            while miss < miss_limit:
                c = rng.choice(caps)
                if c & used:
                    miss += 1
                    continue
                fam += 1
                used |= c
            best = max(best, fam)
        return best

    res["packing"] = {
        "q2_K5": best_disjoint(2, 5, 2000, 20261208),
        "q3_K7": best_disjoint(3, 7, 2000, 20261208),
        "q5_K18": best_disjoint(5, 18, 8000, 20261208, 4000),
        "upper_bounds": {"q2": 15 // 5, "q3": 40 // 7, "q5": 156 // 18},
    }

    path = os.path.join(OUT, "census.json")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=2, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    print(json.dumps(res, indent=2, sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
