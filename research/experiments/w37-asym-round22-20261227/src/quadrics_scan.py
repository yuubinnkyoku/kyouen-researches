#!/usr/bin/env python3
"""Novel bounded probe: symmetric bilinear/quadratic forms S over F7 vs W(3,7).

For each symmetric 4x4 matrix S over F7, Q(v)=v^T S v.  On every isotropic
line (8 projective points) count projective zeros t_l.  If the set of lines
with t_l=t has size 100 and every point lies on exactly 2 of them, it is a
2-cover of the lines of W(3,7).  We scan random forms plus structured classes
and record the exact count/degree distributions.  Scratch-only.
"""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane

OUT = HERE / "results"
OUT.mkdir(exist_ok=True)

def log(s):
    print(s, flush=True)

def main():
    t0 = time.time()
    g = wplane.build(7)
    pts = np.array(g["pts"], dtype=np.int64)  # (400,4), canonical normalized
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and pts.shape == (400, 4)
    A = np.zeros((400, 400), dtype=np.int16)
    for li, L in enumerate(lines):
        A[li, list(L)] = 1
    assert all(A.sum(axis=1) == 8)
    inc = np.zeros((400, 400), dtype=np.int16)  # points x lines
    for li, L in enumerate(lines):
        inc[list(L), li] = 1
    log(f"geometry ready {time.time()-t0:.2f}s")

    # deterministic random symmetric matrices over F7, uniform independent entries
    rng = np.random.default_rng(2026122701)
    N_RANDOM = int(sys.argv[1]) if len(sys.argv) > 1 else 120000
    upper = rng.integers(0, 7, size=(N_RANDOM, 10), dtype=np.int64)
    Srand = np.zeros((N_RANDOM, 4, 4), dtype=np.int64)
    iu = np.triu_indices(4)
    Srand[:, iu[0], iu[1]] = upper
    Srand[:, iu[1], iu[0]] = upper

    # structured families
    fams = {}
    fams["random_uniform_allsym"] = Srand
    # diagonal forms: all nonzero/zero diagonal tuples with entries 0..6
    dg = np.array([(a, b, c, d) for a in range(7) for b in range(7) for c in range(7) for d in range(7)], dtype=np.int64)
    D = np.zeros((len(dg), 4, 4), dtype=np.int64)
    for i in range(4):
        D[:, i, i] = dg[:, i]
    fams["all_diagonal"] = D[1:]  # includes singular
    # (skew-)circulant symmetric from first row: S_ij = r[(j-i) mod 4], symmetry needs r1=r3
    rows = np.array([(a, b, c, d) for a in range(7) for b in range(7) for c in range(7) for d in range(7)], dtype=np.int64)
    C = np.zeros((len(rows), 4, 4), dtype=np.int64)
    for k in range(len(rows)):
        a, b, c, d = rows[k]
        C[k] = [[a, b, c, d], [b, c, d, a], [c, d, a, b], [d, a, b, c]]
    # b and d arbitrary breaks nothing; above is symmetric only if b=d? row0 col3=d, row3 col0=d; row0col1=b,row1col0=b yes
    # but row1 = [b,c,d,a]; row2=[c,d,a,b]; symmetry (1,3)=a=(3,1)=a; (2,3)=b? row2col3=b,row3col2=b yes symmetric.
    fams["circulant_4x4"] = C
    # 2x2 block diagonal symmetric forms [[A,0],[0,B]]
    pairs = np.array([(a, b, c, d, e, f) for a in range(7) for b in range(7) for c in range(7) for d in range(7) for e in range(7) for f in range(7)], dtype=np.int64)
    # too many 117k fine
    B2 = np.zeros((len(pairs), 4, 4), dtype=np.int64)
    B2[:, 0, 0] = pairs[:, 0]; B2[:, 0, 1] = pairs[:, 1]; B2[:, 1, 0] = pairs[:, 1]; B2[:, 1, 1] = pairs[:, 2]
    B2[:, 2, 2] = pairs[:, 3]; B2[:, 2, 3] = pairs[:, 4]; B2[:, 3, 2] = pairs[:, 4]; B2[:, 3, 3] = pairs[:, 5]
    fams["all_block2x2"] = B2
    # random symplectic-self-adjoint: S = J A with A symmetric? Q(v)=v^T J A v, only symmetric part matters.
    # skip for now.

    all_candidates = []
    summary = {"experiment": "asym-round22-quadrics", "started": time.time(), "families": {}}
    TYPES = (0, 1, 2, 8)
    for fname, Sall in fams.items():
        count_totals = {str(t): Counter() for t in TYPES}
        nforms = len(Sall)
        cnt100 = {str(t): 0 for t in TYPES}
        best = {str(t): None for t in TYPES}
        fam_cands = []
        batch = 1024 if fname != "random_uniform_allsym" else 4096
        for st in range(0, nforms, batch):
            S = Sall[st:st + batch]
            M = len(S)
            # Q[a,p] = pts[p]^T S[a] pts[p] mod 7
            tmp = np.einsum("pi,aij->apj", pts, S, optimize=True)
            q = np.einsum("apj,pj->ap", tmp, pts) % 7
            Z = (q == 0).astype(np.int16)
            T = Z @ A.T  # (M,400 lines): zero counts per line
            for t in TYPES:
                counts = (T == t).sum(axis=1)
                vals, freqs = np.unique(counts, return_counts=True)
                for v, f in zip(vals.tolist(), freqs.tolist()):
                    count_totals[str(t)][int(v)] += int(f)
                if t in (1, 2):
                    # track closest to 100 and min degree defect among count-100 forms
                    idx100 = np.nonzero(counts == 100)[0]
                    if len(idx100):
                        cnt100[str(t)] += int(len(idx100))
                idx100 = np.nonzero(counts == 100)[0]
                if len(idx100):
                    for j in idx100.tolist():
                        sel = (T[j] == t)
                        assert int(sel.sum()) == 100
                        deg = sel.astype(np.int16) @ inc.T  # lines-selected indicator x point-incidence? inc is points x lines
                        # deg = A.T @ sel also equals inc @ sel.T? A lines x points; A.T @ sel
                        dmin = int(np.abs(deg - 2).sum())
                        hist = {int(k): int(v) for k, v in zip(*np.unique(deg, return_counts=True))}
                        rec = {"family": fname, "index": int(st + j), "t": int(t),
                               "matrix": S[j].tolist(), "degree_hist": hist, "defect_l1": dmin,
                               "selected_lines": []}
                        if best[str(t)] is None or dmin < best[str(t)]["defect_l1"]:
                            best[str(t)] = {k: rec[k] for k in ("family", "index", "t", "matrix", "degree_hist", "defect_l1")}
                        if dmin == 0:
                            rec["selected_lines"] = [int(x) for x in np.nonzero(sel)[0]]
                            # extra: selected lines all distinct inherently; verify loads via line incidence
                            loads = np.zeros(400, dtype=np.int32)
                            for li in rec["selected_lines"]:
                                loads[list(lines[li])] += 1
                            assert all(loads == 2)
                            fam_cands.append(rec)
                            all_candidates.append(rec)
                            log(f"*** VALID 2-COVER family={fname} index={st+j} t={t} hex={format(sum(1<<l for l in rec['selected_lines']),'0100x')}")
        fam_summary = {
            "n_forms": int(nforms),
            "count_histograms": {k: {str(a): int(b) for a, b in sorted(v.items())} for k, v in count_totals.items()},
            "count100_per_t": cnt100,
            "best_defect_count100_per_t": best,
            "valid_covers": len(fam_cands),
        }
        summary["families"][fname] = fam_summary
        log(f"FAMILY {fname} forms={nforms} elapsed={time.time()-t0:.2f}s count100={cnt100} best_t1={best['1'] and best['1']['defect_l1']} best_t2={best['2'] and best['2']['defect_l1']} valid={len(fam_cands)}")
        for t in TYPES:
            h = count_totals[str(t)]
            common = sorted(h.items(), key=lambda kv: -kv[1])[:12]
            log(f"  t={t} mode-counts(top12)={common} min={min(h) if h else None} max={max(h) if h else None}")

    summary["elapsed"] = time.time() - t0
    summary["all_valid_covers"] = all_candidates
    summary["notes"] = ("For random_uniform_allsym the index is row in deterministic rng draw; for other families index enumerates F7 tuples lexicographically. "
                        "A valid cover is exactly |{lines with t_l=t}|=100 and point degrees all2; t in {0,1,2,8} where t_l is number of projective zeros of Q on the isotropic line.")
    outpath = OUT / "quadrics_scan.json"
    outpath.write_text(json.dumps(summary, indent=1), encoding="utf-8")
    # compact digest without all count hist tails
    digest = {"elapsed": summary["elapsed"], "random_forms": N_RANDOM, "families": {}}
    for fn, fs in summary["families"].items():
        digest["families"][fn] = {
            "n_forms": fs["n_forms"],
            "count100_per_t": fs["count100_per_t"],
            "best_defect_count100_per_t": fs["best_defect_count100_per_t"],
            "valid_covers": fs["valid_covers"],
            "count_ranges": {t: [min(int(k) for k in h), max(int(k) for k in h)] for t, h in fs["count_histograms"].items()},
            "top_counts": {t: sorted(((int(k), v) for k, v in h.items()), key=lambda kv: -kv[1])[:8] for t, h in fs["count_histograms"].items()},
        }
    (OUT / "quadrics_digest.json").write_text(json.dumps(digest, indent=1), encoding="utf-8")
    log(f"DONE elapsed={summary['elapsed']:.2f}s valid_covers={len(all_candidates)}")

if __name__ == "__main__":
    main()
