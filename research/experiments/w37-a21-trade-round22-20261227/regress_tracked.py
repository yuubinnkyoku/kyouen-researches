#!/usr/bin/env python3
"""Regression: generalized structure.py reproduces tracked a=18 and a=19 structures exactly.

Imports tracked round18/round19 structure modules read-only (PYTHONDONTWRITEBYTECODE
and sys.dont_write_bytecode prevent __pycache__ writes) and compares pattern
sets, classify() partitions and every stats() field for all reps x patterns.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import structure as ST  # noqa: E402


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    t0 = time.time()
    tracked = {
        18: REPO / "research/experiments/w37-a18-trade-round18-20261226",
        19: REPO / "research/experiments/w37-a19-trade-round19-20261226",
    }
    # make tracked common import resolve to the tracked directory; it is
    # byte-identical to scratch common.py anyway (checked below).
    geom = ST.load_geometry()
    rows = []
    for a in (18, 19):
        tdir = tracked[a]
        modname = f"tracked_structure{a}"
        sys.path.insert(0, str(tdir))
        tm = load_module(modname, tdir / f"structure{a}.py")
        sys.path.remove(str(tdir))
        st = ST.Structure(a)
        assert list(st.patterns) == list(tm.PATTERNS), (a, list(st.patterns), list(tm.PATTERNS))
        assert st.patterns == tm.PATTERNS
        for const, ours, theirs in (
                ("A_SIZE", st.A_SIZE, tm.A_SIZE), ("OTHER", st.OTHER, tm.OTHER),
                ("MAX_DEG", st.MAX_DEG, tm.MAX_DEG), ("EDGE_SUM", st.EDGE_SUM, tm.EDGE_SUM),
                ("REPS", ST.REPS, tm.REPS), ("CLASSES", ST.CLASSES, tm.CLASSES)):
            assert ours == theirs, (a, const, ours, theirs)
        nstats = 0
        for rep in tm.REPS:
            cls_t = tm.classify(rep, *geom[1:])
            cls_g = ST.classify(rep, *geom[1:])
            assert cls_t == cls_g, (a, rep)
            for pname in tm.PATTERNS:
                # tracked requirements
                Pc_t, Nc_t = tm.requirements(tm.PATTERNS[pname])
                Pc_g, Nc_g = st.requirements(st.patterns[pname])
                assert Pc_t == Pc_g and Nc_t == Nc_g, (a, rep, pname)
                s_t = tm.stats(rep, pname, *geom[1:])
                s_g = ST.stats(st, rep, pname, *geom[1:])
                for key in ("Puniv", "Nuniv", "both", "Pc", "Nc", "cls", "fixedA", "fixedR",
                            "cntP", "cntN", "stats"):
                    assert s_t[key] == s_g[key], (a, rep, pname, key)
                assert s_t["p"] == s_g["p"]
                nstats += 1
        rows.append(dict(a=a, tracked_dir=str(tdir.relative_to(REPO)).replace("\\", "/"),
                         n_patterns=len(st.patterns), n_reps=len(ST.REPS),
                         n_stats_equal=nstats, patterns_equal=True, counts_equal=True,
                         universes_equal=True, geometry_equal=True))
    ours_common = sha256(HERE / "common.py")
    tracked_common = {a: sha256(REPO / f"research/experiments/w37-a{a}-trade-round{a}-20261226/common.py")
                      for a in (18, 19)}
    assert all(v == ours_common for v in tracked_common.values())
    res = {
        "regression": "generalized structure matches tracked round18/round19 specializations",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "wall_s": round(time.time() - t0, 2),
        "common_py_sha256": ours_common,
        "tracked_common_sha256": tracked_common,
        "rows": rows,
    }
    outdir = HERE / "output"
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "regression_tracked_a18_a19.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
