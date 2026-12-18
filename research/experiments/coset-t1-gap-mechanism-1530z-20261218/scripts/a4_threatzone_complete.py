#!/usr/bin/env python3
"""CORRECTED threat-zone census (addendum 4): complete enumeration.

Replaces the published threatzone-20000 census, whose anchor-box enumeration
was INCOMPLETE (see a4_lib.py docstring): a config was found only if some
point of B anchored it from the lower-left. This census enumerates ALL
5-subsets with span <= W+6 for every W=2 mod 4 gap class m <= 20000,
records type / quadrant membership / R_x / R_y / span / span_rot / delta,
checks the quadrant identity of Theorem Q (span_rot == R_x + R_y and
delta == min(R_x, R_y) >= 8 for closed-quadrant configs), and counts how many
in-zone configs the published census missed.

Checkpoint: writes one JSON line per class to outputs/a4-threatzone-20000.jsonl;
rerun skips classes already present. Output CSV: outputs/a4-threatzone-configs-20000.csv
(written at the end from the JSONL).
"""
import sys, json, os, csv, itertools, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from kyouen_lib import spf_sieve, coset_B
from a4_lib import complete_inzone, subset_spans, structure, quadrant_of

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "a4-threatzone-20000.jsonl")


def published_inzone(pts, Wl):
    """The published (buggy) anchor-box enumeration, for miss quantification."""
    subs = set()
    for (x0, y0) in pts:
        inbox = [p for p in pts if x0 <= p[0] <= x0 + Wl and y0 <= p[1] <= y0 + Wl]
        if len(inbox) < 5:
            continue
        for comb in itertools.combinations(inbox, 5):
            xs = [p[0] for p in comb]
            ys = [p[1] for p in comb]
            sp = max(max(xs) - min(xs), max(ys) - min(ys))
            if sp <= Wl:
                subs.add(tuple(sorted(comb)))
    return subs


def main():
    LIMIT = 20000
    spf = spf_sieve(LIMIT + 1)
    with open(os.path.join(HERE, "..", "outputs", "census-w2-20000.csv")) as f:
        rd = csv.DictReader(f)
        rows = [[int(d["m"]), int(d["size"]), int(d["W"]), int(d["D"]), int(d["gap"])] for d in rd]

    done = set()
    if os.path.exists(OUT):
        with open(OUT) as f:
            for line in f:
                try:
                    done.add(json.loads(line)["m"])
                except Exception:
                    pass
    todo = [r for r in rows if r[0] not in done]
    print(f"classes total {len(rows)}, done {len(done)}, todo {len(todo)}", flush=True)
    t0 = time.time()
    with open(OUT, "a") as f:
        for idx, r in enumerate(todo):
            m, W, D = r[0], r[2], r[3]
            B = coset_B(m, spf)
            if len(B) < 5:
                continue
            Wl = W + 6
            subs = complete_inzone(B, Wl)
            pub = published_inzone(sorted(B), Wl)
            rec = {"m": m, "W": W, "D": D, "n_inzone": len(subs),
                   "n_published": len(pub), "n_missed": len(subs) - len(pub & subs)}
            threats = []
            q_ok = True
            q_n = 0
            cfg_rows = []
            deltaby = {"top": Counter(), "edge": Counter(), "arc": Counter(), "other": Counter()}
            for S in subs:
                sp, srot, rx, ry = subset_spans(S)
                ty = structure(S, m)
                quads = quadrant_of(S)
                delta = srot - sp
                deltaby[ty][delta] += 1
                cfg_rows.append([m, ty, sp, srot, delta, rx, ry, "|".join(quads)])
                if quads:
                    q_n += 1
                    if not (srot == rx + ry and delta == min(rx, ry) and delta >= 8):
                        q_ok = False
                        rec["q_violation"] = [list(p) for p in S]
                if srot <= Wl:
                    threats.append([list(p) for p in S])
            rec["threats"] = threats
            rec["n_quadrant"] = q_n
            rec["q_identity_ok"] = q_ok
            rec["delta_hist"] = {k: dict(v) for k, v in deltaby.items()}
            f.write(json.dumps(rec) + "\n")
            f.flush()
            if (idx + 1) % 50 == 0:
                el = time.time() - t0
                print(f"  {idx+1}/{len(todo)} elapsed {el:.0f}s", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
