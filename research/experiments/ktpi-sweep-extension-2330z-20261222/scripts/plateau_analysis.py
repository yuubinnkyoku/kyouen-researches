#!/usr/bin/env python3
"""plateau_analysis.py — plateau-band analysis for the ktpi sweep extension.

Reads the j=601..1300 sweep plus the n=1/n=2 plateau re-sweeps, and reports:
  1. verdict census (NOFAIL count)
  2. integer-dip verification: shadow_ratio vs cos(4n*phi) at s ~ n
  3. plateau blocks where shadow_ratio == cos(4*floor(s)*phi) to float precision
  4. break points (last in / first out) with s_frac and the departing diff
  5. winner-window rung classification at the break members
Usage: plateau_analysis.py OUTDIR
"""
import json, math, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."


def load(fn):
    recs = {}
    with open(fn) as f:
        for ln in f:
            r = json.loads(ln)
            recs[r["j"]] = r
    return recs


def pdiff(r):
    n = math.floor(r["s"])
    return r["shadow_ratio"] - math.cos(4 * n * r["phi"])


def in_plateau(r):
    return abs(pdiff(r)) < 1e-11


def main():
    sw = load(os.path.join(OUT, "sweep-601-1300.jsonl"))
    n1 = load(os.path.join(OUT, "plateau-n1.jsonl"))
    n2 = load(os.path.join(OUT, "plateau-n2.jsonl"))
    lines = []

    def P(s=""):
        print(s)
        lines.append(s)

    # 1. census
    bad = [j for j, r in sw.items() if r["verdict_pred"] != "NOFAIL"]
    P(f"census: {len(sw)} members j=601..1300, non-NOFAIL: {bad if bad else 'none'}")

    # 2. integer dips
    P("\ninteger dips (|s - round(s)| < 0.002, n >= 3):")
    for j in sorted(sw):
        r = sw[j]
        n = round(r["s"])
        if n >= 3 and abs(r["s"] - n) < 0.002:
            pred = math.cos(4 * n * r["phi"])
            P(f"  j={j} s={r['s']:.6f} n={n} ratio={r['shadow_ratio']:.15f} "
              f"cos(4n*phi)={pred:.15f} |diff|={abs(r['shadow_ratio']-pred):.2e}")

    # 3-4. plateau blocks per source
    for name, src in (("n=1 (j=227..275 re-sweep)", n1),
                      ("n=2 (j=453..505 re-sweep)", n2),
                      ("n>=3 (j=601..1300 sweep)", sw)):
        P(f"\nplateau analysis — {name}:")
        js = sorted(src)
        blocks = []
        cur = None
        for j in js:
            r = src[j]
            if in_plateau(r):
                n = math.floor(r["s"])
                if cur is None or cur[2] != n:
                    if cur: blocks.append(cur)
                    cur = [j, j, n]
                else:
                    cur[1] = j
            else:
                if cur: blocks.append(cur); cur = None
        if cur: blocks.append(cur)
        for b in blocks:
            P(f"  block n={b[2]}: j={b[0]}..{b[1]} (len {b[1]-b[0]+1}), "
              f"frac {src[b[0]]['s_frac']:.6f}..{src[b[1]]['s_frac']:.6f}")
        # break points
        prev = None
        for j in js:
            r = src[j]
            inn = in_plateau(r)
            if prev is not None and prev[0] and not inn:
                pr = src[prev[1]]
                P(f"  break after j={prev[1]} (frac={pr['s_frac']:.6f}) -> "
                  f"j={j} (frac={r['s_frac']:.6f}, diff={pdiff(r):.3e}, "
                  f"rungs={r['shadow_rungs']}, ratio={r['shadow_ratio']:.9f})")
            prev = (inn, j)

    # 5. structural members table
    P("\nstructural members (dips, plateau ends, first post-break):")
    seen = set()
    for name, src in (("n1", n1), ("n2", n2), ("sw", sw)):
        js = sorted(src)
        for j in js:
            r = src[j]
            n = math.floor(r["s"])
            key = (r["k"], tuple(r["shadow_rungs"]))
            structural = False
            if abs(r["s"] - n) < 0.002 and n >= 1:
                structural = True  # dip
            else:
                # plateau end or first post-break
                idx = js.index(j)
                if idx + 1 < len(js):
                    nxt = src[js[idx + 1]]
                    if in_plateau(r) and not in_plateau(nxt):
                        structural = True  # plateau end
                if idx > 0:
                    prv = src[js[idx - 1]]
                    if not in_plateau(prv) and in_plateau(r):
                        pass  # re-entry, skip
                    if in_plateau(prv) and not in_plateau(r):
                        structural = True  # first post-break
            if structural and key not in seen:
                seen.add(key)
                P(f"  j={j} s={r['s']:.6f} frac={r['s_frac']:.6f} "
                  f"ratio={r['shadow_ratio']:.12f} rungs={r['shadow_rungs']} "
                  f"tt={r['tt_pair']} verdict={r['verdict_pred']}")

    with open(os.path.join(OUT, "plateau-analysis.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"\nwrote {OUT}/plateau-analysis.txt")


if __name__ == "__main__":
    main()
