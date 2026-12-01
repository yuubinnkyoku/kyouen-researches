"""Independent verifier: reads the raw board file + solution files, checks
m-ovoid property line by line, and (for partitions) disjointness + coverage."""
import sys, os, itertools

HERE = os.path.dirname(os.path.abspath(__file__))


def load_board(path):
    toks = open(path).read().split()
    np_, nl_ = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    assert len(vals) == nl_ * 8, (len(vals), nl_ * 8)
    lines = [vals[i * 8:(i + 1) * 8] for i in range(nl_)]
    return np_, nl_, lines


def check_sets(sets, m, np_, nl_, lines, label=""):
    """sets: dict name -> list of point ids."""
    out = {"label": label, "m": m, "n_parts": len(sets)}
    ok_all = True
    for name, S in sets.items():
        Sset = set(S)
        sizes = [sum(1 for p in L if p in Sset) for L in lines]
        hist = {}
        for s in sizes:
            hist[s] = hist.get(s, 0) + 1
        bad = [i for i, s in enumerate(sizes) if s != m]
        ok = (len(bad) == 0)
        out[name] = {"size": len(Sset), "distinct": len(Sset) == len(S),
                     "hist": hist, "n_bad": len(bad), "bad_first": bad[:10], "ok": ok}
        ok_all &= ok
        print(f"{label} {name}: |S|={len(Sset)} hist={hist} bad={len(bad)} "
              f"{'OK' if ok else 'FAIL'}")
    names = list(sets)
    if len(names) > 1:
        union = set()
        disj = True
        for i, a in enumerate(names):
            for b2 in names[i + 1:]:
                inter = set(sets[a]) & set(sets[b2])
                if inter:
                    disj = False
                    print(f"  OVERLAP {a}&{b2}: {len(inter)}")
            union |= set(sets[a])
        out["disjoint"] = disj
        out["union_size"] = len(union)
        out["covers_all"] = len(union) == np_
        print(f"  disjoint={disj} union={len(union)} covers_all={len(union)==np_}")
        ok_all &= disj and len(union) == np_
    out["all_ok"] = ok_all
    return out


if __name__ == "__main__":
    import json
    np_, nl_, lines = load_board(os.path.join(HERE, "board_w37.txt"))
    print(f"board: {np_} points, {nl_} lines, 8 per line")
    # GQ invariants: each point on 8 lines
    cnt = [0] * np_
    for L in lines:
        assert len(set(L)) == 8
        for p in L:
            cnt[p] += 1
    print("lines per point:", sorted(set(cnt)))
    pairs = {}
    dup = 0
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            if (a, b) in pairs:
                dup += 1
            pairs[(a, b)] = 1
    print("collinear pairs:", len(pairs), "duplicates:", dup,
          "(expect 11200 = 400*28, dup 0)")
    files = sys.argv[1:]
    sets = {}
    for f in files:
        ids = [int(x) for x in open(f).read().split()]
        sets[os.path.basename(f)] = ids
    if sets:
        m = int(os.environ.get("M", "2"))
        res = check_sets(sets, m, np_, nl_, lines, "verify")
        json.dump(res, open(os.path.join(HERE, os.environ.get("REPORT", "verify_report.json")), "w"), indent=1)
