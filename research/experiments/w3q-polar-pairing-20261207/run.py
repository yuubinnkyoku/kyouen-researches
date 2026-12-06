"""Polar-pairing identity for m-ovoids of W(3,q): witnesses and verification.

The identity (proved in the companion knowledge item):

    for every line M of PG(3,q) and every m-ovoid S of W(3,q),
        |S cap M| + |S cap M^perp| = 2m.

For isotropic M this is the definition (M = M^perp, |S cap M| = m); for
non-isotropic M it is a genuine statement, and it forces

    |S cap M| <= 2m   for every non-isotropic M.

The bound is vacuous exactly when 2m >= q+1, i.e. at the hemisystem value
m = (q+1)/2 and above.  So the tests that can fail are the cases m < (q+1)/2.

This driver finds witnesses by local search, verifies them against every W-line,
and then checks the identity on *all* lines of PG(3,q).
"""

import argparse
import json
import time

import pg
import search


def witness_record(G, S, m):
    bad, hist = G.verify_pairing(S, m)
    return {
        "movoid": G.is_movoid(S, m),
        "size": bin(S).count("1"),
        "expected_size": m * (G.q * G.q + 1),
        "identity_violations": len(bad),
        "violations": bad[:10],
        "nonisotropic_histogram": {str(k): v for k, v in sorted(hist.items())},
        "max_k": max(hist) if hist else None,
        "bound_2m": 2 * m,
        "bound_attained": any(k == 2 * m for k in hist),
        "bitmask_hex": format(S, "x"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--ms", type=int, nargs="+", required=True)
    ap.add_argument("--witnesses", type=int, default=3)
    ap.add_argument("--steps", type=int, default=120000)
    ap.add_argument("--restarts", type=int, default=6)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    t0 = time.time()
    G = pg.Geometry(args.q)
    q = args.q
    print("q=%d points=%d lines=%d isotropic=%d nonisotropic=%d polar_pairs=%d (%.1fs)"
          % (q, len(G.pts), len(G.lines), len(G.iso), len(G.noniso), len(G.pairs),
             time.time() - t0), flush=True)

    report = {
        "q": q,
        "points": len(G.pts),
        "lines_total": len(G.lines),
        "lines_isotropic": len(G.iso),
        "lines_nonisotropic": len(G.noniso),
        "polar_pairs": len(G.pairs),
        "gauss_binom_4_2": pg.gauss_binom(4, 2, q),
        "w_line_count_formula": (q + 1) * (q * q + 1),
        "families": {},
    }

    for m in args.ms:
        entry = {"m": m, "bound_2m": 2 * m, "q_plus_1": q + 1,
                 "bound_vacuous": 2 * m >= q + 1, "witnesses": []}
        seen = set()
        for seed in range(args.witnesses * 3):
            if len(seen) >= args.witnesses:
                break
            t = time.time()
            S = search.anneal(G, m, seed=seed, steps=args.steps,
                              restarts=args.restarts)
            if S is None:
                print("  m=%d seed=%d: no witness (%.1fs)"
                      % (m, seed, time.time() - t), flush=True)
                continue
            if not G.is_movoid(S, m):
                print("  m=%d seed=%d: local search returned a non-solution -- BUG"
                      % (m, seed), flush=True)
                raise SystemExit(1)
            if S in seen:
                continue
            seen.add(S)
            rec = witness_record(G, S, m)
            rec["seed"] = seed
            entry["witnesses"].append(rec)
            print("  m=%d seed=%d: |S|=%d violations=%d max_k=%d hist=%s"
                  % (m, seed, rec["size"], rec["identity_violations"], rec["max_k"],
                     rec["nonisotropic_histogram"]), flush=True)
        entry["found"] = len(entry["witnesses"])
        entry["all_histograms_equal"] = (
            len({json.dumps(w["nonisotropic_histogram"], sort_keys=True)
                 for w in entry["witnesses"]}) == 1)
        report["families"]["m%d" % m] = entry
        print("  m=%d: %d distinct witnesses, histograms equal=%s"
              % (m, entry["found"], entry["all_histograms_equal"]), flush=True)

    with open(args.out, "w", newline="\n") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%.1fs)" % (args.out, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
