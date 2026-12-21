"""Does the exact finite-q formula (Das 2020, Table 1; via the opencode model) explain our
census residuals?

P_C(q) = q^4 + a q^3 + b q^2 + c q + d, and (for a uniformly random smooth cubic form)

    Pr[Frob class = C] = |C| * P_C(q) / (51840 * q^4).

Size-proportionality |C|/51840 is only the leading term.  We parse the 25-class table
(cycle type, #C, trace, a,b,c,d), match it to our W(E6) classes, and compare, for the
bucket censuses at q=2,3,4,5, the observed counts with (i) the size-proportional prediction
and (ii) the exact prediction.

Writes output/das_exact_prediction.json.
"""
import json
import os
import random
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217"),
          os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import census_f3  # noqa: E402
import e6  # noqa: E402
import sixer  # noqa: E402

TOTAL = 51840
RAW = os.path.join(HERE, "output", "das_table1_muse.txt")


def parse_table(path=RAW):
    rows = []
    txt = open(path, encoding="utf-8", errors="replace").read()
    for line in txt.splitlines():
        if "|" in line and line.strip().startswith("C"):
            parts = [p.strip() for p in line.split("|")]
            if len(parts) < 5:
                continue
            try:
                label = parts[0]
                ct = parts[1]
                size = int(parts[2])
                tr = int(parts[3])
                abcd = tuple(int(x) for x in parts[4].strip(" ()").split(","))
            except Exception:
                continue
            # expand the cycle-type string like '4^6,1^3' or '6^4,3'
            cts = []
            for tok in ct.split(","):
                tok = tok.strip()
                if "^" in tok:
                    a, b = tok.split("^")
                    cts += [int(a)] * int(b)
                elif tok:
                    cts.append(int(tok))
            rows.append({"label": label, "cycle_type": tuple(sorted(cts, reverse=True)),
                         "size": size, "trace": tr, "abcd": abcd})
    return rows


def match(rows):
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    by_sig = {}
    for (order, ctype, tr), members in classes.items():
        by_sig.setdefault((tuple(sorted(ctype, reverse=True)), tr), []).append((order, ctype, tr, len(members)))
    out = {}
    unmatched = []
    for r in rows:
        key = (r["cycle_type"], r["trace"])
        hit = by_sig.get(key)
        if not hit:
            unmatched.append(r["label"])
            continue
        order, ctype, tr, sz = hit[0]
        ok = (sz == r["size"])
        out[(order, ctype, tr)] = {"label": r["label"], "abcd": r["abcd"], "size": r["size"],
                                   "size_ok": ok}
    return out, unmatched


def prob_exact(key, q, info):
    a, b, c, d = info["abcd"]
    P = q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d
    return info["size"] * P / (TOTAL * q ** 4), P


def mc_p(obs, prob, N, nsim=3000, seed=4242):
    ks = list(prob)
    p = [prob[k] for k in ks]
    tv = 0.5 * sum(abs(obs.get(k, 0) / N - prob[k]) for k in ks)
    chi = sum((obs.get(k, 0) - N * prob[k]) ** 2 / (N * prob[k]) for k in ks if prob[k] > 0)
    rng = random.Random(seed)
    gt = gc = 0
    for _ in range(nsim):
        cnt = [0] * len(ks)
        for _ in range(N):
            r = rng.random()
            s = 0.0
            for i, pi in enumerate(p):
                s += pi
                if r <= s:
                    cnt[i] += 1
                    break
        tt = 0.5 * sum(abs(cnt[i] / N - p[i]) for i in range(len(ks)))
        cc = sum((cnt[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(ks)) if p[i] > 0)
        if tt >= tv:
            gt += 1
        if cc >= chi:
            gc += 1
    return {"tv": round(tv, 4), "chi2": round(chi, 1), "p_tv": round(gt / nsim, 4),
            "p_chi2": round(gc / nsim, 4), "df": len(ks) - 1}


def homogeneity(a, b):
    """chi^2 of homogeneity between two bucket samples (two independent censuses)."""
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
    rows = parse_table()
    assert len(rows) == 25, len(rows)
    matched, unmatched = match(rows)
    print("matched", len(matched), "unmatched", unmatched)
    bad = [k for k, v in matched.items() if not v["size_ok"]]
    print("size mismatches:", bad)

    tab = census_f3.class_prefix_table()
    buckets = {}
    for (t1, t2), members in tab.items():
        # map to our class key via members' (order, cycle_type, trace)
        keys = []
        for m in members:
            k = (m["order"], tuple(m["cycle_type"]), m["trace"])
            keys.append(k)
        buckets[(t1, t2)] = {"classes": keys}

    comp = json.load(open(os.path.join(HERE, "output", "census_compare.json")))["by_q"]
    f4c = json.load(open(os.path.join(HERE, "output", "bucket_residuals.json")))["f4_combined"]
    obs_by_q = {}
    N_by_q = {}
    for q in ("2", "3"):
        obs_by_q[q] = {eval(k): v[0] for k, v in comp[q]["per_bucket"].items()}
        N_by_q[q] = comp[q]["N"]
    obs_by_q["4"] = {tuple(map(int, k.split(","))): v for k, v in f4c["obs"].items()}
    N_by_q["4"] = f4c["N"]
    # q=5: combine census_f5 (N=223) and the independent second batch census_f5b (N=451)
    a5 = json.load(open(os.path.join(HERE, "output", "census_f5.json")))
    b5 = json.load(open(os.path.join(HERE, "output", "census_f5b.json")))
    o5 = {}
    for x in a5["buckets"] + b5["buckets"]:
        k = (x["t1"], x["t2"])
        o5[k] = o5.get(k, 0) + x["observed"]
    obs_by_q["5"] = o5
    N_by_q["5"] = a5["smooth"] + b5["smooth"]
    homog5 = homogeneity(a5, b5)

    out = {"matched": len(matched), "unmatched": unmatched,
           "by_q": {}, "class_prediction": {},
           "q5_batch2": {"tried": b5["tried"], "smooth": b5["smooth"],
                         "buckets_seen": b5["buckets_seen"],
                         "classes_in_seen_buckets": b5["classes_in_seen_buckets"]},
           "q5_homogeneity": homog5}
    for qs in ("2", "3", "4", "5"):
        q = int(qs)
        N = N_by_q[qs]
        obs = obs_by_q[qs]
        prob_exact_b = {}
        prob_prop_b = {}
        for b, info in buckets.items():
            pe = 0.0
            pp = 0.0
            for k in info["classes"]:
                inf = matched[k]
                pe += prob_exact(k, q, inf)[0]
                pp += inf["size"] / TOTAL
            prob_exact_b[b] = pe
            prob_prop_b[b] = pp
        st_e = mc_p(obs, prob_exact_b, N)
        st_p = mc_p(obs, prob_prop_b, N)
        out["by_q"][qs] = {"N": N, "exact": st_e, "proportional": st_p}
        print("q=%s N=%d | size-prop TV %.4f chi2 %.1f p_tv %.4f | EXACT TV %.4f chi2 %.1f p_tv %.4f p_chi2 %.4f"
              % (qs, N, st_p["tv"], st_p["chi2"], st_p["p_tv"],
                 st_e["tv"], st_e["chi2"], st_e["p_tv"], st_e["p_chi2"]))

    # per-class predicted ratios for the (3,3) class C18 and a few others
    for q in (2, 3, 4, 5):
        for k, inf in matched.items():
            pass
    out["class_prediction"] = {}
    for k, inf in matched.items():
        a, b, c, d = inf["abcd"]
        out["class_prediction"][inf["label"]] = {
            "abcd": list(inf["abcd"]), "size": inf["size"], "trace": k[2],
            "ratio": {str(q): round((q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d) / q ** 4, 3)
                      for q in (2, 3, 4, 5, 7)}}
    # sum identity sum_C |C| P_C(q) = 51840 q^4 and zero-probability classes
    sum_ok = {}
    zeros = {}
    for q in (2, 3, 4, 5, 7):
        s = sum(inf["size"] * prob_exact(k, q, inf)[1] for k, inf in matched.items())
        sum_ok[str(q)] = (s == TOTAL * q ** 4)
        zeros[str(q)] = sorted(inf["label"] for k, inf in matched.items()
                               if prob_exact(k, q, inf)[1] == 0)
    out["sum_identity"] = sum_ok
    out["zero_prob_classes"] = zeros

    ledger = json.load(open(os.path.join(HERE, "output", "class_ledger.json")))
    def _key(m):
        cl = m["class"]
        # ledger stores class as [[order, ctype], trace]
        if len(cl) == 2 and isinstance(cl[1], int):
            return (cl[0][0], tuple(cl[0][1]), cl[1])
        if len(cl) == 3 and isinstance(cl[2], int):
            return (cl[0], tuple(cl[1]), cl[2])
        return (cl[0][0], tuple(cl[0][1]), cl[0][2])

    miss = set()
    for m in ledger["missing_over_f2"]:
        miss.add(_key(m))
    zero_keys = {k for k, inf in matched.items() if prob_exact(k, 2, inf)[1] == 0}
    out["zero_q2_matches_ledger_missing"] = (zero_keys == miss)
    out["zero_q2_keys"] = sorted(str(k) for k in zero_keys)
    out["ledger_missing_count"] = len(miss)

    with open(os.path.join(HERE, "output", "das_exact_prediction.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
