"""Base-change collision table for the cubic-surface zeta functions (K3055 follow-up).

Over F_{2^d} the Frobenius class of an F2-form with class C becomes class(g^d), and its
zeta function becomes Z_{C^d}.  For every one of the 24 gcd(d,360) types g, compute the
partition of the 25 W(E6) classes (and of the 18 classes represented at F2, hence of the
36 F2 forms) by the image class; count the surviving zeta types and the collision groups;
and compute the first base-change degree d at which two distinct classes (or two F2
forms) become isospectral.  All data are already in field_spectrum.json /
class_power_map.json / f2_isomorphism_classes.json / tower_summary.json.

Writes output/zeta_base_change_collisions.json.
"""
import json
import os
from collections import defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    cp = load("class_power_map.json")
    fs = load("field_spectrum.json")
    iso = load("f2_isomorphism_classes.json")
    tower = load("tower_summary.json")
    gm = load("gcd_missing_types.json")
    labels = sorted(e["short_label"] for e in fs["per_class"])
    pc = {e["short_label"]: e for e in fs["per_class"]}
    power = cp["power"]

    def comp(a, b):
        return {c: a[b[c]] for c in labels}

    ident = {c: c for c in labels}
    M = {1: ident, 2: power["2"], 3: power["3"], 4: power["4"], 5: power["5"],
         6: power["6"]}
    M[8] = comp(M[4], M[4])
    M[9] = comp(M[3], M[6])
    M[10] = comp(M[2], M[5])
    M[12] = {c: "C1" for c in labels}

    def cls_pow(c, d):
        return M[gcd(d, pc[c]["order"])][c]

    c2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    reps = sorted(c2)
    f2_classes = sorted(set(c2.values()))
    divs = [g for g in range(1, 361) if 360 % g == 0]

    def partition(items, g, ismap=None):
        grp = defaultdict(list)
        for x in items:
            c = ismap[x] if ismap else x
            grp[cls_pow(c, g)].append(x)
        return {k: sorted(v) for k, v in sorted(grp.items())}

    rows = []
    for g in divs:
        p25 = partition(labels, g)
        p18 = partition(f2_classes, g)
        p36 = partition(reps, g, c2)
        col25 = sorted([v for v in p25.values() if len(v) > 1],
                       key=lambda v: (-len(v), v))
        col18 = sorted([v for v in p18.values() if len(v) > 1],
                       key=lambda v: (-len(v), v))
        col36 = sorted([v for v in p36.values() if len(v) > 1],
                       key=lambda v: (-len(v), v))
        rows.append({
            "gcd_type": g,
            "n_images_25_classes": len(p25),
            "n_images_18_f2_classes": len(p18),
            "n_images_36_f2_forms": len(p36),
            "n_zeta_types_36_forms": len(p36),
            "collision_group_sizes_25": sorted([len(v) for v in p25.values()
                                                if len(v) > 1], reverse=True),
            "collision_group_sizes_18": sorted([len(v) for v in p18.values()
                                                if len(v) > 1], reverse=True),
            "collision_groups_25": col25,
            "collision_groups_18": col18,
            "collision_groups_36": col36,
            "largest_collision_group_25": col25[0] if col25 else [],
            "largest_collision_group_18": col18[0] if col18 else [],
        })
    by_g = {r["gcd_type"]: r for r in rows}

    # ---- verify partition refinement under gcd divisibility (g | h => h coarser) ----
    refinement_ok = True
    for g in divs:
        for h in divs:
            if h % g == 0:
                if by_g[h]["n_images_25_classes"] > by_g[g]["n_images_25_classes"]:
                    refinement_ok = False
                if by_g[h]["n_images_18_f2_classes"] > by_g[g]["n_images_18_f2_classes"]:
                    refinement_ok = False

    # ---- tower fields: zeta types = distinct images ----
    fields = []
    for r in tower["rows"]:
        d, q = r["degree"], r["q"]
        g = gcd(d, 360)
        fields.append({"d": d, "q": q, "gcd_type": g,
                       "n_frobenius_classes_tower": r["n_frobenius_classes"],
                       "n_zeta_types_predicted": by_g[g]["n_zeta_types_36_forms"]})
    for f in gm["fields"]:
        d = f["degree"]
        g = gcd(d, 360)
        fields.append({"d": d, "q": f["q"], "gcd_type": g,
                       "n_frobenius_classes_tower": f["classes"]["n"],
                       "n_zeta_types_predicted": by_g[g]["n_zeta_types_36_forms"]})
    tower_ok = all(f["n_frobenius_classes_tower"] == f["n_zeta_types_predicted"]
                   for f in fields)

    # ---- first base-change degree at which a pair becomes isospectral ----
    def first_merge(pairs, ismap=None):
        out = {}
        for a, b in pairs:
            ca = ismap[a] if ismap else a
            cb = ismap[b] if ismap else b
            fd = None
            for d in range(1, 361):
                if cls_pow(ca, d) == cls_pow(cb, d):
                    fd = d
                    break
            out[(a, b)] = fd
        return out

    pair25 = [(labels[i], labels[j]) for i in range(len(labels))
              for j in range(i + 1, len(labels))]
    pair18 = [(f2_classes[i], f2_classes[j]) for i in range(len(f2_classes))
              for j in range(i + 1, len(f2_classes))]
    pair36 = [(reps[i], reps[j]) for i in range(len(reps))
              for j in range(i + 1, len(reps))]
    fm25 = first_merge(pair25)
    fm18 = first_merge(pair18)
    fm36 = first_merge(pair36, c2)

    def hist_first(fm):
        h = defaultdict(int)
        for v in fm.values():
            h[str(v)] += 1
        return dict(sorted(h.items(), key=lambda kv: int(kv[0])))

    # examples per first-merge degree (for the 25 classes, 18 F2 classes, 36 forms)
    def examples(fm, maxn=4):
        ex = defaultdict(list)
        for k, v in fm.items():
            if len(ex[str(v)]) < maxn:
                ex[str(v)].append(list(k))
        return ex

    # pairs of the 18 F2 classes not merged at d=1 and first merge degree
    first_merge_gt1_18 = {str(k): v for k, v in fm18.items() if v != 1}

    out = {
        "title": "Base-change collision table of cubic-surface zeta functions (24 gcd types)",
        "statement": "base change can only merge zeta types; for gcd(d,360)=g the "
                     "image partition is the partition by class(g^g) on the 25 classes "
                     "(and on the 18 classes represented at F2 / 36 F2 forms)",
        "rows": rows,
        "n_gcd_types": len(rows),
        "refinement_under_divisibility_ok": refinement_ok,
        "tower_fields": fields,
        "tower_nfrob_equals_predicted_zeta_types": tower_ok,
        "first_merge_degree_25_classes": hist_first(fm25),
        "first_merge_degree_18_f2_classes": hist_first(fm18),
        "first_merge_degree_36_f2_forms": hist_first(fm36),
        "first_merge_examples_25": examples(fm25),
        "first_merge_examples_18": examples(fm18),
        "first_merge_examples_36": examples(fm36),
        "n_pairs_25": len(pair25),
        "n_pairs_18": len(pair18),
        "n_pairs_36": len(pair36),
        "n_pairs_36_already_isospectral_at_q2": sum(1 for v in fm36.values() if v == 1),
        "first_merge_gt1_18": first_merge_gt1_18,
        "checks": {
            "refinement_under_divisibility": refinement_ok,
            "tower_nfrob_equals_predicted_zeta_types": tower_ok,
            "g1_is_identity_25_images": by_g[1]["n_images_25_classes"] == 25
                                        and by_g[1]["n_images_18_f2_classes"] == 18,
            "g360_all_merge": by_g[360]["n_images_25_classes"] == 1
                              and by_g[360]["n_images_18_f2_classes"] == 1,
            "all_pairs_merge_by_d360": all(v is not None for v in fm25.values())
                                      and all(v is not None for v in fm18.values())
                                      and all(v is not None for v in fm36.values()),
            "pair_counts": len(pair25) == 300 and len(pair18) == 153
                           and len(pair36) == 630,
            "q2_isospectral_pairs_32": sum(1 for v in fm36.values() if v == 1) == 32,
        },
    }
    with open(os.path.join(OUT, "zeta_base_change_collisions.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("g   #img25 #img18 largest25")
    for r in rows:
        print("%-3d %5d %6d  %s" % (r["gcd_type"], r["n_images_25_classes"],
                                    r["n_images_18_f2_classes"],
                                    r["collision_group_sizes_25"][:4]))
    print("refinement:", refinement_ok, "tower nfrob==zeta types:", tower_ok)
    print("first merge distribution (25 classes):", hist_first(fm25))
    print("first merge distribution (18 F2 classes):", hist_first(fm18))
    print("first merge distribution (36 forms):", hist_first(fm36))
    print("pairs already isospectral at q=2:", sum(1 for v in fm36.values() if v == 1))
    print("checks:", out["checks"])
    assert all(out["checks"].values()), [k for k, v in out["checks"].items() if not v]
    return out


if __name__ == "__main__":
    main()
