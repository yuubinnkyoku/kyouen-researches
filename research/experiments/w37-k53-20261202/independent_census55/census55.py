"""EXACT census of the 55-point double-pencil blocking sets of W(3,7).

Construction (K1483 double-pencil theorem, verified structurally in structure_check.py):
for a collinear pair (x,y) with L = xy, D = perp(x) u perp(y), U = perp(x)\\L,
W = perp(y)\\L, the U-W collinearity graph is 7 disjoint K_{7,7} with sides U_t, W_t
(t = 0..6), and the minimum blocking sets inside D are

    S(T) = (L \\ {x,y}) u (U_{t in T} U_t) u (U_{t not in T} W_t),  1 <= |T| <= 6,

126 sets of 55 points per pair.  All 11200 unordered collinear pairs x 126 =
1,411,200 sets are built as 400-bit integer masks, deduplicated globally, and every
distinct set is checked against all 400 lines (histogram of line intersections; a
zero entry would mean "not blocking").

Output: census55.json (counts, multiplicity and histogram distributions, a few
examples, SHA-256 of the sorted distinct-mask list).  No raw set list is stored.
"""
import hashlib
import json
import multiprocessing as mp
import time
from pathlib import Path

from w37_model import Model, attach_line_of_pair, collinear_pairs, components_of

HERE = Path(__file__).resolve().parent
NWORK = 4
CHUNK = 20000
_LINE = None          # filled in each worker by _init


def _init(line_masks):
    global _LINE
    _LINE = line_masks


def _profiles(chunk):
    """Line-intersection histogram of every (mask, multiplicity) in chunk."""
    LINE = _LINE
    out = {}
    for mask, mi in chunk:
        bs = bytes((mask & z).bit_count() for z in LINE)
        prof = tuple((k, bs.count(k)) for k in (1, 2, 3, 4, 5, 6, 7, 8) if bs.count(k))
        if bs.count(0):
            prof = ("NOT_BLOCKING", prof)
        e = out.get(prof)
        if e is None:
            out[prof] = [1, {mi: 1}, mask]
        else:
            e[0] += 1
            e[1][mi] = e[1].get(mi, 0) + 1
    return out


def main():
    t0 = time.time()
    m = attach_line_of_pair(Model())
    pairs = collinear_pairs(m)
    V, B = m.v, m.b
    LINE = m.line_masks

    # ---------------- phase A: build the 1,411,200 sets and deduplicate ----------
    rec = {}                      # mask -> [multiplicity, last_pair_id, #distinct_pairs]
    pair_ok = bad_size = 0
    t1 = time.time()
    for pid, (x, y) in enumerate(pairs):
        L = m.lines[m.line_of_pair(x, y)]
        Lset = set(L)
        base = 0
        for z in Lset - {x, y}:
            base |= 1 << z
        comps = components_of(m.perp[x] - Lset, m.perp[y] - Lset, m.adj)
        assert len(comps) == 7
        mu, mw = [], []
        for Ut, Wt in comps:
            a = b = 0
            for z in Ut:
                a |= 1 << z
            for z in Wt:
                b |= 1 << z
            mu.append(a)
            mw.append(b)
        usum = [0] * 128
        wsum = [0] * 128
        for T in range(1, 128):
            lb = T & (-T)
            i = lb.bit_length() - 1
            usum[T] = usum[T ^ lb] | mu[i]
            wsum[T] = wsum[T ^ lb] | mw[i]
        local = set()
        for T in range(1, 127):
            mask = base | usum[T] | wsum[127 ^ T]
            if mask.bit_count() != 55:
                bad_size += 1
            local.add(mask)
            r = rec.get(mask)
            if r is None:
                rec[mask] = [1, pid, 1]
            else:
                r[0] += 1
                if r[1] != pid:
                    r[1] = pid
                    r[2] += 1
        if len(local) == 126:
            pair_ok += 1
    tA = round(time.time() - t1, 1)
    print(f"[A] triples=11200*126={len(pairs) * 126} distinct={len(rec)} "
          f"bad_size={bad_size} pairs_ok={pair_ok} ({tA}s)", flush=True)

    mult, npairs_hist = {}, {}
    for mask, (mi, _last, np_i) in rec.items():
        mult[mi] = mult.get(mi, 0) + 1
        npairs_hist[np_i] = npairs_hist.get(np_i, 0) + 1

    res = {
        "board": "W(3,7) = GQ(7,7), 400 points, 400 lines, 8 points/line, srg(400,56,6,8)",
        "construction": "S(T) = (L\\{x,y}) u U_{t in T} U_t u W_{t not in T} W_t, 1<=|T|<=6",
        "pairs": len(pairs), "T_per_pair": 126,
        "triples_built": len(pairs) * 126,
        "bad_size": bad_size,
        "pairs_with_126_distinct_sets": pair_ok,
        "distinct_sets": len(rec),
        "multiplicity_distribution": {str(k): mult[k] for k in sorted(mult)},
        "sum_over_sets_of_multiplicity": sum(k * v for k, v in mult.items()),
        "identity_sum_mult_equals_11200x126": sum(k * v for k, v in mult.items()) == len(pairs) * 126,
        "distinct_producing_pairs_per_set": {str(k): npairs_hist[k] for k in sorted(npairs_hist)},
        "timing_s": {"phaseA": tA},
    }

    # ---------------- phase B: histogram of every distinct set (4 processes) ----
    t2 = time.time()
    items = [(mask, r[0]) for mask, r in rec.items()]
    chunks = [items[i:i + CHUNK] for i in range(0, len(items), CHUNK)]
    agg = {}
    if len(chunks) <= 1:
        _init(LINE)
        parts = [_profiles(c) for c in chunks]
    else:
        ctx = mp.get_context("spawn")
        with ctx.Pool(NWORK, initializer=_init, initargs=(LINE,)) as pool:
            parts = pool.map(_profiles, chunks, chunksize=1)
    for d in parts:
        for k, (n, brk, sample) in d.items():
            a = agg.get(k)
            if a is None:
                agg[k] = [n, dict(brk), sample]
            else:
                a[0] += n
                for mkey, c in brk.items():
                    a[1][mkey] = a[1].get(mkey, 0) + c
    res["timing_s"]["phaseB"] = round(time.time() - t2, 1)
    notblocking = sum(v[0] for k, v in agg.items() if k and k[0] == "NOT_BLOCKING")
    res["non_blocking_sets"] = notblocking
    res["sets_meeting_all_400_lines"] = len(rec) - notblocking

    classes = []
    for p in sorted(agg, key=lambda k: -agg[k][0]):
        n, brk, _sample = agg[p]
        body = p if p and p[0] != "NOT_BLOCKING" else p[1]
        E = sum(k * (k - 1) // 2 * c for k, c in body)
        classes.append({
            "line_histogram": {str(k): c for k, c in body},
            "num_distinct_sets": n,
            "E_collinear_pairs_in_set": E,
            "multiplicity_breakdown": {str(k): brk[k] for k in sorted(brk)},
            "_sample_mask": _sample,
        })
    res["line_histogram_classes"] = classes

    # ---------------- examples: one per class ---------------------------------
    # a producing pair must contain L\{x,y}; that is a cheap 6-bit test per pair.
    examples = []
    for p in sorted(agg, key=lambda k: -agg[k][0]):
        n, brk, mask = agg[p]
        body = p if p and p[0] != "NOT_BLOCKING" else p[1]
        mi, _last, np_i = rec[mask]
        recs = []
        for pid, (x, y) in enumerate(pairs):
            L = m.lines[m.line_of_pair(x, y)]
            base = 0
            for z in set(L) - {x, y}:
                base |= 1 << z
            if base & mask != base:
                continue
            comps = components_of(m.perp[x] - set(L), m.perp[y] - set(L), m.adj)
            T = 0
            for t, (Ut, _Wt) in enumerate(comps):
                if all((mask >> z) & 1 for z in Ut):
                    T |= 1 << t
            recs.append({"x": x, "y": y, "T": [t for t in range(7) if (T >> t) & 1]})
        examples.append({
            "line_histogram": {str(k): c for k, c in body},
            "multiplicity": mi, "distinct_producing_pairs": np_i,
            "points": [z for z in range(V) if (mask >> z) & 1],
            "mask_hex": format(mask, "x"),
            "producing_records": recs[:8],
        })
    res["examples"] = examples
    for c in classes:
        c.pop("_sample_mask", None)

    # ---------------- SHA-256 of the sorted distinct masks ---------------------
    h = hashlib.sha256()
    for mask in sorted(rec):
        h.update(mask.to_bytes(50, "big"))
    res["sha256_sorted_masks"] = h.hexdigest()
    res["sha256_format"] = ("sha256 over the concatenation of the sorted distinct 400-bit "
                            "masks, each 50 bytes big-endian, ascending integer order")
    res["timing_s"]["total"] = round(time.time() - t0, 1)
    res["scope"] = ("double-pencil type only: all 55-point blocking sets of the form S(T) "
                    "for all 11200 collinear pairs and all 126 admissible T. No claim about "
                    "55-point blocking sets of any other type.")
    out = HERE / "census55.json"
    json.dump(res, open(out, "w", encoding="utf-8"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "examples"}, indent=1))
    print("wrote", out)


if __name__ == "__main__":
    main()
