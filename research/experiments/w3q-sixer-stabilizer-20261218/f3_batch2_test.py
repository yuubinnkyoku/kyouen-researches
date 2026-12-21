"""Second independent F_3 bucket sample (N=680) + combined N=1354 test of the Das formula.

The first F_3 census (N=674) still deviated from the exact prediction (K2910: p_tv .0097).
A second sample doubles the q=3 data.  We check homogeneity between the two batches and
compare the combined data with size-proportional and with the exact prediction.

Writes output/f3_batch2_test.json.
"""
import json
import os
import random
from collections import defaultdict

import das_exact_prediction as D

HERE = os.path.dirname(os.path.abspath(__file__))


def homogeneity(a, b):
    oa = {(x["t1"], x["t2"]): x["observed"] for x in a["buckets"]}
    ob = {(x["t1"], x["t2"]): x["observed"] for x in b["buckets"]}
    Na, Nb = a["smooth"], b["smooth"]
    N = Na + Nb
    ks = sorted(set(oa) | set(ob))
    chi = 0.0
    for k in ks:
        o = oa.get(k, 0) + ob.get(k, 0)
        if o > 0:
            ea, eb = Na * o / N, Nb * o / N
            chi += (oa.get(k, 0) - ea) ** 2 / ea + (ob.get(k, 0) - eb) ** 2 / eb
    return {"chi2": round(chi, 2), "df": len(ks) - 1, "Na": Na, "Nb": Nb, "N": N}


def main():
    a = json.load(open(os.path.join(HERE, "output", "census_f3.json")))
    b = json.load(open(os.path.join(HERE, "output", "census_f3b.json")))
    h = homogeneity(a, b)
    print("F3 batches: Na=%d Nb=%d N=%d homogeneity chi2 %.2f df %d"
          % (h["Na"], h["Nb"], h["N"], h["chi2"], h["df"]))

    oa = {(x["t1"], x["t2"]): x["observed"] for x in a["buckets"]}
    ob = {(x["t1"], x["t2"]): x["observed"] for x in b["buckets"]}
    N = h["N"]

    rows = D.parse_table()
    matched, unmatched = D.match(rows)
    tab = D.census_f3.class_prefix_table()
    ks = list(tab.keys())                      # all 19 buckets (the 4 t2=7 ones have obs 0)
    obs = {k: oa.get(k, 0) + ob.get(k, 0) for k in ks}

    prob_exact = {}
    prob_prop = {}
    for k in ks:
        pe = pp = 0.0
        for m in tab[k]:
            key = (m["order"], tuple(m["cycle_type"]), m["trace"])
            pe += D.prob_exact(key, 3, matched[key])[0]
            pp += matched[key]["size"] / D.TOTAL
        prob_exact[k] = pe
        prob_prop[k] = pp

    se = D.mc_p(obs, prob_exact, N, nsim=4000, seed=777)
    sp = D.mc_p(obs, prob_prop, N, nsim=4000, seed=777)
    print("combined q3 N=%d: exact TV %.4f chi2 %.1f p_tv %.4f p_chi2 %.4f | prop TV %.4f p_tv %.4f"
          % (N, se["tv"], se["chi2"], se["p_tv"], se["p_chi2"], sp["tv"], sp["p_tv"]))
    oa19 = {k: oa.get(k, 0) for k in ks}
    ob19 = {k: ob.get(k, 0) for k in ks}
    sa_e = D.mc_p(oa19, prob_exact, h["Na"], nsim=3000, seed=777)
    sb_e = D.mc_p(ob19, prob_exact, h["Nb"], nsim=3000, seed=777)
    print("batch1 exact: TV %.4f chi2 %.1f p_tv %.3f p_chi2 %.3f"
          % (sa_e["tv"], sa_e["chi2"], sa_e["p_tv"], sa_e["p_chi2"]))
    print("batch2 exact: TV %.4f chi2 %.1f p_tv %.3f p_chi2 %.3f"
          % (sb_e["tv"], sb_e["chi2"], sb_e["p_tv"], sb_e["p_chi2"]))

    # per-bucket exact residuals
    resid = {}
    for k in ks:
        e = N * prob_exact[k]
        o = obs[k]
        z = (o - e) / (e ** 0.5) if e > 0 else 0
        resid["%d,%d" % k] = {"obs": o, "exp": round(e, 1), "z": round(z, 2)}

    out = {"batch2": {"tried": b["tried"], "smooth": b["smooth"],
                      "buckets_seen": b["buckets_seen"],
                      "classes_in_seen_buckets": b["classes_in_seen_buckets"]},
           "homogeneity": h, "N": N,
           "exact": se, "proportional": sp,
           "batch1_exact": sa_e, "batch2_exact": sb_e,
           "residuals": resid,
           "obs": {"%d,%d" % k: v for k, v in obs.items()}}
    with open(os.path.join(HERE, "output", "f3_batch2_test.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
