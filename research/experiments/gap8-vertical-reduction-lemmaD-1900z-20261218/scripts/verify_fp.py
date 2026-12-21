#!/usr/bin/env python3
"""Session s11 1900z: machine verification of Theorem T (vertical reduction)
and Corollary (f'') (family-A: W = 2w => D >= 2w+4).

Theorem T (universal, hand proof in proof.md):
  w2 class (W = 2 mod 4), D <= W+2  =>  some B-rung r has height W/2
  (r^2 + (W/2)^2 = m^2), and the 5-set achieving D contains (r, +-W/2).
Corollary (f''): family A class (k odd, w > 4k, m^2 = (4k^2+1)(w^2+4))
with W = 2w has no rung of height w (Lemma D below), hence D >= 2w+4.

Lemma D (universal, elementary): family A parametrization with w > 2k
admits no integer r with r^2 + w^2 = m^2:
  r^2 = m^2 - w^2 = 4(k^2 w^2 + 4k^2 + 1) => r = 2n, n^2 - (kw)^2 = 4k^2+1
  => (n-kw)(n+kw) = 4k^2+1 => 2kw <= 4k^2+1 => w <= 2k. Contradiction.

Checks:
  A. Lemma D on every census class (old 1840z + new 1900z): no r with
     r^2 + w^2 = m^2 (w = Pell parameter). Expect 0 hits.
  B. Theorem T rung scan on every class with exact W: for w2 classes,
     report rungs with height W/2 (Family V candidates) and their gaps;
     verify gap <= 2 => rung exists (vacuous unless a violation appears).
  C. Brute re-verification on ALL classes m <= 20000 (independent of the
     family A program): exact W/D, Theorem T implication, rung scan,
     w0 gap<=2 contrast (symmetric-arc mechanism, out of Theorem T scope).
  D. CE classes: W == 2w, D == W+4, gap == 4, Lemma D holds.
"""
import sys, os, json, time
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from famA_extend import factor, coset_B_big
from famA_extend2 import span_exact
from kyouen_lib import spf_sieve, coset_B, min_span

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "fpp-verify.json")
OLD_DEC = os.path.join(HERE, "..", "outputs", "famA-extend.jsonl")
OLD_EXC = os.path.join(HERE, "..", "outputs", "famA-extend-exact.jsonl")
NEW_DEC = os.path.join(HERE, "..", "outputs", "famA-extend2.jsonl")
NEW_EXC = os.path.join(HERE, "..", "outputs", "famA-extend2-exact.jsonl")


def rungs_of(B):
    """rung x -> height h (x can be negative; heights positive)."""
    rg = {}
    for (x, y) in B:
        h = abs(y)
        if x in rg:
            assert rg[x] == h
        else:
            rg[x] = h
    return rg


def main():
    t0 = time.time()
    rep = {"A_lemmaD": {"checked": 0, "hits": []},
           "B_rungscan": {"w2_classes": 0, "fv_candidates": [], "gap_le2": []},
           "C_brute": {"classes": 0, "w2": 0, "w2_rung_hits": [],
                       "w2_gap_le2": [], "w0_gap_le2": [], "implication_violations": []},
           "D_ce": []}

    # ---- collect all class records (m, k, w[, W, D, gap]) ----
    recs = {}
    for path in (OLD_DEC, NEW_DEC):
        for line in open(path):
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("status") in ("decided", "decided_slow"):
                rec = {"m": int(r["m"]), "k": r["k"], "w": int(r["w"])}
                if "W" in r:   # CE classes carry exact W/D in the decision log
                    rec["W"] = int(r["W"])
                    rec["D"] = int(r["D"])
                    rec["gap"] = int(r["gap"])
                rec["ce"] = bool(r.get("COUNTEREXAMPLE"))
                recs[str(r["m"])] = rec
    for path in (OLD_EXC, NEW_EXC):
        for line in open(path):
            try:
                r = json.loads(line)
            except Exception:
                continue
            if "W" in r:
                key = str(r["m"])
                base = recs.setdefault(key, {"m": int(r["m"]), "k": r["k"], "w": int(r["w"])})
                base["W"] = int(r["W"])
                base["D"] = int(r["D"])
                base["gap"] = int(r["gap"])
                base["ce"] = base.get("ce") or bool(r.get("COUNTEREXAMPLE"))
    print(f"loaded {len(recs)} class records", flush=True)

    # ---- A: Lemma D on every class ----
    for key, r in sorted(recs.items()):
        m, w = r["m"], r["w"]
        r2 = m * m - w * w
        s = isqrt(r2)
        rep["A_lemmaD"]["checked"] += 1
        if s * s == r2:
            rep["A_lemmaD"]["hits"].append({"m": str(m), "k": r["k"], "r": str(s)})
    print(f"A: Lemma D checked {rep['A_lemmaD']['checked']} classes, "
          f"hits {len(rep['A_lemmaD']['hits'])}", flush=True)

    # ---- B: Theorem T rung scan on classes with exact W ----
    for key, r in sorted(recs.items()):
        if "W" not in r:
            continue
        W = r["W"]
        if W % 4 != 2:
            continue
        rep["B_rungscan"]["w2_classes"] += 1
        m = r["m"]
        B = coset_B_big(m, factor(m))
        rg = rungs_of(B)
        half = W // 2
        hits = [x for (x, h) in rg.items() if h == half]
        if hits:
            rep["B_rungscan"]["fv_candidates"].append(
                {"m": str(m), "k": r["k"], "W": str(W), "gap": r["gap"],
                 "rungs": [str(x) for x in hits]})
        if r["gap"] <= 2:
            rep["B_rungscan"]["gap_le2"].append({"m": str(m), "gap": r["gap"],
                                                  "rung_exists": bool(hits)})
    print(f"B: rung scan on {rep['B_rungscan']['w2_classes']} w2 exact classes, "
          f"FV candidates {len(rep['B_rungscan']['fv_candidates'])}, "
          f"gap<=2 {len(rep['B_rungscan']['gap_le2'])} "
          f"el={time.time()-t0:.0f}s", flush=True)

    # ---- C: brute re-verification on all classes m <= 20000 ----
    spf = spf_sieve(20000)
    for m in range(5, 20001, 2):
        B = coset_B(m, spf)
        if len(B) < 5:
            continue
        rep["C_brute"]["classes"] += 1
        W = min_span(B, 5)
        rot = [(x - y, x + y) for (x, y) in B]
        D = min_span(rot, 5)
        rg = rungs_of(B)
        if W % 4 == 2:
            rep["C_brute"]["w2"] += 1
            half = W // 2
            hits = [x for (x, h) in rg.items() if h == half]
            if hits:
                rep["C_brute"]["w2_rung_hits"].append(
                    {"m": m, "W": W, "D": D, "rungs": hits})
            if D - W <= 2:
                rep["C_brute"]["w2_gap_le2"].append({"m": m, "W": W, "D": D,
                                                     "rung_exists": bool(hits)})
                if not hits:
                    rep["C_brute"]["implication_violations"].append(
                        {"m": m, "W": W, "D": D})
        else:
            if D - W <= 2:
                rep["C_brute"]["w0_gap_le2"].append({"m": m, "W": W, "D": D,
                                                     "rung_exists":
                                                     any(h == W // 2 for h in rg.values())})
        if m % 4001 == 0:
            print(f"C: at m={m} classes={rep['C_brute']['classes']} "
                  f"el={time.time()-t0:.0f}s", flush=True)
    print(f"C: brute {rep['C_brute']['classes']} classes "
          f"(w2 {rep['C_brute']['w2']}), rung hits "
          f"{len(rep['C_brute']['w2_rung_hits'])}, w2 gap<=2 "
          f"{len(rep['C_brute']['w2_gap_le2'])}, w0 gap<=2 "
          f"{len(rep['C_brute']['w0_gap_le2'])}, violations "
          f"{len(rep['C_brute']['implication_violations'])} "
          f"el={time.time()-t0:.0f}s", flush=True)

    # ---- D: CE classes ----
    for key, r in sorted(recs.items()):
        if r.get("ce"):
            m, w, W, D = r["m"], r["w"], r["W"], r["D"]
            r2 = m * m - w * w
            s = isqrt(r2)
            ok = (W == 2 * w) and (D == W + 4) and (r["gap"] == 4) and (s * s != r2)
            rep["D_ce"].append({"m": str(m), "k": r["k"], "W_eq_2w": W == 2 * w,
                                "D_eq_Wp4": D == W + 4, "gap4": r["gap"] == 4,
                                "lemmaD_ok": s * s != r2, "ok": ok})
    print(f"D: CE classes {len(rep['D_ce'])}, all ok: "
          f"{all(c['ok'] for c in rep['D_ce'])}", flush=True)

    with open(OUT, "w") as f:
        json.dump(rep, f, indent=1)
    print("written", OUT, "elapsed", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
