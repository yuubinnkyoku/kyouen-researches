"""How far is the F_2 Frobenius-class distribution from size-proportional?

The literature says the proportion of smooth cubic surfaces with class C tends to #C/|W(E6)|
as q grows.  The census of K2793 gives empirical frequencies at q = 2, so the deviation can be
measured rather than assumed.  Aggregated by trace t the comparison is especially clean, since
t is what the literature classifies first.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import e6  # noqa: E402
import sixer  # noqa: E402

TOTAL = 51840


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def analyse(path=None):
    path = path or os.path.join(HERE, "output", "census_f2.json")
    data = load(path)
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    size_of = {(order, tuple(ctype), tr): len(members)
               for (order, ctype, tr), members in classes.items()}

    observed = {}
    for key, count in data["distribution"].items():
        if key.startswith("('inconsistent'"):
            continue
        observed[eval(key)] = count
    total = sum(observed.values())

    by_trace = {}
    for key, count in observed.items():
        by_trace[key[2]] = by_trace.get(key[2], 0) + count
    trace_total = {}
    for (order, ctype, tr), size in size_of.items():
        trace_total[tr] = trace_total.get(tr, 0) + size

    rows = []
    for key, count in sorted(observed.items(), key=lambda kv: -kv[1]):
        size = size_of[key]
        rows.append({"order": key[0], "trace": key[2], "size": size,
                     "observed": count,
                     "expected_if_uniform": round(size / TOTAL * total, 2),
                     "ratio": round(count / (size / TOTAL * total), 2)})
    traces = []
    for t, count in sorted(by_trace.items(), key=lambda kv: -kv[1]):
        exp = trace_total[t] / TOTAL * total
        traces.append({"trace": t, "observed": count,
                       "expected_if_uniform": round(exp, 2),
                       "ratio": round(count / exp, 2),
                       "class_mass": trace_total[t]})
    return {"samples": data["samples"], "consistent": total,
            "classes_seen": len(observed), "rows": rows, "traces": traces}


if __name__ == "__main__":
    out = analyse()
    print("consistent surfaces:", out["consistent"], "classes seen:", out["classes_seen"])
    print()
    print("%-6s %-6s %-6s %-8s" % ("t", "obs", "exp", "ratio"))
    for r in out["traces"]:
        print("%-6d %-6d %-6.1f %-8s" % (r["trace"], r["observed"],
                                          r["expected_if_uniform"], r["ratio"]))
    print()
    print("per class, most over/under-represented:")
    rows = sorted(out["rows"], key=lambda r: -r["ratio"])
    for r in rows[:3] + rows[-3:]:
        print("   order %-2d t=%-2d size %5d obs %4d exp %6.1f ratio %s"
              % (r["order"], r["trace"], r["size"], r["observed"],
                 r["expected_if_uniform"], r["ratio"]))
