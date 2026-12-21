"""make_solution.py -- turn a list of point ids into the solution file format that
verify_solution.py consumes (ids + their coordinates).

Usage: python make_solution.py ids.txt out.json        (ids: one per line or comma list)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ids_path, out_path = sys.argv[1], sys.argv[2]
    geo = json.load(open(os.path.join(HERE, "data", "w3_7.json")))
    pts = [list(p) for p in geo["points"]]
    raw = open(ids_path).read().replace(",", " ").split()
    ids = sorted(set(int(x) for x in raw))
    json.dump(dict(points=ids,
                   coordinates={str(p): pts[p] for p in ids}),
              open(out_path, "w"))
    print(f"{out_path}: {len(ids)} points")


if __name__ == "__main__":
    main()
