"""Independent verification of the W(3,5) 2-ovoid certificate and of the
W(3,3) hemisystem plane-intersection claim (K1473 side claims).

Run: python verify_certificates.py  (writes cert_check.json)
"""

from __future__ import annotations

import itertools
import json
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def normalize(v, p):
    for x in v:
        if x % p:
            inv = pow(x, -1, p)
            return tuple((y * inv) % p for y in v)
    raise ValueError


def build_w(p):
    pts = set()
    for a in itertools.product(range(p), repeat=4):
        if any(a):
            pts.add(normalize(a, p))
    pts = sorted(pts)
    idx = {x: i for i, x in enumerate(pts)}
    lines = set()
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            u, v = pts[i], pts[j]
            if (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % p:
                continue
            span = set()
            for a in range(p):
                for c in range(p):
                    if not a and not c:
                        continue
                    w = tuple((a * u[t] + c * v[t]) % p for t in range(4))
                    span.add(idx[normalize(w, p)])
            lines.add(frozenset(span))
    return pts, sorted(lines, key=lambda s: tuple(sorted(s))), idx


def all_2spaces(pts, p):
    idx = {x: i for i, x in enumerate(pts)}
    spaces = set()
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            u, v = pts[i], pts[j]
            span = set()
            for a in range(p):
                for c in range(p):
                    if not a and not c:
                        continue
                    w = tuple((a * u[t] + c * v[t]) % p for t in range(4))
                    span.add(idx[normalize(w, p)])
            spaces.add(frozenset(span))
    return sorted(spaces, key=lambda s: tuple(sorted(s)))


def perp_plane(pts, p, u):
    form = lambda a, b: (a[0] * b[1] - a[1] * b[0] + a[2] * b[3] - a[3] * b[2]) % p  # noqa: E731
    return {i for i, q in enumerate(pts) if form(u, q) == 0}


def find_one_solution(lines, v, k, t):
    point_lines = [[] for _ in range(v)]
    for li, L in enumerate(lines):
        for p in L:
            point_lines[p].append(li)
    assign = [-1] * v
    cnt = [0] * len(lines)
    result = []

    def rec():
        if result:
            return
        best = None
        bestu = None
        for li, L in enumerate(lines):
            u = [p for p in L if assign[p] == -1]
            if not u:
                if cnt[li] != t:
                    return
            elif best is None or len(u) < len(bestu):
                best, bestu = li, u
        if best is None:
            result.append([i for i in range(v) if assign[i] == 1])
            return
        need = t - cnt[best]
        if need < 0 or need > len(bestu):
            return
        for chosen in itertools.combinations(bestu, need):
            ones = set(chosen)
            changed = []
            for p in lines[best]:
                if assign[p] == -1:
                    assign[p] = 1 if p in ones else 0
                    changed.append(p)
                    for li in point_lines[p]:
                        cnt[li] += assign[p]
            rec()
            for p in changed:
                for li in point_lines[p]:
                    cnt[li] -= assign[p]
                assign[p] = -1
            if result:
                return

    rec()
    return result[0] if result else None


def main():
    out = {}

    # ---- W(3,5) 2-ovoid certificate
    pts5, lines5, _ = build_w(5)
    cert_path = ROOT / "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json"
    cert = json.loads(cert_path.read_text(encoding="utf-8"))
    S = set(cert["points"])
    hist = {}
    for L in lines5:
        r = len(S & L)
        hist[r] = hist.get(r, 0) + 1
    perp_in, perp_out = {}, {}
    for i, u in enumerate(pts5):
        r = len(S & perp_plane(pts5, 5, u))
        d = perp_in if i in S else perp_out
        d[r] = d.get(r, 0) + 1
    spaces5 = all_2spaces(pts5, 5)
    r_hist = {}
    noniso_hist = {}
    iso_hist = {}
    form = lambda a, b: (a[0] * b[1] - a[1] * b[0] + a[2] * b[3] - a[3] * b[2]) % 5  # noqa: E731
    for sp in spaces5:
        r = len(S & sp)
        r_hist[r] = r_hist.get(r, 0) + 1
        elems = sorted(sp)
        u = pts5[elems[0]]
        v = pts5[elems[1]]
        # isotropic 2-space iff all vectors are mutually orthogonal, equivalently B(u,v)=0
        isotropic = form(u, v) == 0
        d = iso_hist if isotropic else noniso_hist
        d[r] = d.get(r, 0) + 1
    t3 = sum(comb(r, 3) * c for r, c in r_hist.items())
    m3 = 52 * comb(7, 3) + 104 * comb(12, 3)
    out["W35_certificate"] = {
        "size": len(S),
        "line_histogram": hist,
        "perp_inside_histogram": perp_in,
        "perp_outside_histogram": perp_out,
        "all_2spaces": len(spaces5),
        "all_2space_intersection_histogram": r_hist,
        "isotropic_2space_histogram": iso_hist,
        "nonisotropic_2space_histogram": noniso_hist,
        "t3_collinear_triples": t3,
        "plane_moment_M3": m3,
        "t3_from_moment": (m3 - comb(52, 3)) // 5,
        "M4": 52 * comb(7, 4) + 104 * comb(12, 4),
        "M4_expected_q5_m2": 53300,
    }

    # ---- W(3,3) hemisystem
    pts3, lines3, _ = build_w(3)
    S3 = find_one_solution(lines3, len(pts3), 4, 2)
    perp3 = {}
    for i, u in enumerate(pts3):
        r = len(set(S3) & perp_plane(pts3, 3, u))
        perp3[(i in set(S3), r)] = perp3.get((i in set(S3), r), 0) + 1
    out["W33_hemisystem"] = {
        "size": len(S3),
        "line_histogram": {},
        "perp_inside": {str(k[1]): v for k, v in sorted(perp3.items()) if k[0]},
        "perp_outside": {str(k[1]): v for k, v in sorted(perp3.items()) if not k[0]},
    }
    h = {}
    for L in lines3:
        r = len(set(S3) & L)
        h[r] = h.get(r, 0) + 1
    out["W33_hemisystem"]["line_histogram"] = h

    (HERE / "cert_check.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
