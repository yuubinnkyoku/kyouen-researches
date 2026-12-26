"""Independent verification of 12 second-wave covers found by closure_switching.py."""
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
            if line.strip():
                out.append(int(line.strip(), 16))
    return out


def main():
    known = set(load_list(HERE / "known27480_masks.txt.gz"))
    new = set(load_list(HERE / "new1670_masks.txt.gz"))
    base = {int(r["mask_hex"], 16) for r in json.load(open(HERE / "trade_switch_outside.json"))}
    recs = json.load(open(HERE / "closure_extra_covers.json"))
    geo = json.load(open(ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"))
    lines = [tuple(L) for L in geo["lines"]]
    sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))
    import orbit_search
    assert [tuple(sorted(L)) for L in lines] == [tuple(sorted(L)) for L in orbit_search.wplane.build(7)["iso_lines"]]
    trades = {}
    with gzip.open(HERE / "distinct_trades.jsonl.gz", "rt") as f:
        for line in f:
            t = json.loads(line)
            trades[t["trade_id"]] = t

    def inc(mask):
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
        return n, tuple(c)

    verified = []
    bad = 0
    for rec in recs:
        m = int(rec["mask_hex"], 16)
        src = int(rec["source_mask_hex"], 16)
        assert src in base
        t = trades[rec["trade_id"]]
        p, n = int(t["p_mask_hex"], 16), int(t["n_mask_hex"], 16)
        assert p.bit_count() == n.bit_count() == t["size"] and not (p & n)
        pc, nc = inc(p), inc(n)
        assert pc == nc and pc[0] == t["size"]
        assert inc(src) == (200, (4,) * 400)
        # determine applicable orientation
        if (src & p) == p and not (src & n):
            c, d = p, n
        elif (src & n) == n and not (src & p):
            c, d = n, p
        else:
            raise AssertionError("not applicable")
        tgt = src ^ (p | n)
        assert tgt == m
        n2, loads = inc(tgt)
        ok = n2 == 200 and loads == (4,) * 400 and tgt not in (known | new | base)
        if not ok:
            bad += 1
        verified.append({"mask_hex": rec["mask_hex"], "trade_id": rec["trade_id"], "trade_size": t["size"],
                         "source_mask_hex": rec["source_mask_hex"], "size": n2, "loads_all4": loads == (4,) * 400,
                         "not_in_known27480_new1670_or_base162": tgt not in (known | new | base)})
    out = {int(r["mask_hex"], 16) for r in recs}
    assert len(out) == len(recs) == 12
    summary = {"extra_count": len(out), "verified_bad": bad, "all_loads4": all(v["loads_all4"] for v in verified),
               "all_outside_known_new_base162": all(v["not_in_known27480_new1670_or_base162"] for v in verified),
               "complement_closed": all((FULL ^ m) in out for m in out),
               "complement_pairs": sum(1 for m in out if (FULL ^ m) in out) // 2,
               "trade_size_hist": dict(Counter(v["trade_size"] for v in verified)),
               "trade_id_age_hist": dict(Counter("a24_new_pair_trade" if v["trade_id"] >= 2955 else "existing" for v in verified))}
    print(json.dumps(summary, indent=1))
    json.dump({"summary": summary, "records": verified}, open(HERE / "closure_extra_verified.json", "w"), indent=1)
    assert bad == 0


if __name__ == "__main__":
    main()
