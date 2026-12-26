"""Exhaustive fixed-Y0 OR-full pair scan over known27480 U gen2new11524 U
round9new1670 U round11new236 (40,910 verified m4 covers).

For a cover P, Q is OR-full iff miss(P) & miss(Q) == 0, i.e. Q contains every
Y0 line missing from P.  We index the 40,910 covers as bitsets per Y0 line and
intersect the containment bitsets of miss(P) to enumerate *all* Q.  Unordered
pairs once via global index order.  Complement pairs (P & Q == 0, equivalently
P | Q == FULL for two 200-line covers) are counted separately; every other
OR-full pair is a genuine non-complement candidate for component recombination.

Read-only on tracked files; writes only scratch/y0-recomb-round11/output.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
Y0P = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def main():
    t0 = time.time()
    # reload masks directly from recon combined file (tag ov hex)
    masks, tags, ovs = [], [], []
    with gzip.open(OUT / "all_masks_hex.txt.gz", "rt") as f:
        for line in f:
            tag, ov, hx = line.split()
            tags.append(tag)
            ovs.append(int(ov))
            masks.append(int(hx, 16))
    N = len(masks)
    assert N == 40910
    y0_lines = json.load(open(Y0P))["solution"]
    y0 = 0
    for l in y0_lines:
        y0 |= 1 << l
    FULL = (1 << 400) - 1
    ALLBITS = (1 << N) - 1
    # containment bitsets for each Y0 line
    contain = {}
    for l in y0_lines:
        b = 1 << l
        bs = 0
        # build from highest index down is same, just OR bits
        for i, m in enumerate(masks):
            if m & b:
                bs |= 1 << i
        contain[l] = bs
    print("containment bitsets built", round(time.time() - t0, 2), flush=True)
    freq = {l: contain[l].bit_count() for l in y0_lines}
    print("Y0 line containment freq: min", min(freq.values()), "max", max(freq.values()), "mean", sum(freq.values()) / 100, flush=True)
    # miss list per P, ordered rarest-first
    order = sorted(y0_lines, key=lambda l: freq[l])
    ranks = {l: r for r, l in enumerate(order)}
    miss = []
    for m in masks:
        ml = [l for l in y0_lines if not (m >> l) & 1]
        ml.sort(key=lambda l: ranks[l])
        miss.append(ml)
    print("miss lists built; miss size range", min(len(x) for x in miss), max(len(x) for x in miss), flush=True)

    cats = ["k", "g", "r", "n"]
    def catkey(t1, t2):
        a, b = sorted((t1, t2), key=cats.index)
        return f"{a}-{b}"
    keys = [f"{a}-{b}" for ai, a in enumerate(cats) for b in cats[ai:]]
    orfull = Counter()
    comp = Counter()
    noncomp = Counter()
    pairs = []            # genuine non-complement OR-full pairs (i, j, iou, sym)
    per_p_hist = Counter()
    total_tested = 0
    nonempty_P = 0
    for i, m in enumerate(masks):
        S = ALLBITS
        for l in miss[i]:
            S &= contain[l]
            if not S:
                break
        if not S:
            continue
        nonempty_P += 1
        # restrict to j > i
        S_hi = S >> (i + 1)
        cnt = S_hi.bit_count()
        if cnt:
            ti = tags[i]
            # count by category first using category bitsets for speed
            x = S_hi
            while x:
                b = x & -x
                j = i + 1 + (b.bit_length() - 1)
                tj = tags[j]
                k = catkey(ti, tj)
                orfull[k] += 1
                if m & masks[j]:
                    noncomp[k] += 1
                    inter = (m & masks[j]).bit_count()
                    sym = 400 - 2 * inter
                    pairs.append((i, j, inter, sym))
                else:
                    comp[k] += 1
                x ^= b
            total_tested += cnt
        if i % 2000 == 0:
            print(f"progress i={i} nonemptyP={nonempty_P} pairs={total_tested} genuine={len(pairs)} wall={time.time()-t0:.1f}", flush=True)

    print(f"DONE scan: N={N} total ORfull unordered pairs={total_tested} "
          f"(nonempty candidate P={nonempty_P}); complement={sum(comp.values())}; noncomplement={sum(noncomp.values())} wall={time.time()-t0:.1f}", flush=True)
    for k in keys:
        print(f"  {k}: ORfull={orfull[k]} complement={comp[k]} noncomplement={noncomp[k]}", flush=True)
    # summarize genuine candidates
    symhist = Counter(p[3] for p in pairs)
    interhist = Counter(p[2] for p in pairs)
    print("genuine noncomp intersection hist", dict(sorted(interhist.items())), flush=True)
    print("genuine noncomp symdiff hist", dict(sorted(symhist.items())), flush=True)
    summary = dict(
        experiment="round11 y0-recomb exhaustive OR-full pair scan",
        N=N, sets={"k": 27480, "g": 11524, "r": 1670, "n": 236},
        y0_lines=100, y0_load_scheme="m=2 cover: 100 lines, every point load 2",
        orfull_pairs=sum(orfull.values()), complement_pairs=sum(comp.values()),
        noncomplement_pairs=sum(noncomp.values()),
        by_category={k: dict(orfull=orfull[k], complement=comp[k], noncomplement=noncomp[k]) for k in keys},
        genuine_inter_hist={str(k): v for k, v in sorted(interhist.items())},
        genuine_sym_hist={str(k): v for k, v in sorted(symhist.items())},
        seconds=round(time.time() - t0, 2),
    )
    (OUT / "union_scan_summary.json").write_text(json.dumps(summary, indent=1))
    with gzip.open(OUT / "or_full_noncomp_pairs.jsonl.gz", "wt") as f:
        for i, j, inter, sym in pairs:
            f.write(json.dumps(dict(i=i, j=j, ti=tags[i], tj=tags[j], ov_i=ovs[i], ov_j=ovs[j],
                                    inter=inter, sym=sym)) + "\n")
    print("scan DONE", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
