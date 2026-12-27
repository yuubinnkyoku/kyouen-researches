#!/usr/bin/env python3
"""Round30 task-142: structure of a25 partial-spread trade sides.
Read-only tracked inputs. Scratch only."""
import sys, json, hashlib
from pathlib import Path
from collections import Counter
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import quotient as Q
import wplane

def load_geom():
    qpts, qraw = Q.geometry(7)
    qlines = [tuple(sorted(L)) for L in qraw]
    wlines = [tuple(sorted(L)) for L in wplane.build(7)["iso_lines"]]
    assert qlines == wlines and len(qlines) == 400 and all(len(set(L)) == 8 for L in qlines)
    # incidence
    through = [[l for l in range(400) if p in set(qlines[l])] for p in range(400)]
    assert all(len(t) == 8 for t in through)
    meet = [[0]*400 for _ in range(400)]
    for l in range(400):
        s = set(qlines[l])
        for m in range(400):
            if l != m and len(s & set(qlines[m])) == 1:
                meet[l][m] = 1
    return qpts, qlines, through, meet

def load_inputs():
    tdir = ROOT / "research/experiments/w37-trades25-20261226/output"
    hint = json.load(open(tdir / "a25_normalized_hint.json"))
    ver = json.load(open(tdir / "trades25_verified.json"))
    known = json.load(open(ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"))
    return hint, ver, known

def mask_of(S):
    m = 0
    for x in S: m |= 1 << x
    return m
