#!/usr/bin/env python3
"""Growth fit update after first(168)/first(176) (K2604) and first(172) (K2599):
the 4|q0 family [20,176] is now a COMPLETE 40-point census — heuristic, not a theorem.

Datasets are embedded from published sources (deterministic recomputation):
- 4|q0, q0=20..100: research/experiments/first-even-102-198-1015z-20261217/outputs/v2-audit.json
- first(104/108/112): K2589; first(156/164): K2588; first(120..152): K2597
- first(116): K2597 addendum (1950z); first(160): K2600 (2037z)
- first(172): K2599 (1830z); first(168)/first(176): K2604 (0015z)
- q0=2 mod 4, 102..198: K2575

Reference fits: K2600 37-point [20,164] complete: beta=0.7328, R2=0.8101.
"""
import json, math

FOUR_Q_LOW = {20:61,24:54,28:60,32:49,36:73,40:81,44:81,48:93,52:101,56:93,
              60:125,64:72,68:88,72:117,76:114,80:147,84:169,88:127,92:110,
              96:161,100:169}  # v2-audit.json denom0mod4 rows
FOUR_Q_NEW = {104:128,108:177,112:142,156:257,164:191,  # K2589 + K2588
              120:293,124:136,128:168,132:231,136:164,140:281,144:226,148:142,152:176,  # K2597
              116:150,  # K2597 addendum (1950z)
              160:251,  # K2600 (2037z)
              172:220,  # K2599 (1830z)
              168:279, 176:230}  # K2604 (0015z)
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
    assert len(four_q) == 40, len(four_q)
    assert sorted(four_q) == list(range(20, 177, 4))
    out = {
        "purpose": "growth fit after the 4|q0 [20,176] COMPLETE census (40 points; 168/172/176 added) — heuristic, not a theorem",
        "reference": "K2600 37-point [20,164] complete fit: beta=0.7328, R2=0.8101; K2557 fit q0=3..100: beta=0.7946, R2=0.687",
        "datasets": {
            "v2eq2_4q": {"domain": "4|q0 in [20,176] COMPLETE census (40 points)",
                         "values": {str(k): v for k, v in sorted(four_q.items())},
                         "sources": "v2-audit.json (20..100) + K2589 (104,108,112) + K2588 (156,164) + K2597 (120..152) + K2597 addendum (116) + K2600 (160) + K2599 (172) + K2604 (168,176)"},
            "v2eq1_2mod4": {"domain": "q0=2 mod 4 in [102,198] (complete)",
                            "values": {str(k): v for k, v in sorted(TWO_MOD4.items())},
                            "sources": "K2575"},
        },
        "fits": {
            "v2eq1_2mod4_102_198": fit(sorted(TWO_MOD4.items())),
            "v2eq2_4q_20_176_complete": fit(sorted(four_q.items())),
            "v2eq2_4q_20_164_complete": fit(sorted((q, f) for q, f in four_q.items() if q <= 164)),
            "even_combined": fit(sorted({**TWO_MOD4, **four_q}.items())),
            "v2eq2_range_100_177": fit(sorted((q, f) for q, f in four_q.items() if 100 <= q <= 176)),
            "v2eq2_range_160_176": fit(sorted((q, f) for q, f in four_q.items() if 160 <= q <= 176)),
        },
        "notes": "first(168)=279 is the new family maximum and a strong upward outlier vs the [20,164] fit (first(164)=191, first(172)=220, first(176)=230); the 4|q0 in-family oscillation continues to dominate short ranges",
        "repro": "scripts/growth_fit_update3.py (deterministic, datasets embedded from published sources)",
    }
    with open("outputs/growth-fit-update3.json", "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print(json.dumps(out["fits"], indent=1))


if __name__ == "__main__":
    main()
