#!/usr/bin/env python3
"""Growth fit update after K2597 (9 new 4|Q first values) — heuristic, not a theorem.

Datasets are embedded from published sources (deterministic recomputation):
- 4|q0, q0=20..100: research/experiments/first-even-102-198-1015z-20261217/outputs/v2-audit.json
- first(104/108/112): K2589; first(156/164): K2588; first(120..152): K2597
- q0=2 mod 4, 102..198: K2575

Reference fit (K2557): log first ~ 1.3728 + 0.7946 log q0 over q0=3..100, R2=0.687.
"""
import json, math

FOUR_Q_LOW = {20:61,24:54,28:60,32:49,36:73,40:81,44:81,48:93,52:101,56:93,
              60:125,64:72,68:88,72:117,76:114,80:147,84:169,88:127,92:110,
              96:161,100:169}  # v2-audit.json denom0mod4 rows
FOUR_Q_NEW = {104:128,108:177,112:142,156:257,164:191,  # K2589 + K2588
              120:293,124:136,128:168,132:231,136:164,140:281,144:226,148:142,152:176}  # K2597
TWO_MOD4 = {102:102,106:83,110:102,114:95,118:79,122:90,126:124,130:124,134:84,
            138:113,142:85,146:88,150:158,154:130,158:91,162:139,166:106,170:128,
            174:150,178:108,182:142,186:162,190:140,194:113,198:202}  # K2575


def fit(pairs):
    xs = [math.log(q) for q, _ in pairs]
    ys = [math.log(f) for _, f in pairs]
    n = len(pairs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = my - b * mx
    r2 = 1 - sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys)) / sum((y - my) ** 2 for y in ys)
    return {"n": n, "alpha": round(a, 4), "beta": round(b, 4), "R2": round(r2, 4)}


def main():
    four_q = {**FOUR_Q_LOW, **FOUR_Q_NEW}
    out = {
        "purpose": "growth fit update after K2597 (9 new 4|Q first values) — heuristic, not a theorem",
        "reference": "K2557 fit: log first ~ 1.3728 + 0.7946 log q0 over q0=3..100, R2=0.687",
        "datasets": {
            "v2eq2_4q": {"domain": "4|q0 in [20,164] minus {116,160} (undetermined)",
                         "values": {str(k): v for k, v in sorted(four_q.items())},
                         "sources": "v2-audit.json (q0=20..100, 1015z kit) + K2589 (104,108,112) + K2588 (156,164) + K2597 (120..152)"},
            "v2eq1_2mod4": {"domain": "q0=2 mod 4 in [102,198] (complete)",
                            "values": {str(k): v for k, v in sorted(TWO_MOD4.items())},
                            "sources": "K2575"},
        },
        "fits": {
            "v2eq1_2mod4_102_198": fit(sorted(TWO_MOD4.items())),
            "v2eq2_4q_20_164": fit(sorted(four_q.items())),
            "even_combined": fit(sorted({**TWO_MOD4, **four_q}.items())),
            "v2eq2_range_100_165": fit(sorted((q, f) for q, f in four_q.items() if 100 <= q <= 165)),
            "v2eq1_range_100_165": fit(sorted((q, f) for q, f in TWO_MOD4.items() if 100 <= q <= 165)),
        },
        "observations": {
            "regime_split": "mixing v2=1 and v2=2 families degrades the fit (even-combined R2=0.40 vs 0.42/0.80 within-family), quantifying K2557's remark that the doubling dichotomy splits the growth data into regimes",
            "v2eq2_level": "the 4|q0 family sits at mean first/q0^0.7946 = 4.03 vs 2.20 for the 2mod4 family (ratio 1.83)",
            "v2eq2_fit_quality": "the 4|q0 family fit (beta=0.726, R2=0.80 over q0=20..164) is the tightest first-growth fit so far; the family census is complete except q0=116,160",
            "oscillation": "within the 4|Q family first oscillates strongly (120:293 vs 124:136; 140:281 vs 148:142); the two loopholes of the band (120,164) are local maxima but non-loophole 132/140/144/156 are also high, so loophole status does not alone explain the scatter",
            "short_range_scatter": "within [100,165] both family fits collapse (R2 0.13/0.18): the oscillation dominates at short range; the wide-range 4|Q fit R2=0.80 is anchored by the q0=20..100 census values",
            "doubling_vs_trend": "K2598 mean doubling ratio first(2k)/first(k)=2.52 (k=60..76) exceeds the within-v2=1 trend prediction 2^0.794=1.73, i.e. the v2 1->2 level jump (~1.8x at fixed q0) rides on top of the size trend",
        },
        "repro": "scripts/growth_fit_update.py (deterministic, datasets embedded from published sources)",
    }
    with open("outputs/growth-fit-update.json", "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(json.dumps(out["fits"], indent=1))


if __name__ == "__main__":
    main()
