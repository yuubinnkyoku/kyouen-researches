"""Main experiment: is n_j a rigid invariant of m-ovoids of W(3,5)?

Phase 1  geometry + polarity verification (fixed-point-free involution, 156+650=806).
Phase 2  construct many explicit m-ovoids (m = 2,3,4) by randomised local search
         (two independent construction styles for m = 3: free start, spread start).
Phase 3  full n_j vector (j = 0..2m) over the 650 non-isotropic lines + identities.
Phase 4  distribution of n_j across >= 200 distinct 3-ovoids  -> rigidity question.
Phase 5  comparison profiles for m = 2 and m = 4.
Writes nj_profiles.json.  Runs on up to 6 worker processes.
"""
import hashlib
import json
import multiprocessing as mp
import os
import platform
import random
import sys
import time
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w35lib as W

Q = W.Q
NPTS = W.NPTS
NON = Q * Q * (Q * Q + 1)          # 650 non-isotropic lines
ISO = (Q + 1) * (Q * Q + 1)        # 156 lines of the GQ

G = None      # per-worker geometry


def init_worker():
    global G
    G = W.build_geometry()


def sig_hash(geom, mask):
    return hashlib.md5(repr(W.pt_profile(geom, mask)).encode()).hexdigest()[:16]


def sample(task):
    """One sample: (m, construction, seed, index) -> record."""
    m, cid, seed, i = task
    rng = random.Random(seed)
    g = G
    rec = dict(m=m, cid=cid, i=i, seed=seed, nj=None, steps=0, valid=False,
               polar_ok=False, size_ok=False, comp_nj_ok=None, noniso_resid=None)
    mask0 = None
    tries = 0
    cost = 1
    while cost != 0 and tries < 4:
        tries += 1
        if cid == "spread":
            try:
                mask0, _ = W.spread_start(g, m, rng)
            except AssertionError:
                mask0 = None
        cost, mask, steps = W.find_ovoid(g, m, rng, mask0=mask0, max_steps=80000)
        rec["steps"] += steps
    if cost != 0:
        rec["nj"] = None
        return rec
    rec["steps"] += 0
    # ---- validity: every ISOTROPIC line meets S in exactly m ------------------
    checks = [(g["masks"][li] & mask).bit_count() for li in g["iso_idx"]]
    rec["valid"] = all(c == m for c in checks)
    rec["size_ok"] = (mask.bit_count() == m * (Q * Q + 1))
    # ---- n_j over the 650 non-isotropic lines ---------------------------------
    nj = W.nj_vector(g, mask, 2 * m)
    rec["nj"] = nj
    # ---- polar pair identity |S cap L| + |S cap L^perp| = 2m ------------------
    nz = g["non_idx"]
    ok = True
    for li in nz:
        a = (g["masks"][li] & mask).bit_count()
        b = (g["masks"][g["perp"][li]] & mask).bit_count()
        if a + b != 2 * m:
            ok = False
            break
    rec["polar_ok"] = ok
    rec["noniso_resid"] = sum((c - m) ** 2 for c in
                              ((g["masks"][li] & mask).bit_count() for li in nz))
    rec["sig"] = sig_hash(g, mask)
    rec["mask"] = mask
    # ---- complement is a (q+1-m)-ovoid; for m=3 it is again a 3-ovoid ---------
    if m == 3:
        comp = ((1 << NPTS) - 1) ^ mask
        ccomp = [(g["masks"][li] & comp).bit_count() for li in g["iso_idx"]]
        cnj = W.nj_vector(g, comp, 6)
        rec["comp_nj_ok"] = all(c == 3 for c in ccomp) and cnj == list(reversed(nj))
    return rec


def identity_checks(nj, m):
    """(a) n_j = n_{2m-j}, (b) sum = 650, (c) sum j n_j = m*650, (d) sum C(j,2) n_j."""
    out = {}
    out["a_symmetry"] = all(nj[j] == nj[2 * m - j] for j in range(2 * m + 1))
    out["b_sum"] = sum(nj)
    out["c_first"] = sum(j * nj[j] for j in range(len(nj)))
    out["d_pairs"] = sum((j * (j - 1) // 2) * nj[j] for j in range(len(nj)))
    out["e_y2"] = sum((j - m) ** 2 * nj[j] for j in range(len(nj)))
    out["expect_b"] = NON
    out["expect_c"] = m * NON
    # sum C(j,2) n_j = |S| * q * (m(q-1)+1)/2   with |S| = m(q^2+1)
    out["expect_d"] = m * (Q * Q + 1) * Q * (m * (Q - 1) + 1) // 2
    out["d_is_integral"] = (m * (Q * Q + 1) * Q * (m * (Q - 1) + 1)) % 2 == 0
    # K1520 writes the 2nd moment as "N q (m(q-1)+1)/2"; that holds with N = |S|,
    # NOT with N = #non-isotropic lines = 650.  Record both readings.
    out["expect_d_N650_reading"] = NON * Q * (m * (Q - 1) + 1) // 2
    return out


def main():
    t0 = time.time()
    log = []

    def note(check, result, detail):
        log.append(dict(check=check, result=result, detail=detail))
        print(f"[{result}] {check}: {detail}", flush=True)

    # ---------------- Phase 1: geometry + polarity ----------------------------
    g = W.build_geometry()
    note("geometry", "PASS" if len(g["pts"]) == 156 else "FAIL",
         f"W(3,5): {len(g['pts'])} points, {len(g['lines'])} PG(3,5) lines "
         f"= {len(g['iso_idx'])} isotropic (GQ) + {len(g['non_idx'])} non-isotropic")
    fixed = sum(1 for li in g["non_idx"] if g["perp"][li] == li)
    invol = sum(1 for li in g["non_idx"] if g["perp"][g["perp"][li]] != li)
    meet = sum(1 for li in g["non_idx"] if g["masks"][g["perp"][li]] & g["masks"][li])
    isoabs = sum(1 for li in g["iso_idx"] if g["perp"][li] != li)
    bij = len({g["perp"][li] for li in g["non_idx"]}) == len(g["non_idx"])
    note("polarity fixed-point-free involution on the 650 non-isotropic lines",
         "PASS" if (fixed == 0 and invol == 0 and bij) else "FAIL",
         f"fixed points={fixed}, involution violations={invol}, bijective={bij}")
    note("L, L^perp skew for non-isotropic L", "PASS" if meet == 0 else "FAIL",
         f"pairs with L cap L^perp != empty: {meet}/650")
    note("isotropic lines are absolute (L^perp = L)", "PASS" if isoabs == 0 else "FAIL",
         f"violations={isoabs}/156")

    # ---------------- Phase 2/3/4: sampling ----------------------------------
    TASKS = []
    NS3, NS3SP, NS4, NS2 = 240, 140, 150, 60
    for i in range(NS3):
        TASKS.append((3, "random", 10_000 + i, i))
    for i in range(NS3SP):
        TASKS.append((3, "spread", 20_000 + i, i))
    for i in range(NS4):
        TASKS.append((4, "random", 30_000 + i, i))
    for i in range(NS2):
        TASKS.append((2, "random", 40_000 + i, i))

    procs = min(6, max(1, (os.cpu_count() or 2)))
    recs = []
    with mp.Pool(procs, initializer=init_worker) as pool:
        for r in pool.imap_unordered(sample, TASKS, chunksize=3):
            recs.append(r)
            if len(recs) % 50 == 0:
                print(f"  ... {len(recs)}/{len(TASKS)} samples "
                      f"({time.time()-t0:.0f}s)", flush=True)
    note("sampling", "PASS", f"{len(recs)} samples over {procs} processes in "
                            f"{time.time()-t0:.0f}s")

    # ---------------- aggregate ---------------------------------------------
    good = defaultdict(list)
    for r in recs:
        if r["nj"] is not None and r["valid"] and r["polar_ok"] and r["size_ok"]:
            good[r["m"]].append(r)
    for m in (2, 3, 4):
        note(f"m={m}: validity (all 156 isotropic lines meet S in exactly {m})",
             "PASS" if good[m] else "FAIL",
             f"{len(good[m])}/{sum(1 for r in recs if r['m']==m)} samples valid "
             f"+ polar pair identity + |S|={m*(Q*Q+1)}")
    # duplicate point sets
    for m in (2, 3, 4):
        masks = {r["mask"] for r in good[m]}
        note(f"m={m}: distinct point sets", "PASS",
             f"{len(masks)} distinct sets among {len(good[m])} valid samples")

    # identity checks on every sample
    idfails = defaultdict(int)
    idstore = {}
    for m in (2, 3, 4):
        for r in good[m]:
            ic = identity_checks(r["nj"], m)
            r["ident"] = ic
            key = (ic["a_symmetry"], ic["b_sum"] == ic["expect_b"],
                   ic["c_first"] == ic["expect_c"], ic["d_pairs"] == ic["expect_d"])
            if not all(key):
                idfails[m] += 1
        idstore[m] = identity_checks(good[m][0]["nj"], m) if good[m] else None
    note("identities (a) n_j=n_{2m-j} (b) sum n_j=650 (c) sum j n_j=650m (d) sum C(j,2)n_j",
         "PASS" if sum(idfails.values()) == 0 else "FAIL",
         f"violations: {dict(idfails) or 'none'} over {sum(len(good[m]) for m in (2,3,4))} samples")
    for m in (2, 3, 4):
        if idstore[m]:
            s = idstore[m]
            note(f"m={m} moment values",
                 "PASS" if (s["d_pairs"] == s["expect_d"] and s["b_sum"] == s["expect_b"]
                            and s["c_first"] == s["expect_c"]) else "FAIL",
                 f"sum n_j={s['b_sum']} (want {s['expect_b']}), sum j n_j={s['c_first']} "
                 f"(want {s['expect_c']}), sum C(j,2) n_j={s['d_pairs']} "
                 f"(formula |S|q(m(q-1)+1)/2={s['expect_d']}; K1520 N=650 reading="
                 f"{s['expect_d_N650_reading']}), sum (j-m)^2 n_j={s['e_y2']}")

    # ---------------- profile distribution ----------------------------------
    prof = {}
    for m in (2, 3, 4):
        cnt = Counter(tuple(r["nj"]) for r in good[m])
        sigs = defaultdict(set)
        ex = {}
        for r in good[m]:
            sigs[tuple(r["nj"])].add(r["sig"])
            ex.setdefault(tuple(r["nj"]), r["mask"])
        table = []
        for njv, c in cnt.most_common():
            pts = [p for p in range(NPTS) if (ex[njv] >> p) & 1]
            table.append(dict(nj=list(njv), count=c,
                              distinct_signatures=len(sigs[njv]),
                              sum=sum(njv),
                              first=sum(j * njv[j] for j in range(len(njv))),
                              pairs=sum(j * (j - 1) // 2 * njv[j] for j in range(len(njv))),
                              example_points=pts))
        prof[m] = dict(distinct=len(cnt), table=table,
                       samples=len(good[m]),
                       distinct_signatures=len({r["sig"] for r in good[m]}))
        note(f"m={m}: distinct n_j profiles", "PASS" if len(cnt) > 1 else "NOTE",
             f"{len(cnt)} distinct profiles among {len(good[m])} samples; "
             f"{len({r['sig'] for r in good[m]})} distinct Sp-invariant point signatures")

    # split by construction style (m=3)
    split = {}
    for cid in ("random", "spread"):
        sub = [r for r in good[3] if r["cid"] == cid]
        split[cid] = dict(samples=len(sub),
                          distinct=len({tuple(r["nj"]) for r in sub}),
                          profiles={str(list(k)): v for k, v in
                                    Counter(tuple(r["nj"]) for r in sub).most_common()})
    note("m=3: profiles by construction style", "PASS",
         "; ".join(f"{k}: {v['samples']} samples, {v['distinct']} profiles"
                   for k, v in split.items()))

    # ---------------- Sp(4,5)-equivariance control ---------------------------
    rng = random.Random(999)
    eq_ok = True
    eq_detail = []
    for m in (2, 3, 4):
        r = good[m][0]
        mask = r["mask"]
        nj0 = r["nj"]
        for _ in range(3):
            # compose three random symplectic transvections
            perm = list(range(NPTS))
            for _t in range(3):
                v = g["pts"][rng.randrange(NPTS)]
                tau = W.transvection_perm(g, v, rng)
                perm = [tau[perm[p]] for p in range(NPTS)]
            nm = 0
            for p in range(NPTS):
                if (mask >> p) & 1:
                    nm |= 1 << perm[p]
            same = W.nj_vector(g, nm, 2 * m) == nj0
            eq_ok = eq_ok and same
            eq_detail.append(f"m={m}:{'ok' if same else 'DIFF'}")
    note("n_j invariant under Sp(4,5) (random transvection images)",
         "PASS" if eq_ok else "FAIL", " ".join(eq_detail))

    # ---------------- save --------------------------------------------------
    out = dict(
        meta=dict(q=Q, dim=4, points=NPTS, isotropic_lines=ISO,
                  nonisotropic_lines=NON, pg_lines=len(g["lines"]),
                  group_order_Sp45=Q ** 4 * (Q * Q - 1) * (Q ** 4 - 1),
                  n_samples=len(recs), processes=procs,
                  python=platform.python_version(),
                  generated=time.strftime("%Y-%m-%dT%H:%M:%S")),
        identities={f"m={m}": idstore[m] for m in (2, 3, 4)},
        profiles={f"m={m}": prof[m] for m in (2, 3, 4)},
        m3_split_by_construction=split,
        samples=[{k: v for k, v in r.items() if k != "mask"} for r in recs],
        verification_log=log,
    )
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "nj_profiles.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    note("output", "PASS", "nj_profiles.json written")
    print(f"total {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
