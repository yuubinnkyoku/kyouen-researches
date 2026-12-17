#!/usr/bin/env python3
# Independent witness verification for first(164)=191 / first(156)=257.
# Code-shared with NOTHING from config_enum_chunk.js: re-derives lattice
# points by direct box scan, min span by brute-force combinations.
import json, sys
from itertools import combinations
from math import gcd

def denom_exact(gx, gy, q0):
    return gcd(gcd(gx % q0, gy % q0), q0) == 1

def lattice_points(gx, gy, q0, M, s):
    # circle center (gx/q0, gy/q0) through origin; radius^2 = M/q0^2
    # lattice point (x,y): (q0*x-gx)^2 + (q0*y-gy)^2 == M
    pts = []
    for x in range(-s, s+1):
        ax = q0*x - gx
        ax2 = ax*ax
        for y in range(-s, s+1):
            ay = q0*y - gy
            if ax2 + ay*ay == M:
                pts.append((x, y))
    return pts

def min_span5(pts):
    best = None; bestsub = None
    for sub in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]; ys = [pts[i][1] for i in sub]
        sp = max(max(xs)-min(xs), max(ys)-min(ys))
        if best is None or sp < best:
            best = sp; bestsub = sub
    return best, bestsub

def verify(name, q0, gx, gy, s_run, exp_M, exp_npts, exp_span, exp_points):
    M = gx*gx + gy*gy
    assert M == exp_M, (name, "M mismatch", M, exp_M)
    assert denom_exact(gx, gy, q0), (name, "not denomExact")
    pts = lattice_points(gx, gy, q0, M, s_run)
    print(f"{name}: M={M} denomExact=OK latticePoints={len(pts)} (expected {exp_npts})")
    assert (0,0) in pts
    assert len(pts) == exp_npts, (name, "point count mismatch")
    pset = set(pts)
    for p in exp_points:
        assert tuple(p) in pset, (name, "reported point not on circle", p)
    # concyclicity is automatic (all on one circle); check distinctness
    assert len(set(map(tuple, exp_points))) == 5
    sp, sub = min_span5(pts)
    print(f"{name}: bruteForce minSpan5={sp} (expected {exp_span})")
    assert sp == exp_span, (name, "span mismatch", sp, exp_span)
    subpts = sorted(pts[i] for i in sub)
    expsub = sorted(tuple(p) for p in exp_points)
    # the reported subset must be A min-span subset (ties allowed)
    xs = [p[0] for p in exp_points]; ys = [p[1] for p in exp_points]
    exp_sp = max(max(xs)-min(xs), max(ys)-min(ys))
    assert exp_sp == sp, (name, "reported subset span mismatch")
    print(f"{name}: PASS (witness circle verified independently)")

def main():
    d164 = json.load(open('outputs/main-q164-s193.json'))
    d156 = json.load(open('outputs/main-q156-s256.json'))
    # 164 first witness
    cfg = [c for c in d164['configs'] if c['minSpan5'] == 190][0]
    verify("q164-first", 164, cfg['g'][0], cfg['g'][1], 193, cfg['M'], cfg['nPoints'], 190, cfg['points'])
    # 164 minM witness circles (span 193)
    for c in d164['configs']:
        if c['M'] == 267990125:
            verify("q164-minMwit", 164, c['g'][0], c['g'][1], 193, c['M'], c['nPoints'], c['minSpan5'], c['points'])
            break
    # 156 first witness
    cfg = [c for c in d156['configs'] if c['minSpan5'] == 256][0]
    verify("q156-first", 156, cfg['g'][0], cfg['g'][1], 256, cfg['M'], cfg['nPoints'], 256, cfg['points'])
    # all other circles in both runs: re-verify point counts and spans
    for tag, d, s_run in (("q164", d164, 193), ("q156", d156, 256)):
        for c in d['configs']:
            pts = lattice_points(c['g'][0], c['g'][1], d['q0'], c['M'], s_run)
            assert len(pts) == c['nPoints'], (tag, c['g'], "npts")
            sp, _ = min_span5(pts)
            assert sp == c['minSpan5'], (tag, c['g'], "span", sp, c['minSpan5'])
            assert denom_exact(c['g'][0], c['g'][1], d['q0'])
        print(f"{tag}: all {len(d['configs'])} configs re-verified (points+span+denomExact) PASS")
    print("ALL INDEPENDENT VERIFICATIONS PASS")

main()
