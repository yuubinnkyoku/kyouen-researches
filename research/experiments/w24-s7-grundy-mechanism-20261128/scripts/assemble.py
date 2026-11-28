# W_24 s=7 Grundy mechanism — published-value audit and curated summary.
#
# Verifies output/mechanism_raw.json (from mech.c) against values published on
# origin/main:
#   - per-(k, class) Grundy histograms == research/experiments/w24-s7-size-ladder-20261128/output/dpverify_raw.json
#     (classes D = dodecad k-subset, Tonly = 13cap-subset minus dodecad, neither;
#      values embedded below with provenance; identical to origin/main file,
#      fetched 2026-11-28, commit cdc282456)
#   - K1349 maximal-extension profiles {s12, t13} per class (full-scale values
#      verified in research/experiments/w24-s7-max12-structure-20261128)
#   - cap counts per size (K1342/K1350)
# and checks the internal mechanism claims:
#   - every class has exactly ONE distinct child profile, with count == n
#   - mex(child-G profile) == the class's single Grundy value
#   - incident identities: parent-side edges == (k+1) * caps(k+1)
#   - terminality / uniqueness / recursion cross-check flags from mech.c
# Writes output/mechanism.json (curated mechanism table + audit results).
#
# Run: python -I assemble.py   (from the experiment directory)

import json
import sys

RAW = "output/mechanism_raw.json"
OUT = "output/mechanism.json"

# ---- published anchors (origin/main, fetched 2026-11-28) ----
# dpverify_raw.json per_k classes g_hist, keyed (k, class): (n, {G: count})
PUBLISHED_KCLASS_G = {
    (9, "D"): (566720, {2: 566720}),
    (9, "Tonly"): (728640, {1: 728640}),
    (10, "D"): (170016, {1: 170016}),
    (10, "Tonly"): (1700160, {0: 1700160}),
    (11, "D"): (30912, {0: 30912}),
    (11, "Tonly"): (2040192, {2: 2040192}),
    (12, "D"): (2576, {1: 2576}),
    (12, "Tonly"): (370944, {1: 370944}),
    (12, "neither"): (1020096, {0: 1020096}),
    (13, "Tonly"): (30912, {0: 30912}),
}
PUBLISHED_CAPS = {9: 1295360, 10: 1870176, 11: 2071104, 12: 1393616, 13: 30912}
# K1349 / max12-structure full-scale maximal-extension profiles {12: s, 13: t}
PUBLISHED_ST = {
    "D9": (180, 21), "N9": (168, 14),
    "D10": (36, 12), "N10": (36, 4),
    "D11": (0, 12), "N11": (6, 1),
    "DOD12": (0, 12), "NM12": (0, 1), "MAX12": (1, 0),
}
# class -> published dpverify class label
PUB_LABEL = {
    "D9": "D", "N9": "Tonly",
    "D10": "D", "N10": "Tonly",
    "D11": "D", "N11": "Tonly",
    "DOD12": "D", "NM12": "Tonly", "MAX12": "neither",
    "MAX13": "Tonly",
}

checks = []


def check(name, ok, detail=""):
    checks.append({"check": name, "ok": bool(ok), "detail": detail})
    if not ok:
        print(f"FAIL {name}: {detail}")


def mex(cg):
    for g in range(4):
        if not cg.get(str(g), 0):
            return g
    return 4


def main():
    d = json.load(open(RAW, encoding="utf-8"))

    # cap counts
    for k, v in PUBLISHED_CAPS.items():
        check(f"caps_{k}", d["caps_per_k"][str(k)] == v,
              f"{d['caps_per_k'][str(k)]} vs published {v}")
    check("total_positions", d["total_positions"] == 6661168, str(d["total_positions"]))

    # per-class G values and sizes vs published dpverify histograms
    class_g = {}
    for c in d["classes"]:
        name = c["class"]
        k = c["k"]
        lab = PUB_LABEL[name]
        n_pub, g_pub = PUBLISHED_KCLASS_G[(k, lab)]
        check(f"size_{name}", c["n"] == n_pub, f"{c['n']} vs {n_pub}")
        gh = {int(g): v for g, v in c["g_hist"].items()}
        check(f"class_single_{name}", len(gh) == 1, f"g_hist {gh}")
        g_val = next(iter(gh))
        class_g[name] = g_val
        check(f"published_g_{name}", gh == g_pub, f"{gh} vs published {g_pub}")

    # uniformity: exactly one distinct child profile per class, count == n
    # (a terminal class at k=13 has no child profile by construction)
    profiles = {}
    for c in d["classes"]:
        name = c["class"]
        pr = c["profiles"]
        if c["k"] == 13:
            check(f"uniform_{name}", len(pr) == 0,
                  f"terminal k=13 class must have no child profile, got {pr}")
            profiles[name] = None
        else:
            check(f"uniform_{name}", len(pr) == 1 and pr[0]["count"] == c["n"],
                  f"{len(pr)} profiles, counts {[p['count'] for p in pr]} vs n={c['n']}")
            profiles[name] = pr[0]
        check(f"mex_mismatch_zero_{name}", c["mex_mismatch"] == 0, str(c["mex_mismatch"]))

    # mex reproduction
    for name, p in profiles.items():
        g = class_g[name]
        if p is None:
            check(f"mex_{name}", g == 0, "terminal, G must be 0")
        else:
            m = mex(p["cg"])
            check(f"mex_{name}", m == g, f"mex {m} vs G {g}")

    # st profiles vs K1349 published values (uniform single entry)
    for name, (s12, t13) in PUBLISHED_ST.items():
        c = next(c for c in d["classes"] if c["class"] == name)
        st = c["st_profiles"]
        check(f"st_uniform_{name}", len(st) == 1 and st[0]["count"] == c["n"],
              f"{st} vs n={c['n']}")
        check(f"st_value_{name}", st and st[0]["s12"] == s12 and st[0]["t13"] == t13,
              f"{st} vs K1349 ({s12}, {t13})")

    # incident identities
    ie = d["incident_edges"]
    for t in ["9_10", "10_11", "11_12", "12_13"]:
        check(f"identity_{t}", ie[t] == ie[f"expected_{t}"],
              f"{ie[t]} vs {ie['expected_' + t]}")

    # terminality / uniqueness / recursion flags
    check("terminal_max12_max13", d["terminal_checks"]["size14_caps"] == 0,
          str(d["terminal_checks"]))
    check("recursion_crosscheck", d["recursion_crosscheck"]["mismatches"] == 0,
          str(d["recursion_crosscheck"]))
    check("recursion_samples", d["recursion_crosscheck"]["samples"] == 1000,
          str(d["recursion_crosscheck"]))

    # structural valve facts (used by the mechanism argument)
    for name, expected_cc in {
        "N9": {"N10": 14}, "N10": {"N11": 12},
        "D9": {"D10": 3, "N10": 12}, "D10": {"D11": 2, "N11": 12},
        "D11": {"DOD12": 1, "NM12": 12}, "N11": {"MAX12": 6, "NM12": 2},
        "DOD12": {"MAX13": 12}, "NM12": {"MAX13": 1},
    }.items():
        cc = profiles[name]["cc"]
        check(f"valve_profile_{name}", cc == expected_cc, f"{cc} vs {expected_cc}")

    all_ok = all(c["ok"] for c in checks)

    summary = {
        "board": d["board"],
        "seed": d["seed"],
        "total_positions": d["total_positions"],
        "caps_per_k": d["caps_per_k"],
        "mechanism": [
            {
                "class": c["class"],
                "k": c["k"],
                "n": c["n"],
                "G": class_g[c["class"]],
                "children_cc": profiles[c["class"]]["cc"] if profiles[c["class"]] else {},
                "children_cg": profiles[c["class"]]["cg"] if profiles[c["class"]] else {},
                "nchildren": profiles[c["class"]]["nchild"] if profiles[c["class"]] else 0,
                "mex": mex(profiles[c["class"]]["cg"]) if profiles[c["class"]] else 0,
                "terminal": profiles[c["class"]] is None,
                "st12_t13": (c["st_profiles"][0]["s12"], c["st_profiles"][0]["t13"]) if c["st_profiles"] else None,
            }
            for c in d["classes"]
        ],
        "audit": {
            "all_checks_pass": all_ok,
            "n_checks": len(checks),
            "n_fail": sum(0 if c["ok"] else 1 for c in checks),
            "checks": checks,
            "published_anchors": {
                "per_class_g": "research/experiments/w24-s7-size-ladder-20261128/output/dpverify_raw.json (origin/main, fetched 2026-11-28)",
                "st_profiles": "K1349 / research/experiments/w24-s7-max12-structure-20261128 (origin/main, fetched 2026-11-28)",
            },
        },
        "incident_edges": ie,
        "recursion_crosscheck": d["recursion_crosscheck"],
        "terminal_checks": d["terminal_checks"],
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
        f.write("\n")

    n_pass = sum(1 for c in checks if c["ok"])
    print(f"{n_pass}/{len(checks)} checks PASS, all_checks_pass={all_ok}")
    if not all_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
