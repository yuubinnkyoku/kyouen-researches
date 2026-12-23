"""mismatch_sweep.py — exact-sweep verification of the same-mod-4
winner-mismatch rays found by mismatch_scan.py.

For each requested t, sweeps the band-n ray k_n = 2*floor(rho)+2+2n
(n = 0..6) with the published exact-integer candidate-window sweep
(ray_sweep_gen.sweep_ray, semantics identical to the ktpi true-center
sweep), classifies the true winner of each band from the exact integers,

  band 0:  ZS    iff min(Wshadow, Wdiag) >= minTT   (FAIL-cand)
           diag  iff Wdiag <= min(Wshadow, ...) < minTT
  band n >= 1:    D_n   iff Wshadow <= Wdiag and shadow_rungs == D_n set
                  diag  iff Wdiag < Wshadow
                  TP-OTHER otherwise (reported, would be a new finding)

and compares with the closed-form model prediction (bprime_model).
Also records the exact W ratios that bracket the crossover.

Usage: mismatch_sweep.py OUT_JSONL OUT_TXT T1 T2 ...
(resume-safe: skips (t, band) already present in OUT_JSONL)
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import bprime_model as bm
import ray_sweep_gen as rsg


def kappa_of(k):
    return k % 8


def classify(rec, n):
    minTT = int(rec["minTT"])
    Wsh = int(rec["Wshadow"])
    Wd = int(rec["Wdiag"])
    wbest = min(Wsh, Wd)
    diag_set = sorted(set(p[0] for p in rec["diag_rungs"]))
    if n == 0:
        if wbest >= minTT:
            return "ZS"
        if Wd <= Wsh:
            return "diag"
        return "TP-OTHER"
    if Wd < Wsh:
        return "diag"
    if Wd == Wsh:
        # tie: the same window found by both sweeps (tp-subsumption) -> diag
        return "diag" if sorted(set(rec["shadow_rungs"])) == diag_set else "TP-OTHER"
    if rec["shadow_rungs"] == bm.d_n_rungs(rec["k"], n):
        return "D_n"
    return "TP-OTHER"


def main():
    out_jsonl = sys.argv[1]
    out_txt = sys.argv[2]
    ts = [int(a) for a in sys.argv[3:]]
    done = set()
    if os.path.exists(out_jsonl):
        with open(out_jsonl) as f:
            for line in f:
                try:
                    r = json.loads(line)
                    done.add((r["t"], r["band_n"]))
                except Exception:
                    pass
    records = []
    for t in ts:
        phi = math.atan(1.0 / t)
        rho = math.pi / (2.0 * phi)
        fl = int(math.floor(rho))
        s = bm.sstar_of_t(t)
        for n in range(7):
            if (t, n) in done:
                continue
            k = 2 * fl + 2 + 2 * n
            rec = rsg.sweep_ray(k, t, fam="mismatch", j=None)
            rec["band_n"] = n
            rec["model_winner"] = bm.model_winner(t, n, s)
            rec["sweep_winner"] = classify(rec, n)
            rec["model_root_sn"], rec["root_ok"] = bm.root_sn(t, n)
            records.append(rec)
            with open(out_jsonl, "a") as f:
                f.write(json.dumps(rec) + "\n")
            print("t=%d band=%d k=%d kappa=%d s*=%.9f sweep=%s model=%s "
                  "shadow_ratio=%.9f Wdiag/minTT=%.9f" %
                  (t, n, k, k % 8, s, rec["sweep_winner"], rec["model_winner"],
                   rec["shadow_ratio"], float(rec["Wdiag"]) / float(rec["minTT"])),
                  flush=True)
    # summary table
    out = []
    out.append("mismatch_sweep.py — exact-sweep verification of winner-mismatch rays")
    out.append("winner mismatch = observable consequence of the B' n^2 term:")
    out.append("bands n and n+4 share kappa and n mod 4, so all O(phi)/O(phi^2)")
    out.append("terms cancel and s*_{n+4} - s*_n = sqrt2*((n+4)^2-n^2)*phi^2 + O(phi^3).")
    out.append("")
    out.append("     t | band |     k | kap | s*(t)       | model s*_n   "
               "| sweep winner | model winner | match")
    nmatch = ntot = 0
    for rec in records:
        t, n = rec["t"], rec["band_n"]
        ok = rec["sweep_winner"] == rec["model_winner"]
        ntot += 1
        nmatch += ok
        out.append("%7d | %4d | %5d | %3d | %.9f | %.9f | %-11s | %-11s | %s"
                   % (t, n, rec["k"], rec["kmod8"], rec["s_frac"],
                      rec["model_root_sn"], rec["sweep_winner"],
                      rec["model_winner"], "OK" if ok else "MISMATCH"))
    out.append("")
    out.append("winner classification: %d/%d match model" % (nmatch, ntot))
    # mismatch-pair summary
    out.append("")
    out.append("same-mod-4 pair summary at each swept t:")
    byt = {}
    for rec in records:
        byt.setdefault(rec["t"], {})[rec["band_n"]] = rec
    for t in sorted(byt):
        row = ["t=%d:" % t]
        for n in (0, 1, 2):
            a, b = byt[t].get(n), byt[t].get(n + 4)
            if a and b:
                tag = {"diag": "d", "D_n": "D", "ZS": "Z", "TP-OTHER": "?"}
                row.append("(%d,%d): %s%s" % (n, n + 4, tag[a["sweep_winner"]],
                                             tag[b["sweep_winner"]]))
        out.append("  " + "  ".join(row))
    out.append("  (d = diagonal window wins, D = D_n dip window wins, Z = ZS/FAIL-cand)")
    out.append("  predicted mismatch pattern inside window (s*_n, s*_{n+4}): dD")
    txt = "\n".join(out) + "\n"
    with open(out_txt, "a") as f:
        f.write(txt)
    print(txt)


if __name__ == "__main__":
    main()
