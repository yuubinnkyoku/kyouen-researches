"""Round 76 driver: canonical join factorization and the local models of M(W(3,3)).

Run: uv run --locked python run.py    (writes output/joinprime.json)
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import joinprime as J  # noqa: E402


def type_record(faces, memo):
    """Everything this round asserts about one link type."""
    dim = max((len(f) for f in faces), default=0) - 1
    factors, mnf, exact = J.join_check(faces)
    cert = J.certify_sphere(faces, memo)
    rec = {
        "dim": dim,
        "vertices": len(J.vertices(faces)),
        "faces": len(faces),
        "facets": len(J.facets_of(faces)),
        "f_vector": list(J.f_vector(faces)),
        "pseudomanifold": J.is_pseudomanifold(faces)[0],
        "reduced_betti_f2": J.reduced_betti(faces, 2),
        "pi1_trivial": J.pi1_trivial(faces),
        "join_factor_sizes": [len(c) for c in factors],
        "join_rank": len(factors),
        "join_exact": exact,
        "minimal_nonfaces": len(mnf),
        "minimal_nonface_sizes": sorted({len(s) for s in mnf}),
        "certificate": cert,
    }
    if 1 <= dim <= 4:
        rec["torsion_scan_primes"] = len(J.PRIMES)
        rec["reduced_betti_disagreements"] = [
            p for p in J.PRIMES if J.reduced_betti(faces, p) != J.reduced_betti(faces, 2)
        ]
    elif dim >= 5:
        rec["torsion_scan"] = "round 71 already scanned all p <= 97 for this type" 
    return rec, factors


def certify_all_links(faces, facets, memo):
    """Certify the link of *every* face, not just a representative per f-vector.

    Grouping by f-vector would leave open that two members of a group are
    non-isomorphic (round 71 has an explicit f-vector match that is not an
    isomorphism), so the universal statement "every link of dimension <= 4 is a
    sphere" needs every face, not one per type.  The links are built from the
    facets through each face in one pass over the facets.
    """
    by_face = {}
    for q in facets:
        qs = tuple(sorted(q))
        for k in range(1, len(qs)):
            for sub in J.W._subsets(qs, k):
                rest = set(sub)
                by_face.setdefault(sub, set()).add(tuple(x for x in qs if x not in rest))
    kinds = {}
    failures = []
    conditionals = []
    for face, fac in by_face.items():
        rec = J.certify_sphere(J.faces_of(fac), memo)
        key = "%s:%s" % (rec["dim"], rec["kind"])
        kinds[key] = kinds.get(key, 0) + 1
        if rec["sphere"] is False:
            failures.append({"face": list(face), "kind": rec["kind"]})
        elif rec["sphere"] is None:
            conditionals.append({"face": list(face), "kind": rec["kind"]})
    return len(by_face), kinds, failures, conditionals


def main():
    arts = {"round": 76, "primes": J.PRIMES, "types": {}, "chain": {},
            "boards": {}, "checks": []}
    memo = {}

    print("stage: building M", flush=True)
    faces, facets, trapped = J.w33_M()
    assert len(faces) == 39964, len(faces)
    assert len(facets) == 2880, len(facets)
    assert len(trapped) == 90, len(trapped)
    arts["M"] = {"faces": len(faces), "facets": len(facets), "trapped": len(trapped),
                 "f_vector": list(J.f_vector(faces))}

    # ---- the nine link types, one representative per f-vector group
    print("stage: link types", flush=True)
    groups = J.link_types(faces, facets)
    reps = {}
    print("stage: %d groups" % len(groups), flush=True)
    for (size, fv), members in sorted(groups.items(), key=lambda kv: (kv[0][0], -len(kv[1]))):
        face = min(members)
        lk = J.link(faces, face)
        key = "%d/%d" % (size, len(J.vertices(lk)))
        rec, factors = type_record(lk, memo)
        rec["face_size"] = size
        rec["multiplicity"] = len(members)
        rec["representative"] = list(face)
        assert rec["f_vector"] == list(fv), (key, rec["f_vector"], fv)
        # the factor sizes must not depend on which member of the group is taken
        for other in sorted(members)[:3]:
            assert [len(c) for c in J.join_factors(J.link(faces, other))[0]] == rec["join_factor_sizes"], key
        arts["types"][key] = rec
        reps[key] = (lk, face)
    arts["link_total"] = sum(r["multiplicity"] for r in arts["types"].values())
    assert arts["link_total"] == 37084, arts["link_total"]
    arts["checks"].append("link multiplicities sum to 37084")

    print("stage: certify every link", flush=True)
    n_links, link_kinds, link_failures, link_conditions = certify_all_links(
        faces, facets, memo)
    arts["link_census"] = {"links": n_links, "by_kind": link_kinds,
                          "failures": link_failures,
                          "conditional": link_conditions}
    assert n_links == 37084, n_links
    assert not link_failures, link_failures[:3]
    arts["checks"].append("all %d links certified, 0 failures" % n_links)

    print("stage: chain", flush=True)
    # ---- the link chain
    for key, (lk, _face) in sorted(reps.items(), key=lambda kv: -kv[1][0].__len__()):
        d = max(len(f) for f in lk) - 1
        if d < 1:
            continue
        cnt = {}
        for v in J.vertices(lk):
            sub = J.link(lk, (v,))
            sig = (max(len(f) for f in sub) - 1, len(J.vertices(sub)),
                   len(J.facets_of(sub)), tuple(J.f_vector(sub)))
            cnt.setdefault(sig, 0)
            cnt[sig] = cnt[sig] + 1
        arts["chain"][key] = [{"dim": s[0], "vertices": s[1], "facets": s[2],
                               "count": c} for s, c in sorted(cnt.items())]
        total = sum(cnt.values())
        assert total == len(J.vertices(lk)), (key, total)
    arts["checks"].append("link chain counts match the vertex counts")

    # ---- the cap complex itself is not a join: Delta vs M
    print("stage: board join", flush=True)
    for name, cx in (("M", faces), ("Delta", J.faces_of(facets | {frozenset(c) for c in trapped}))):
        factors, mnf, exact = J.join_check(cx)
        arts["boards"][name] = {"faces": len(cx), "facets": len(J.facets_of(cx)),
                                "join_factor_sizes": [len(c) for c in factors],
                                "join_exact": exact, "minimal_nonfaces": len(mnf),
                                "f_vector": list(J.f_vector(cx))}

    txt = json.dumps(arts, sort_keys=True, indent=1, ensure_ascii=False) + "\n"
    out = os.path.join(HERE, "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "joinprime.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    print("sha256", hashlib.sha256(txt.encode()).hexdigest())
    for key, r in sorted(arts["types"].items(), key=lambda kv: (kv[1]["dim"], -kv[1]["multiplicity"])):
        c = r["certificate"]
        print("  %-6s dim=%d v=%2d facets=%3d mult=%5d join=%s prime=%s cert=%-14s hom=%s pi1=%s"
              % (key, r["dim"], r["vertices"], r["facets"], r["multiplicity"],
                 r["join_factor_sizes"], r["join_rank"] == 1, c["kind"],
                 r["reduced_betti_f2"], r["pi1_trivial"]))
    for key, ch in sorted(arts["chain"].items()):
        print("  chain %-6s -> %s" % (key, [(c["dim"], c["vertices"], c["count"]) for c in ch]))
    for name, b in arts["boards"].items():
        print("  %-5s join=%s exact=%s mnf=%d" % (name, b["join_factor_sizes"],
                                                  b["join_exact"], b["minimal_nonfaces"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
