#!/usr/bin/env python3
"""Session s11 1900z addendum-1: Theorem D3 (total parity obstruction).

THEOREM D3 (universal, elementary): let k odd, w odd, m odd with
    m^2 = (4k^2+1)(w^2+4)   (the family-A/B Pell surface, A1 of 1840z).
Then NO integer r satisfies r^2 + w^2 = m^2 (no rung of height w).

Proof (3 lines): r^2 = m^2 - w^2 = 4(k^2 w^2 + 4k^2 + 1), so r = 2n and
    (n - kw)(n + kw) = 4k^2 + 1  (both factors odd, n > kw >= 1).
k odd => k^2 = 1 (mod 8) => 4k^2+1 = 5 (mod 8), so the factor pair is
(1,5),(5,1),(3,7) or (7,3) (mod 8), whence
    2kw = (n+kw) - (n-kw) = +-4 (mod 8)  =>  kw = 2 (mod 4)  =>  w even
(k odd) -- contradicting w odd (m odd => w^2+4 odd).  QED.

D3 subsumes Lemma D (which needed w > 2k) with no family A/B split, and
upgrades (f'') to the whole surface: ANY surface class with W = 2w has
D >= 2w+4 (family A w > 4k AND family B w < 4k; w = 4k is impossible
since w is odd and 4k is even).

Checks (deterministic):
  A. All surface classes with odd m <= CAP (default 10^5), enumerated
     independently of the census columns (divisor scan of m^2), each
     checked for r^2 = m^2 - w^2 being a non-square. Also tallies the
     family A / B split and the (k, w) multiplicities.
  B. The 252 census classes (1840z 180 + 1900z 72): re-check (subsumed
     by verify_fp A but re-run here against D3's claim).
"""
import sys, os, json
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from famA_extend import factor

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "d3-verify.json")
CAP = int(os.environ.get("D3CAP", "1000000"))


def divisors_of_msq(f):
    """All divisors of m^2 from the factorization f (dict p -> e) of m."""
    divs = [1]
    for p, e in f.items():
        divs = [d * p ** i for d in divs for i in range(2 * e + 1)]
    return divs


def surface_classes(m_max):
    """All (m, k, w) with m odd <= m_max on m^2 = (4k^2+1)(w^2+4), k odd."""
    out = []
    for m in range(5, m_max + 1, 2):
        f = factor(m)
        msq = m * m
        for d in divisors_of_msq(f):
            if d % 8 != 5:
                continue
            ksq = (d - 1) // 4
            if 4 * ksq != d - 1:
                continue
            k = isqrt(ksq)
            if k * k != ksq or k % 2 != 1:
                continue
            rest = msq // d - 4
            if rest < 1:
                continue
            w = isqrt(rest)
            if w * w != rest or w % 2 != 1:
                continue
            out.append((m, k, w))
    return out


def main():
    # A: independent surface enumeration
    cls = surface_classes(CAP)
    hits = []
    famA = famB = 0
    for (m, k, w) in cls:
        r2 = m * m - w * w
        r = isqrt(r2)
        if r * r == r2:
            hits.append({"m": m, "k": k, "w": w, "r": r})
        if w > 4 * k:
            famA += 1
        elif w < 4 * k:
            famB += 1
    # w = 4k impossible (w odd, 4k even) -- assert no boundary case
    assert all(w != 4 * k for (_, k, w) in cls)

    # B: census classes (1840z + 1900z jsonl records carry k and w)
    cens = 0
    cens_hits = []
    for name in ("famA-extend.jsonl", "famA-extend2.jsonl"):
        p = os.path.join(HERE, "..", "outputs", name)
        for line in open(p):
            rec = json.loads(line)
            m = int(rec["m"]); k = rec["k"]; w = int(rec["w"])
            # surface membership sanity + height-w rung check
            msq = (4 * k * k + 1) * (w * w + 4)
            assert msq == m * m, (name, rec["m"])
            cens += 1
            r2 = m * m - w * w
            r = isqrt(r2)
            if r * r == r2:
                cens_hits.append(rec["m"])

    res = {
        "theorem": "D3",
        "A_surface_enum": {
            "cap_m": CAP,
            "surface_classes": len(cls),
            "familyA_w_gt_4k": famA,
            "familyB_w_lt_4k": famB,
            "height_w_rung_hits": hits,
        },
        "B_census": {
            "classes": cens,
            "height_w_rung_hits": cens_hits,
        },
        "verdict": "PASS" if not hits and not cens_hits else "FAIL",
    }
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
        f.write("\n")
    print(json.dumps({
        "surface_classes": len(cls), "famA": famA, "famB": famB,
        "hits": len(hits), "census": cens, "census_hits": len(cens_hits),
        "verdict": res["verdict"],
    }, indent=1))
    # small sample for the record
    print("sample (m,k,w):", cls[:6], "...", cls[-3:])


if __name__ == "__main__":
    main()
