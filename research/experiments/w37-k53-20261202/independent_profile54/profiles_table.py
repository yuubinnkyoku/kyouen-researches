"""Enumerate load profiles for W(3,q) blocking sets of size K.  Writes profile tables."""
import json
from pathlib import Path

from w3q import (enumerate_profiles, moment_bounds, moment_T, cap_bound, get_board)

HERE = Path(__file__).resolve().parent


def main():
    rows = []
    for (q, Ks) in [(7, [50, 51, 52, 53, 54, 55]), (5, [27, 28, 29, 30])]:
        for K in Ks:
            v = q ** 3 + q ** 2 + q + 1
            X, e_min, e_max = moment_bounds(q, K)
            profs, X2, (emin2, emax2), cap = enumerate_profiles(q, K)
            # excess-sum-only count (no moment filter)
            capv = cap_bound(q, K)
            naive = [0]
            js = list(range(2, capv + 1))

            def rec(i, rem):
                if i == len(js):
                    naive[0] += 1
                    return
                w = js[i] - 1
                for m in range(rem // w + 1):
                    rec(i + 1, rem - m * w)
            rec(0, X)
            naive = naive[0]
            # E range actually achieved
            Es = [E for _, E in profs]
            row = dict(q=q, K=K, X=X, cap=capv, E_min=e_min, E_max=e_max,
                       n_profiles=len(profs), n_naive=naive,
                       E_attained=[min(Es), max(Es)] if Es else None,
                       X_ge_E_min=X >= e_min,
                       profiles=[{"t": p, "E": E} for p, E in profs])
            rows.append(row)
            print(f"q={q} K={K}: X={X} cap={capv} E>= {e_min} (X={X} so auto: {X >= e_min})"
                  f"  profiles={len(profs)} (naive {naive})  E in [{row['E_attained']}]")
    (HERE / "profiles.json").write_text(json.dumps(rows, indent=1))

    # human-readable tables
    lines = ["# Load profiles (excess + moment identity K1514)", ""]
    for r in rows:
        lines.append(f"## q={r['q']}, K={r['K']}: X = (q+1)K-v = {r['X']}, "
                     f"cap |C cap L| <= K-q^2 = {r['cap']}, "
                     f"moment E >= {r['E_min']}, E <= {r['E_max']}")
        lines.append("")
        lines.append(f"profiles surviving: **{r['n_profiles']}** "
                     f"(excess sum alone: {r['n_naive']}); "
                     f"{'moment bound is vacuous (X >= E_min)' if r['X_ge_E_min'] else 'moment bound CUTS'}")
        if r["n_profiles"] <= 40:
            lines.append("")
            js = sorted(r["profiles"][0]["t"]) if r["profiles"] else []
            lines.append("| " + " | ".join(f"t_{j}" for j in js) + " | E |")
            lines.append("|" + "---:|" * (len(js) + 1))
            for p in r["profiles"]:
                lines.append("| " + " | ".join(str(p["t"][j]) for j in js) + f" | {p['E']} |")
        else:
            # distribution summary
            from collections import Counter
            c = Counter((p["t"].get(r["cap"], 0), p["E"]) for p in r["profiles"])
            lines.append("")
            lines.append("(too many to list; summary by (t_cap, E) below)")
            lines.append("")
            lines.append("| t_cap | E values | count |")
            lines.append("|---:|---|---:|")
            byc = {}
            for (tc, E) in c:
                byc.setdefault(tc, []).append(E)
            for tc in sorted(byc):
                Es = sorted(byc[tc])
                lines.append(f"| {tc} | {Es[0]}..{Es[-1]} ({len(Es)} distinct) | {len(Es)} |")
        lines.append("")
    (HERE / "PROFILE_TABLES.md").write_text("\n".join(lines))
    print("wrote PROFILE_TABLES.md, profiles.json")


if __name__ == "__main__":
    main()
