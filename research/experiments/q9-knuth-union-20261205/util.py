"""Cached construction of W(3,q) so that downstream scripts start in <1 s."""
import json
import os
import pickle
import time

import geom

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "output")


def load_W(q, force=False):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"W_q{q}.pkl")
    if os.path.exists(path) and not force:
        with open(path, "rb") as fh:
            d = pickle.load(fh)
    else:
        t0 = time.time()
        f, C, A, basis = geom.find_singer(q)
        W = geom.build_W(q, A)
        d = {
            "q": q, "pts": W["pts"], "lines": W["lines"], "inc": W["inc"],
            "line_key": W["line_key"], "A": A, "singer_poly": f,
            "singer_matrix": C, "build_seconds": round(time.time() - t0, 2),
        }
        with open(path, "wb") as fh:
            pickle.dump(d, fh)
    d["F"] = geom.field(q)
    d["pt_index"] = {v: i for i, v in enumerate(d["pts"])}
    return d
