"""Board-level extraction from independent_misc / _planes / _small_designs."""
import json

BASE = r"research/experiments/cis-constant-intersection-20261201/"


def dump_boards(path, key="boards"):
    o = json.load(open(BASE + path, encoding="utf8"))
    print("#" * 80)
    print(path, "top keys:", list(o.keys()))
    boards = o[key]
    if isinstance(boards, dict):
        boards = list(boards.values())
    for b in boards:
        print("=" * 70)
        for k, v in b.items():
            if isinstance(v, dict) and k != "per_t":
                items = {kk: vv for kk, vv in v.items() if not isinstance(vv, (dict, list))}
                print(f"  {k}: {json.dumps(items, ensure_ascii=False)[:500]}")
                # nested one more level (e.g. comparison dicts)
                for kk, vv in v.items():
                    if isinstance(vv, dict):
                        sub = {a: c for a, c in vv.items() if not isinstance(c, (dict, list))}
                        if sub:
                            print(f"    {kk}: {json.dumps(sub, ensure_ascii=False)[:300]}")
            elif isinstance(v, dict):
                # per_t: summarise counts
                summ = {}
                for tk, tv in v.items():
                    if isinstance(tv, dict):
                        summ[tk] = {a: tv.get(a) for a in ("t", "count", "count_solutions",
                                                           "n_solutions", "consistent", "dim",
                                                           "rank", "size") if a in tv}
                print(f"  per_t: {json.dumps(summ, ensure_ascii=False)[:1200]}")
            elif isinstance(v, list) and len(v) < 20:
                print(f"  {k} = {v}")
            elif isinstance(v, list):
                print(f"  {k}: [list {len(v)}] {repr(v)[:150]}")
            else:
                print(f"  {k} = {v!r}")


dump_boards("independent_misc/result.json")
dump_boards("independent_small_designs/result.json")
dump_boards("independent_planes/result.json")
