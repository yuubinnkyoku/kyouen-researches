"""annual_sweep_L38.py — 2005z fast-lane constructor sweep of the annual series
quantities e(2), e(3), m(2), m(3) and front vectors (v=2..12) for a=8..80,
computed independently from the constructor build_NumL_a (K8303 G6 lineage).

Definitions (same as the G4 gate of verify_exitL38_phase.py):
  e(v) = max{t >= 4 : Num(t,v) >= 0}   (single crossing seeded by Num(4,v)=0)
  m(v) = max{k : d_k(4,v) > 0}          (d_k = Delta^k Num(4,v))
  front(v) = #{leading k : d_k(4,v) = 0}

Law checks recorded per a:
  m2 vs old L3 stall law  m(2)(a) = a-5-floor((a-22)/8)   (K8338 transition data)
  m3 offset from the a-2 line: m(3)(a)-(a-2), stall iff m(3)(a) == m(3)(a-1)
  e2/e3 increments vs previous a

This is a COMPUTED sweep (finite a=8..80), not a proof. It independently
reproduces: the m(3) stall column head {18, 38, 56, 74} (2010z claim 02bc9570,
provisional K8352), the m(2) old-L3-law validity through a=80 (K8338
transition localized to a=81..85), and the front vectors of the FRONT-DEPTH
closed form (K8331) for a=8..80 (cross-checked against front_depth_law_L38.py).
"""
import json
from math import comb
import precheck_L37 as pc


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def dnum_seq(tpoly, v):
    """d_k(4,v) = Delta^k Num(4,v) for k = 0..deg+1 (binomial sum)."""
    deg = len(tpoly) - 1

    def Num(t):
        r = 0
        for k in range(deg, -1, -1):
            r = r * t + pval(tpoly[k], v)
        return r

    vals = [Num(4 + j) for j in range(deg + 2)]
    d = []
    for k in range(deg + 2):
        s = 0
        for j in range(k + 1):
            term = comb(k, j) * vals[j]
            s += term if (k - j) % 2 == 0 else -term
        d.append(s)
    return d


def front_and_m(d):
    front = 0
    while front < len(d) and d[front] == 0:
        front += 1
    m = max(k for k in range(len(d)) if d[k] > 0)
    return front, m


def e_of(tpoly, v, t_max=2400):
    """e(v) = max{t >= 4 : Num(t,v) >= 0}; asserts single crossing with margin."""
    deg = len(tpoly) - 1

    def Num(t):
        r = 0
        for k in range(deg, -1, -1):
            r = r * t + pval(tpoly[k], v)
        return r

    assert Num(4) >= 0
    e = None
    for t in range(5, t_max + 1):
        if Num(t) < 0:
            e = t - 1
            break
    assert e is not None, "no crossing found within t_max"
    # margin: stays negative for 60 further steps (single-crossing corroboration)
    for t in range(e + 1, min(e + 61, t_max) + 1):
        assert Num(t) < 0, (v, t)
    return e


def main():
    rows = []
    prev = None
    for a in range(8, 81):
        tpoly = pc.build_NumL_a(a)
        fronts, ms = {}, {}
        for v in range(2, 13):
            d = dnum_seq(tpoly, v)
            f, m = front_and_m(d)
            fronts[v] = f
            if v in (2, 3):
                ms[v] = m
        e2 = e_of(tpoly, 2)
        e3 = e_of(tpoly, 3)
        row = {
            "a": a,
            "front_v2..12": [fronts[v] for v in range(2, 13)],
            "m2": ms[2], "m3": ms[3], "e2": e2, "e3": e3,
            "m2_oldL3": a - 5 - (a - 22) // 8,
            "m2_oldL3_match": ms[2] == a - 5 - (a - 22) // 8,
            "m3_offset_from_a_minus_2": ms[3] - (a - 2),
            "m3_stall": prev is not None and ms[3] == prev["m3"],
            "m2_stall": prev is not None and ms[2] == prev["m2"],
        }
        if prev is not None:
            row["e2_inc"] = e2 - prev["e2"]
            row["e3_inc"] = e3 - prev["e3"]
        rows.append(row)
        prev = row
    # summaries
    m3_stalls = [r["a"] for r in rows if r["m3_stall"]]
    m2_stalls = [r["a"] for r in rows if r["m2_stall"]]
    m2_law_breaks = [r["a"] for r in rows if not r["m2_oldL3_match"]]
    out = {
        "range": "a=8..80",
        "definitions": "e(v)=max{t>=4: Num(t,v)>=0} (single crossing); "
                       "m(v)=max{k: d_k(4,v)>0}; front=#leading zero d_k",
        "rows": rows,
        "m3_stall_years": m3_stalls,
        "m2_stall_years": m2_stalls,
        "m2_oldL3_law_breaks_in_8..80": m2_law_breaks,
        "m3_offset_blocks": {},
    }
    # offset blocks: consecutive a with equal m3 offset
    blocks = []
    for r in rows:
        off = r["m3_offset_from_a_minus_2"]
        if blocks and blocks[-1][2] == off and blocks[-1][1] == r["a"] - 1:
            blocks[-1][1] = r["a"]
        else:
            blocks.append([r["a"], r["a"], off])
    out["m3_offset_blocks"] = blocks
    json.dump(out, open("annual_sweep_L38.json", "w"), indent=1)
    print("annual sweep a=8..80 done: %d rows" % len(rows))
    print("m3 stall years:", m3_stalls)
    print("m2 stall years:", m2_stalls)
    print("m2 old-L3 law breaks in 8..80:", m2_law_breaks)
    print("m3 offset blocks (a_lo, a_hi, m3-(a-2)):", blocks)
    print("e2 a=38..48:", [r["e2"] for r in rows if 38 <= r["a"] <= 48])
    print("e3 a=38..48:", [r["e3"] for r in rows if 38 <= r["a"] <= 48])
    print("m2 a=38..48:", [r["m2"] for r in rows if 38 <= r["a"] <= 48])
    print("m3 a=38..48:", [r["m3"] for r in rows if 38 <= r["a"] <= 48])


if __name__ == "__main__":
    main()
