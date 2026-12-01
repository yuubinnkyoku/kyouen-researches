"""Aggregate every result file into report tables + README numbers."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / "results"


def load(name):
    p = RES / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main():
    lines = []
    exact = {q: load(f"exact_all_Z_q{q}.json") for q in (7, 5, 3)}
    samp = {}
    for q in (7, 5, 3):
        for tag in "ABCDE":
            d = load(f"q{q}_{tag}.json")
            if not d:
                continue
            for f, r in d["results"].items():
                samp.setdefault(q, {}).setdefault(int(f), []).append((tag, r))
    tb = load("tangent_bound_q7.json")

    print("=" * 78)
    print("A. EXACT over ALL Z:   f*(F) = min over every Z, |Z|<=F, of min blocking in D u Z")
    print("=" * 78)
    for q in (7, 5, 3):
        e = exact[q]
        if not e:
            continue
        print(f"\nq={q}  tau(q)=q^2+q-1={e['tau']}  |D|={e['D_size']}  "
              f"|outside|={[v for v in [e.get('n_outside')]][0] if e.get('n_outside') else ''}")
        row = []
        for F in sorted(e["results"], key=int):
            r = e["results"][F]
            row.append(f"F<={F}:{r['value']}")
        print("  " + "  ".join(row))
        vals = {r["value"] for r in e["results"].values()}
        print(f"  distinct values over all F: {sorted(v for v in vals if v is not None)}")

    print()
    print("=" * 78)
    print("B. SAMPLED random Z (distribution of the min blocking number)")
    print("=" * 78)
    for q in (7, 5, 3):
        if q not in samp:
            continue
        print(f"\nq={q}")
        for f in sorted(samp[q]):
            cnt = Counter()
            tot = 0
            infeas = 0
            fmin = []
            for tag, r in samp[q][f]:
                for k, v in r["dist"].items():
                    cnt[int(k)] += v
                    tot += v
                infeas += r["infeasible_disjoint_line"]
                if r["forced_min"] is not None:
                    fmin.append(r["forced_min"])
            print(f"  f={f:2d}  n={tot:5d}  infeasible={infeas:3d}  "
                  f"dist={dict(sorted(cnt.items()))}  "
                  f"mean={sum(k*v for k,v in cnt.items())/max(tot,1):.3f}  "
                  f"forced_min={min(fmin) if fmin else None}")
    print()
    print("structured families (lowest value seen per family):")
    fam = {}
    for q in samp:
        for f in samp[q]:
            for tag, r in samp[q][f]:
                for name, s in r["structured"].items():
                    key = (q, name)
                    if s["value"] is not None:
                        fam[key] = min(fam.get(key, 10**9), s["value"])
    for k in sorted(fam):
        print("  ", k, fam[k])
    if tb:
        print()
        print("tangent-line structure q=7:", tb["line_types"], "m=", tb["m_tangent_points"],
              "t(p) hist:", tb["tdeg_hist"])


if __name__ == "__main__":
    main()
