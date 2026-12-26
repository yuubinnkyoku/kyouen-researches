"""Independent verification of outside-catalog m4 covers obtained by applying
stage-B component trades to stage-B covers (src known27480 U new1670).
Reconstructs everything from tracked/raw masks and geometry, no imports of the
discovery scripts' logic.
"""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FULL = (1 << 400) - 1


def load_list(path):
    out = []
    with gzip.open(path, "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                out.append(int(s, 16))
    return out


def main():
    t0 = time.time()
    known = load_list(HERE / "known27480_masks.txt.gz")
    new = load_list(HERE / "new1670_masks.txt.gz")
    known_set, new_set = set(known), set(new)
    catalog = known_set | new_set
    geo = json.load(open(ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"))
    lines = [tuple(L) for L in geo["lines"]]
    # independent wplane equality
    sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))
    import orbit_search
    wl = [tuple(sorted(L)) for L in orbit_search.wplane.build(7)["iso_lines"]]
    assert [tuple(sorted(L)) for L in lines] == wl
    trades = {}
    with gzip.open(HERE / "distinct_trades.jsonl.gz", "rt") as f:
        for line in f:
            t = json.loads(line)
            trades[t["trade_id"]] = t
    recs = json.load(open(HERE / "trade_switch_outside.json"))
    cache = {}

    def inc(mask):
        if mask in cache:
            return cache[mask]
        c = [0] * 400
        n = 0
        x = mask
        while x:
            lsb = x & -x
            i = lsb.bit_length() - 1
            x ^= lsb
            n += 1
            for p in lines[i]:
                c[p] += 1
        cache[mask] = (n, tuple(c))
        return cache[mask]

    verified = []
    bad = 0
    for rec in recs:
        m = int(rec["mask_hex"], 16)
        t = trades[rec["trade_id"]]
        p = int(t["p_mask_hex"], 16)
        n = int(t["n_mask_hex"], 16)
        sz = t["size"]
        assert p.bit_count() == n.bit_count() == sz and p & n == 0
        pn, pc = inc(p)
        nn, nc = inc(n)
        assert pn == nn == sz and pc == nc and max(pc) <= 4
        assert pc != (0,) * 400
        sources = known if rec["source_kind"] == "known" else new
        src = sources[rec["source_index"]]
        assert src.bit_count() == 200 and inc(src)[1] == (4,) * 400
        assert f"{src:x}" == rec["source_mask_hex"]
        if rec["side_contained"] == "p":
            C, D = p, n
        else:
            C, D = n, p
        assert (src & C) == C and (src & D) == 0
        tgt = src ^ (p | n)
        assert tgt == m
        assert (tgt & C) == 0 and (tgt & D) == D
        tn, tc = inc(tgt)
        ok = tn == 200 and tc == (4,) * 400 and tgt not in catalog
        # derived from valid incidence: tgt load = src load - C + D = 4 - C_inc + D_inc = 4
        if not ok:
            bad += 1
        verified.append({"mask_hex": rec["mask_hex"], "size": tgt.bit_count(), "loads_all4": tc == (4,) * 400,
                         "not_in_known27480_or_new1670": tgt not in catalog, "trade_id": rec["trade_id"],
                         "trade_size": sz, "incidence_equal": pc == nc})
    out_set = {int(r["mask_hex"], 16) for r in recs}
    assert len(out_set) == len(recs)
    summary = {"outside_catalog_distinct": len(out_set), "verified_bad": bad,
               "all_loads4": all(v["loads_all4"] for v in verified),
               "all_not_in_catalog": all(v["not_in_known27480_or_new1670"] for v in verified),
               "complement_closed": all((FULL ^ m) in out_set for m in out_set),
               "complement_pairs": sum(1 for m in out_set if (FULL ^ m) in out_set) // 2,
               "trade_size_hist": dict(sorted(Counter(r["trade_size"] for r in recs).items())),
               "source_kind_hist": dict(Counter(r["source_kind"] for r in recs)),
               "seconds": round(time.time() - t0, 2)}
    print(json.dumps(summary, indent=1))
    json.dump({"summary": summary, "records": verified}, open(HERE / "trade_switch_outside_verified.json", "w"), indent=1)
    assert bad == 0


if __name__ == "__main__":
    main()
