"""Do classical enumerative counts see the Frobenius class?

The 27 lines, 45 tritangent planes (the 45 triangles of the meet graph, i.e. the LINES of
GQ(2,4)), 72 sixers and 36 double sixes are all combinatorial structures on the same 27
points.  For each of the 25 classes of W(E6) we count the fixed objects of each kind; those
counts are the rational lines, rational tritangent planes, rational sixers and rational
double sixes of a surface with that class.  The question is how much of the class they see.
"""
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


def tritangent_planes(meet):
    """The 45 triples of mutually meeting lines."""
    out = []
    for i in range(27):
        for j in range(i + 1, 27):
            if meet[i][j] != 1:
                continue
            for k in range(j + 1, 27):
                if meet[i][k] == 1 and meet[j][k] == 1:
                    out.append(frozenset((i, j, k)))
    return out


def fixed(perm, objs):
    n = 0
    for o in objs:
        if all(perm[x] in o for x in o):
            n += 1
    return n


def analyse():
    meet = e6.meet_matrix()
    planes = tritangent_planes(meet)
    sixes = sixer.sixers(meet)
    doubles = sixer.double_sixes(sixes, meet)
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    rows = []
    for (order, ctype, t), members in classes.items():
        rep = members[0]
        rows.append({
            "order": order, "cycle_type": list(ctype), "trace": t, "size": len(members),
            "lines": sum(1 for i in range(27) if rep[i] == i),
            "planes": fixed(rep, planes),
            "sixers": fixed(rep, [frozenset(s) for s in sixes]),
            "double_sixes": fixed(rep, [frozenset(a) | frozenset(b) for a, b in doubles]),
            "plane_cycle_type": list(cycle_type(action_on(planes, rep))),
        })
    rows.sort(key=lambda r: (-r["trace"], r["order"], -r["size"]))
    return {"planes_total": len(planes), "sixers_total": len(sixes),
            "double_sixes_total": len(doubles), "rows": rows}


def separation_table(rows):
    """How many classes each subset of the four counts separates."""
    import itertools
    fields = ("lines", "planes", "sixers", "double_sixes")
    out = []
    for size in range(1, 5):
        for keys in itertools.combinations(fields, size):
            out.append({"fields": list(keys), "separates": separation(rows, keys)})
    out.sort(key=lambda d: (-d["separates"], d["fields"]))
    return out


def separation_multi(rows, keys):
    """Separation where a key may hold a list (compared as a tuple)."""
    def norm(v):
        return tuple(v) if isinstance(v, list) else v
    groups = set()
    for r in rows:
        groups.add(tuple(norm(r[k]) for k in keys))
    return len(groups)


def separation(rows, keys):
    groups = {}
    for r in rows:
        groups.setdefault(tuple(r[k] for k in keys), []).append(r)
    return len(groups)


def cycle_type(perm):
    seen, parts = set(), []
    for i in range(len(perm)):
        if i in seen:
            continue
        j, n = i, 0
        while j not in seen:
            seen.add(j)
            j = perm[j]
            n += 1
        parts.append(n)
    return tuple(sorted(parts, reverse=True))


def action_on(objs, perm):
    """The induced permutation of a list of frozensets."""
    index = {o: k for k, o in enumerate(objs)}
    return [index[frozenset(perm[x] for x in o)] for o in objs]


def plan_action_types(rows_input=None):
    """Cycle type of the class action on the 45 tritangent planes, and its separation."""
    meet = e6.meet_matrix()
    planes = tritangent_planes(meet)
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    out = []
    for (order, ctype, t), members in classes.items():
        rep = members[0]
        ct = cycle_type(action_on(planes, rep))
        out.append({"order": order, "cycle_type": list(ctype), "trace": t,
                    "plane_cycle_type": list(ct)})
    out.sort(key=lambda r: (r["order"], r["trace"]))
    distinct = len({tuple(r["plane_cycle_type"]) for r in out})
    return {"distinct": distinct, "rows": out}


def main():
    data = analyse()
    rows = data["rows"]
    print("totals:", data["planes_total"], data["sixers_total"], data["double_sixes_total"])
    print("%-3s %-3s %4s  %5s %6s %6s %6s" % ("ord", "t", "size", "lines", "planes", "sixers", "dbl6"))
    for r in rows:
        print("%-3d %-3d %4d  %5d %6d %6d %6d"
              % (r["order"], r["trace"], r["size"], r["lines"], r["planes"],
                 r["sixers"], r["double_sixes"]))
    import itertools
    fields = ("lines", "planes", "sixers", "double_sixes")
    results = []
    for size in range(1, 5):
        for keys in itertools.combinations(fields, size):
            results.append((separation(rows, keys), keys))
    results.sort(reverse=True)
    print()
    for n, keys in results:
        print("%-40s separates %2d of 25" % ("+".join(keys), n))
    best = [keys for n, keys in results if n == results[0][0]]
    print()
    print("best:", [list(k) for k in best])
    # collisions under the best combination
    for keys in best[:1]:
        groups = {}
        for r in rows:
            groups.setdefault(tuple(r[k] for k in keys), []).append(r)
        for key, group in sorted(groups.items()):
            if len(group) > 1:
                print("collision", key, "->",
                      [(g["order"], g["cycle_type"], g["trace"], g["size"]) for g in group])
    data["separation"] = [{"fields": list(k), "separates": n} for n, k in results]
    pa = plan_action_types()
    print()
    print("45 平面上のサイクル型で分離される類:", pa["distinct"], "of 25")
    for r in pa["rows"]:
        print("  ord %-2d t %-2d  %s" % (r["order"], r["trace"], r["plane_cycle_type"]))
    return data


if __name__ == "__main__":
    main()
