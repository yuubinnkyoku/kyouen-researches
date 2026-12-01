"""INDEPENDENT verifier: re-parses the raw board text from scratch (no k5core import of
its tables) and checks a candidate point set directly against the raw line rows.

Checks:
  1. raw board sanity: 400 rows x 8 distinct entries, entry range 0..399;
  2. point degrees: every point index occurs in exactly 8 rows (so point->line is 8-regular);
  3. every unordered pair of points is on AT MOST one row (line system is a partial linear
     space; needed for the counting identity sum_L c_L = 8|S| to be meaningful);
  4. direct per-row count  c_L = #(row L entries in S)  ->  max c_L <= 5 and histogram;
  5. cross-check: the same counts computed through the inverted point->lines table;
  6. identity check  sum_L (5 - c_L) = 2000 - 8|S|  (holds identically; recorded as audit).
"""
import json
import sys


def raw_board(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            vals = [int(x) for x in ln.split()]
            if len(vals) != 8:
                continue
            rows.append(vals)
    return rows


def verify(rows, S, do_pairs=True):
    S = set(int(x) for x in S)
    rep = {}
    rep["npoints_in_rows"] = len(set(p for r in rows for p in r))
    rep["nlines"] = len(rows)
    assert len(rows) == 400, len(rows)
    for r in rows:
        assert len(r) == 8 and len(set(r)) == 8, r
        assert all(0 <= p < 400 for p in r)
    deg = [0] * 400
    for r in rows:
        for p in r:
            deg[p] += 1
    rep["point_degrees"] = sorted(set(deg))
    rep["distinct_lines"] = len(set(tuple(sorted(r)) for r in rows))
    # pair uniqueness
    if do_pairs:
        seen = {}
        bad = 0
        for li, r in enumerate(rows):
            for a in range(8):
                for b in range(a + 1, 8):
                    k = (r[a], r[b]) if r[a] < r[b] else (r[b], r[a])
                    if k in seen:
                        bad += 1
                    seen[k] = li
        rep["duplicate_collinear_pairs"] = bad
        rep["collinear_pairs"] = len(seen)
    # direct raw counts
    c = [0] * 400
    for li, r in enumerate(rows):
        k = 0
        for p in r:
            if p in S:
                k += 1
        c[li] = k
    hist = {}
    for v in c:
        hist[v] = hist.get(v, 0) + 1
    rep["size"] = len(S)
    rep["line_hist"] = dict(sorted(hist.items()))
    rep["max_line_count"] = max(c)
    rep["min_line_count"] = min(c)
    rep["is_5_safe"] = max(c) <= 5
    rep["excess_over_5"] = sum(max(0, v - 5) for v in c)
    rep["deficit_from_5"] = sum(max(0, 5 - v) for v in c)
    rep["identity_2000_minus_8n"] = 2000 - 8 * len(S)
    rep["identity_holds"] = rep["deficit_from_5"] + rep["excess_over_5"] == rep["identity_2000_minus_8n"]
    # cross-check via inverted table
    inc = [[] for _ in range(400)]
    for li, r in enumerate(rows):
        for p in r:
            inc[p].append(li)
    c2 = [0] * 400
    for p in S:
        for li in inc[p]:
            c2[li] += 1
    rep["inverse_table_matches"] = c2 == c
    # complement view: B = complement, min line count
    B = set(range(400)) - S
    cb = [0] * 400
    for li, r in enumerate(rows):
        cb[li] = sum(1 for p in r if p in B)
    rep["complement_size"] = len(B)
    rep["complement_min_line"] = min(cb)
    rep["complement_is_3fold_blocking"] = min(cb) >= 3
    rep["complement_line_hist"] = {}
    for v in cb:
        rep["complement_line_hist"][v] = rep["complement_line_hist"].get(v, 0) + 1
    rep["complement_line_hist"] = dict(sorted(rep["complement_line_hist"].items()))
    # 250-extension test: q outside S can be added iff all 8 lines through q have count <= 4
    ext = [q for q in range(400) if q not in S and all(c[li] <= 4 for li in inc[q])]
    rep["outside_points_addable"] = len(ext)
    rep["extendable_to_250"] = bool(ext)
    rep["extendable_points"] = ext
    rep["is_maximal"] = not ext
    return rep


if __name__ == "__main__":
    board = ("C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/"
             "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt")
    rows = raw_board(board)
    path = sys.argv[1]
    with open(path, "r", encoding="utf-8") as f:
        d = json.load(f)
    pts = d["points"] if isinstance(d, dict) else d
    rep = verify(rows, pts)
    print(json.dumps(rep, indent=1))
    out = path.replace(".json", "_verify.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(dict(source=path, points=sorted(int(x) for x in pts), report=rep), f, indent=1)
    print("wrote", out)
