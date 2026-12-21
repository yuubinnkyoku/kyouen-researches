"""Ledger of the 25 Frobenius classes.

For each class: is it realised over F_2 (census + explicit constructions)?  If it lies in S6,
what is the smallest field where its six-point configuration exists (K2593)?  Classes outside
S6 with no census witness have no realisation in the repository at all, since no sixer
construction can reach them (K2793).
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

import census  # noqa: E402
import e6  # noqa: E402
import orbits  # noqa: E402
import sixer  # noqa: E402


def class_of_lambda(lam, oracle):
    perm0 = []
    idx = 0
    for part in sorted(lam, reverse=True):
        for k in range(part):
            perm0.append(idx + (k + 1) % part)
        idx += part
    p27 = orbits.act_on_27([x + 1 for x in perm0])
    return (orbits.order_of(perm0), tuple(orbits.cycle_type(p27)), oracle.trace(p27))


def compute():
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    sizes = {(order, tuple(ctype), tr): len(members)
             for (order, ctype, tr), members in classes.items()}
    lam_class = {lam: class_of_lambda(lam, oracle) for lam in census.S6_TYPES}

    with open(os.path.join(HERE, "output", "model.json"), encoding="utf-8") as fh:
        model = json.load(fh)
    minq = model["census"]["minimal_field"]["minimal_q"]

    with open(os.path.join(HERE, "output", "census_f2.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    over_f2 = set()
    for key in data["distribution"]:
        if key.startswith("('inconsistent'"):
            continue
        over_f2.add(eval(key))
    for lam in ((2, 2, 2), (2, 1, 1, 1, 1)):
        over_f2.add(lam_class[lam])
    over_f2 &= set(sizes)

    lam_by_class = {v: k for k, v in lam_class.items()}
    missing = sorted(set(sizes) - over_f2, key=lambda k: (k[0], k[2]))
    rows = []
    for key in missing:
        lam = lam_by_class.get(key)
        rows.append({"class": [list(key[:2]), key[2]], "order": key[0], "trace": key[2],
                     "size": sizes[key], "s6_type": lam,
                     "min_q": minq.get(str(lam)) if lam else None})
    unrealised = [r for r in rows if r["s6_type"] is None]
    return {"realised_over_f2": len(over_f2), "missing_over_f2": len(missing),
            "rows": rows, "unrealised_anywhere": unrealised}


if __name__ == "__main__":
    out = compute()
    print("realised over F2:", out["realised_over_f2"], "of 25")
    print("missing over F2:", out["missing_over_f2"])
    for r in out["rows"]:
        print("   order %-2d t=%-2d size %5d  S6 type %-16s min q %s"
              % (r["order"], r["trace"], r["size"], str(r["s6_type"]), r["min_q"]))
    print("unrealised anywhere:", len(out["unrealised_anywhere"]))
