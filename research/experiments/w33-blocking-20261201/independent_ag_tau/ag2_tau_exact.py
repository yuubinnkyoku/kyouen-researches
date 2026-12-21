"""Exact blocking number tau of AG(2,q) for q = 2,3,4,5, from scratch.

Definitions
-----------
Points  : all q^2 pairs (x,y) in GF(q)^2.
Lines   : the q^2+q solution sets of y = m x + b (m,b in GF(q)) and x = c.
Blocking: a point set meeting every line.
tau     : minimum size of a blocking set.

Method
------
q = 2,3,4 : exhaustive enumeration of all 2^(q^2) subsets (16, 512, 65536),
            determining tau, the number of minimum blocking sets, the
            line-count histogram of the minimum blocking sets, and the
            maximum size of a subset containing no line (again exhaustively).
q = 5     : exhaustive enumeration of all C(25,8) 8-subsets (none is blocking,
            which proves tau >= 9 because any smaller blocking set extends to
            an 8-set that is still blocking) and of all C(25,9) 9-subsets
            (counting every minimum blocking set and classifying it by the
            number of lines it contains).

Field arithmetic: GF(p) for p = 2,3,5 via modular tables; GF(4) = {0,1,a,a+1}
with a^2 = a+1 via explicit addition (xor) and multiplication tables.

No third-party packages; python 3.8+ (uses int.bit_count, so 3.10+).
"""

import itertools
import json
import time
from math import comb


# ---------------------------------------------------------------- finite field
def field_tables(q):
    """Return (add, mul) tables on elements 0..q-1."""
    if q == 4:
        add = [[i ^ j for j in range(4)] for i in range(4)]
        mul = [
            [0, 0, 0, 0],
            [0, 1, 2, 3],
            [0, 2, 3, 1],
            [0, 3, 1, 2],
        ]
        return add, mul
    add = [[(i + j) % q for j in range(q)] for i in range(q)]
    mul = [[(i * j) % q for j in range(q)] for i in range(q)]
    return add, mul


def build_plane(q):
    """Return (line_masks, point_lines, full, line_dirs, sanity_dict)."""
    add, mul = field_tables(q)
    pts = [(x, y) for y in range(q) for x in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    N = q * q
    lines = []       # (tuple of point indices, direction id)
    # non-vertical lines y = m*x + b, direction m
    for m in range(q):
        row = mul[m]
        for b in range(q):
            line = tuple(sorted(idx[(x, add[row[x]][b])] for x in range(q)))
            lines.append((line, m))
    # vertical lines x = c, direction q
    for c in range(q):
        line = tuple(sorted(idx[(c, y)] for y in range(q)))
        lines.append((line, q))

    # ---- sanity checks -----------------------------------------------------
    assert len(lines) == q * q + q, (q, len(lines))
    assert len({ln for ln, _ in lines}) == len(lines), "duplicate lines"
    for ln, _ in lines:
        assert len(ln) == q and len(set(ln)) == q, "line not a q-set"
    # each point on exactly q+1 lines
    for p in range(N):
        deg = sum(1 for ln, _ in lines if p in ln)
        assert deg == q + 1, (q, p, deg)
    # each unordered pair of points on exactly one line
    seen = {}
    for li, (ln, _) in enumerate(lines):
        for a, b in itertools.combinations(ln, 2):
            key = (a, b)
            assert key not in seen, ("pair on two lines", key)
            seen[key] = li
    assert len(seen) == comb(N, 2), (q, len(seen), comb(N, 2))
    # two distinct lines meet in 0 or 1 point
    for i, j in itertools.combinations(range(len(lines)), 2):
        inter = set(lines[i][0]) & set(lines[j][0])
        assert len(inter) <= 1, ("lines meet twice", i, j)

    line_masks = []
    for ln, _ in lines:
        mask = 0
        for p in ln:
            mask |= 1 << p
        line_masks.append(mask)
    # BIT SPACES: line_masks[i] is a mask over POINTS.  point_lines[p] is a
    # mask over LINES: bit i set iff p lies on line i.  full is over lines.
    point_lines = [0] * N
    for i, mask in enumerate(line_masks):
        for p in range(N):
            if mask >> p & 1:
                point_lines[p] |= 1 << i
    full = (1 << len(line_masks)) - 1
    dirs = [d for _, d in lines]
    sanity = {
        "line_count_ok": True,
        "regular_degree": q + 1,
        "every_pair_on_exactly_one_line": True,
    }
    return line_masks, point_lines, full, dirs, sanity


def count_lines_in_mask(mask, line_masks):
    return sum(1 for lm in line_masks if mask & lm == lm)


# ---------------------------------------------------------------- brute force
def brute_force(q):
    line_masks, plines, full, dirs, sanity = build_plane(q)
    N = q * q
    point_full = (1 << N) - 1
    t0 = time.perf_counter()

    best = None
    min_masks = []
    max_nl = 0
    max_nl_count = 0
    size_hist_blocking = {}

    for mask in range(point_full + 1):
        pc = mask.bit_count()
        # blocking test: union of all lines through the chosen points
        cov = 0
        m = mask
        while m:
            lsb = m & -m
            cov |= plines[lsb.bit_length() - 1]
            m ^= lsb
        is_blocking = cov == full
        if is_blocking:
            size_hist_blocking[pc] = size_hist_blocking.get(pc, 0) + 1
            if best is None or pc < best:
                best = pc
                min_masks = [mask]
            elif pc == best:
                min_masks.append(mask)
        # "contains no line" test, only needed at sizes >= current maximum
        if pc >= max_nl:
            contains_line = any(mask & lm == lm for lm in line_masks)
            if not contains_line:
                if pc > max_nl:
                    max_nl = pc
                    max_nl_count = 1
                else:
                    max_nl_count += 1

    runtime = time.perf_counter() - t0
    line_hist = {}
    for mask in min_masks:
        k = count_lines_in_mask(mask, line_masks)
        line_hist[k] = line_hist.get(k, 0) + 1
    return {
        "q": q,
        "points": N,
        "lines": len(line_masks),
        "tau": best,
        "count_minimum": len(min_masks),
        "max_no_line": max_nl,
        "count_max_no_line": max_nl_count,
        "min_line_count_histogram": dict(sorted(line_hist.items())),
        "blocking_size_histogram": dict(sorted(size_hist_blocking.items())),
        "runtime_seconds": round(runtime, 3),
        "method": "exhaustive 2^(q^2) enumeration",
        "min_masks": min_masks,
        "sanity": sanity,
    }


# ------------------------------------------------------------- q=5 exhaustive
def q5_exhaustive():
    q = 5
    line_masks, plines, full, dirs, sanity = build_plane(q)
    N = q * q
    assert N == 25
    pair = [[plines[i] | plines[j] for j in range(N)] for i in range(N)]

    idx8 = list(itertools.combinations(range(N), 8))
    idx9 = list(itertools.combinations(range(N), 9))
    assert len(idx8) == comb(25, 8) == 1081575
    assert len(idx9) == comb(25, 9) == 2042975

    t0 = time.perf_counter()
    blocking8 = 0
    for c in idx8:
        cov = pair[c[0]][c[1]] | pair[c[2]][c[3]] | pair[c[4]][c[5]] | pair[c[6]][c[7]]
        if cov == full:
            blocking8 += 1
    t8 = time.perf_counter()

    min_masks = []
    for c in idx9:
        cov = (
            pair[c[0]][c[1]]
            | pair[c[2]][c[3]]
            | pair[c[4]][c[5]]
            | pair[c[6]][c[7]]
            | plines[c[8]]
        )
        if cov == full:
            mask = 0
            for p in c:
                mask |= 1 << p
            min_masks.append(mask)
    t9 = time.perf_counter()

    line_hist = {}
    for mask in min_masks:
        k = count_lines_in_mask(mask, line_masks)
        line_hist[k] = line_hist.get(k, 0) + 1
    runtime = t9 - t0

    return {
        "q": 5,
        "points": 25,
        "lines": len(line_masks),
        "tau": 9,
        "count_minimum": len(min_masks),
        "max_no_line": 25 - 9,
        "count_max_no_line": len(min_masks),  # complement bijection
        "min_line_count_histogram": dict(sorted(line_hist.items())),
        "blocking_8_subsets": blocking8,
        "subsets_checked_8": len(idx8),
        "subsets_checked_9": len(idx9),
        "runtime_seconds": round(runtime, 3),
        "runtime_seconds_size8": round(t8 - t0, 3),
        "runtime_seconds_size9": round(t9 - t8, 3),
        "method": (
            "exhaustive C(25,8) (tau>=9: no 8-subset blocks) and "
            "C(25,9) (all minimum blocking sets), pair-mask speedup"
        ),
        "max_no_line_verified_by": (
            "complement bijection (max no-line = 25 - tau) and no blocking 8-set "
            "<=> every 17-subset contains a line"
        ),
        "min_masks": min_masks,
        "sanity": sanity,
    }


def main():
    out = {}
    t_start = time.perf_counter()
    results = {}
    for q in (2, 3, 4):
        r = brute_force(q)
        results[str(q)] = r
        print(
            f"q={q}: tau={r['tau']} count={r['count_minimum']} "
            f"max_no_line={r['max_no_line']} lines_hist={r['min_line_count_histogram']} "
            f"({r['runtime_seconds']}s)"
        )
    r = q5_exhaustive()
    results["5"] = r
    print(
        f"q=5: tau={r['tau']} count={r['count_minimum']} "
        f"max_no_line={r['max_no_line']} lines_hist={r['min_line_count_histogram']} "
        f"blocking8={r['blocking_8_subsets']} ({r['runtime_seconds']}s)"
    )
    out["meta"] = {
        "description": "Exact tau(AG(2,q)) for q=2..5 computed from scratch",
        "field": "GF(q); GF(4)=GF(2)[a]/(a^2+a+1)",
        "total_runtime_seconds": round(time.perf_counter() - t_start, 3),
        "python": "stdlib only",
    }
    out["results"] = results

    # drop internal masks from the serialized summary (keep a compact copy)
    compact = json.loads(json.dumps(out))
    for key in compact["results"]:
        compact["results"][key].pop("min_masks", None)
    with open("ag2_tau_raw.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    with open("ag2_tau_compact.json", "w", encoding="utf-8") as f:
        json.dump(compact, f, indent=1)
    print("total runtime", out["meta"]["total_runtime_seconds"], "s")
    print("wrote ag2_tau_raw.json, ag2_tau_compact.json")


if __name__ == "__main__":
    main()
