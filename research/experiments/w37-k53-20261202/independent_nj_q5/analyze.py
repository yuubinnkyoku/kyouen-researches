"""Third stage: analysis of the sampled profiles.

Determines, from the data, exactly which moments M_t = sum_j C(j,t) n_j are
forced and which vary; records the coordinate ranges of the profile; and checks
that the profiles live on the predicted 2-dimensional affine lattice

    2 n_0 + 2 n_1 + 2 n_2 + n_3 = 650
    15 n_0 + 10 n_1 + 7 n_2 + 3 n_3 = 2535      (= sum C(j,2) n_j)

Reads nj_profiles.json, writes analysis.json and prints a table.
"""
import json
import os
from collections import Counter, defaultdict
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 5
NON = 650


def moments(nj):
    return {t: sum(comb(j, t) * nj[j] for j in range(len(nj))) for t in range(0, len(nj))}


def main():
    with open(os.path.join(HERE, "nj_profiles.json"), encoding="utf-8") as f:
        data = json.load(f)

    out = {}
    for m in (2, 3, 4):
        recs = [s for s in data["samples"] if s["m"] == m and s["nj"] is not None]
        profs = [tuple(s["nj"]) for s in recs]
        mom = defaultdict(list)
        for nj in profs:
            for t, v in moments(list(nj)).items():
                mom[t].append(v)
        forced = {t: (len(set(v)) == 1, sorted(set(v))) for t, v in mom.items()}
        # coordinate ranges over DISTINCT profiles
        uniq = sorted(set(profs))
        rng_ = {}
        for j in range(2 * m + 1):
            vals = [p[j] for p in uniq]
            rng_[f"n_{j}"] = dict(min=min(vals), max=max(vals))
        out[f"m={m}"] = dict(
            samples=len(recs), distinct_profiles=len(uniq),
            moments_forced={f"M{t}": forced[t][0] for t in sorted(forced)},
            moments_values={f"M{t}": forced[t][1] for t in sorted(forced)},
            coordinate_range=rng_,
            profiles=[list(p) for p in uniq],
        )
        print(f"=== m={m}: {len(recs)} samples, {len(uniq)} distinct profiles")
        for t in sorted(forced):
            print(f"   M_{t} = sum C(j,{t}) n_j : "
                  f"{'FORCED' if forced[t][0] else 'VARIES'} {forced[t][1][:6]}"
                  f"{' ...' if len(forced[t][1]) > 6 else ''}")
        print("   coordinate range over distinct profiles:")
        for j in range(2 * m + 1):
            print(f"      n_{j}: {rng_[f'n_{j}']['min']} .. {rng_[f'n_{j}']['max']}")

    # lattice check for m = 3
    ok1 = ok2 = 0
    for nj in {tuple(s["nj"]) for s in data["samples"] if s["m"] == 3 and s["nj"]}:
        if 2 * nj[0] + 2 * nj[1] + 2 * nj[2] + nj[3] == 650:
            ok1 += 1
        if 15 * nj[0] + 10 * nj[1] + 7 * nj[2] + 3 * nj[3] == 2535:
            ok2 += 1
    n3 = len({tuple(s["nj"]) for s in data["samples"] if s["m"] == 3 and s["nj"]})
    out["m3_lattice"] = dict(profiles=n3, sum_constraint=ok1, pair_constraint=ok2)
    print(f"[lattice m=3] {ok1}/{n3} satisfy the sum constraint, "
          f"{ok2}/{n3} the pair-moment constraint")

    with open(os.path.join(HERE, "analysis.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("written analysis.json")


if __name__ == "__main__":
    main()
