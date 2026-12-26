"""Probe: exact min split defect via weighted MaxSAT (RC2) on one cover."""
from __future__ import annotations
import argparse, gzip, itertools, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226/output"


def get_cover(idx, which="canonical835"):
    with gzip.open(R9 / "new_covers_canonical835.jsonl.gz", "rt") as f:
        for i, line in enumerate(f):
            if i == idx:
                return int(json.loads(line)["canonical_hex"], 16)
    with gzip.open(R9 / "new_covers_all1670_masks.txt.gz", "rt") as f:
        return sorted(int(x.strip(), 16) for x in f if x.strip())[idx]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idx", type=int, default=0)
    ap.add_argument("--solver", default="g44")
    ap.add_argument("--verbose", type=int, default=1)
    ap.add_argument("--timeout", type=float, default=60.0)
    ap.add_argument("--weighted", action="store_true", help="merge cost by odd/even assignment; default weighted clauses anyway")
    args = ap.parse_args()
    import multiprocessing as mp
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    LINES = [tuple(L) for L in wplane.build(7)["iso_lines"]]
    PT_LINES = [[] for _ in range(400)]
    for l, L in enumerate(LINES):
        for p in L:
            PT_LINES[p].append(l)
    mask = get_cover(args.idx)
    C = [l for l in range(400) if (mask >> l) & 1]
    pos = {l: i for i, l in enumerate(C)}
    from pysat.formula import WCNF
    from pysat.examples.rc2 import RC2
    wcnf = WCNF()
    nsoft = 0
    for p in range(400):
        vars4 = [pos[l] + 1 for l in PT_LINES[p] if l in pos]
        assert len(vars4) == 4
        for bits in itertools.product((0, 1), repeat=4):
            w = abs(sum(bits) - 2)
            if w == 0:
                continue
            # forbid assignment bits: clause OR of literal false under assignment
            clause = [(-v if b else v) for v, b in zip(vars4, bits)]
            wcnf.append(clause, weight=w)
            nsoft += 1
    print(f"idx={args.idx} covers lines={len(C)} soft={nsoft} nvars={wcnf.nv}", flush=True)

    import threading
    rc2 = RC2(wcnf, solver=args.solver, verbose=args.verbose)
    timer = threading.Timer(args.timeout, rc2.oracle.interrupt)
    timer.start()
    t0 = time.time()
    try:
        model = rc2.compute(expect_interrupt=True)
    except Exception as e:
        print("EXC", type(e), e, flush=True)
        model = None
    timer.cancel()
    el = time.time() - t0
    print(f"RC2 done elapsed={el:.3f} model_is_none={model is None} cost={rc2.cost}", flush=True)
    if model is not None:
        sel = [l for l in C if model[pos[l]] > 0]
        cnt = Counter()
        for l in sel:
            for p in LINES[l]:
                cnt[p] += 1
        D = sum(abs(cnt[p] - 2) for p in range(400))
        print(json.dumps(dict(idx=args.idx, D=D, n_selected=len(sel), loads=dict(sorted(Counter(cnt[p] for p in range(400)).items())), H_in_C=[l for l in sel], wall_s=el)), flush=True)
    rc2.delete()


if __name__ == "__main__":
    main()

