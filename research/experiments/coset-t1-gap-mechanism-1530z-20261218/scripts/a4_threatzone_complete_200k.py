#!/usr/bin/env python3
"""Addendum-4: COMPLETE threat-zone census for all W=2 mod 4 gap classes
m <= 200000 (checkpointed), superseding the m <= 20000 published census.

For every class in outputs/a4-w2-200000.jsonl: complete in-zone enumeration
(span <= W+6, a4_lib.complete_inzone), recording per config: type, quadrant
membership, R_x, R_y, span, span_rot, delta, double-top flag (axis point +
two horizontal pairs), and for edge configs the single-rung adjacency.

Per-class JSONL:  outputs/a4-threatzone-200000.jsonl
Config JSONL:    outputs/a4-threatzone-configs-200000.jsonl (incremental)
Config CSV:      outputs/a4-threatzone-configs-200000.csv (built at end)
"""
import sys, json, os, csv, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from kyouen_lib import spf_sieve, coset_B
from a4_lib import complete_inzone, subset_spans, structure, quadrant_of

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "a4-threatzone-200000.jsonl")
CFGJ = os.path.join(HERE, "..", "outputs", "a4-threatzone-configs-200000.jsonl")
CFG = os.path.join(HERE, "..", "outputs", "a4-threatzone-configs-200000.csv")


def is_doubletop(S, m):
    """Axis point (0,+-m) + two horizontal pairs {(a,y),(−a,y)}."""
    pts = set((int(p[0]), int(p[1])) for p in S)
    if (0, m) not in pts and (0, -m) not in pts:
        return False
    byy = {}
    for (x, y) in pts:
        byy.setdefault(y, []).append(x)
    pairs = [v for v in byy.values() if len(v) == 2 and v[0] == -v[1] and v[0] != 0]
    return len(pairs) == 2 and len(pts) == 5


def edge_single_rungs(S):
    """For edge configs: (single rung x, pair rung xs)."""
    byx = {}
    for (x, y) in set((int(p[0]), int(p[1])) for p in S):
        byx.setdefault(x, []).append(y)
    pairx = sorted(x for x, v in byx.items() if len(v) == 2 and v[0] == -v[1])
    singx = [x for x, v in byx.items() if len(v) == 1]
    if len(pairx) == 2 and len(singx) == 1:
        return singx[0], pairx
    return None, None


def main():
    import sys as _s
    global OUT, CFGJ, CFG
    inp = _s.argv[1] if len(_s.argv) > 1 else os.path.join(HERE, "..", "outputs", "a4-w2-200000.jsonl")
    limit = 200001
    if "1000000" in inp:
        limit = 1000001
        OUT = os.path.join(HERE, "..", "outputs", "a4-threatzone-1000000.jsonl")
        CFGJ = os.path.join(HERE, "..", "outputs", "a4-threatzone-configs-1000000.jsonl")
        CFG = os.path.join(HERE, "..", "outputs", "a4-threatzone-configs-1000000.csv")
    spf = spf_sieve(limit)
    with open(inp) as f:
        rows = [json.loads(l) for l in f]
    done = set()
    if os.path.exists(OUT):
        with open(OUT) as f:
            for line in f:
                try:
                    done.add(json.loads(line)["m"])
                except Exception:
                    pass
    todo = [r for r in rows if r["m"] not in done]
    print(f"classes {len(rows)}, done {len(done)}, todo {len(todo)}", flush=True)
    t0 = time.time()
    with open(OUT, "a") as f, open(CFGJ, "a") as fc:
        for idx, r in enumerate(todo):
            m, W, D = r["m"], r["W"], r["D"]
            B = coset_B(m, spf)
            Wl = W + 6
            subs = complete_inzone(B, Wl)
            rec = {"m": m, "W": W, "D": D, "n_inzone": len(subs)}
            threats = []
            q_ok = True
            q_n = 0
            n_dt = 0
            dt_min_delta = None
            edge_small = []  # edge configs with span <= W+2
            deltaby = {"top": Counter(), "edge": Counter(), "arc": Counter(), "other": Counter()}
            for S in subs:
                sp, srot, rx, ry = subset_spans(S)
                ty = structure(S, m)
                quads = quadrant_of(S)
                delta = srot - sp
                deltaby[ty][delta] += 1
                dt = ty in ("arc", "other") and is_doubletop(S, m)
                if dt:
                    n_dt += 1
                    if dt_min_delta is None or delta < dt_min_delta:
                        dt_min_delta = delta
                crow = {"m": m, "type": ty, "span": sp, "span_rot": srot,
                        "delta": delta, "R_x": rx, "R_y": ry,
                        "quadrants": "|".join(quads), "doubletop": 1 if dt else 0}
                if ty == "edge":
                    sx, px = edge_single_rungs(S)
                    adj = 1 if (sx is not None and any(abs(sx) - abs(p) in (4, -4) for p in px)) else 0
                    crow["edge_single_adjacent"] = adj
                    crow["S"] = [list(p) for p in S]
                    if sp <= W + 2:
                        edge_small.append({"S": [list(p) for p in S], "span": sp,
                                           "span_rot": srot, "delta": delta,
                                           "single_rung": sx, "pair_rungs": px,
                                           "single_adjacent": adj})
                fc.write(json.dumps(crow) + "\n")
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
            rec["n_doubletop"] = n_dt
            rec["doubletop_min_delta"] = dt_min_delta
            rec["edge_span_le_Wp2"] = edge_small
            rec["delta_hist"] = {k: dict(v) for k, v in deltaby.items()}
            f.write(json.dumps(rec) + "\n")
            if (idx + 1) % 500 == 0:
                f.flush()
                fc.flush()
                el = time.time() - t0
                print(f"  {idx+1}/{len(todo)} elapsed {el:.0f}s", flush=True)
                if el > 240:
                    print("checkpoint stop", flush=True)
                    return
    # build CSV from config JSONL
    with open(CFGJ) as f, open(CFG, "w", newline="") as g:
        w = csv.writer(g)
        w.writerow(["m", "type", "span", "span_rot", "delta", "R_x", "R_y",
                    "quadrants", "doubletop", "edge_single_adjacent"])
        for line in f:
            d = json.loads(line)
            w.writerow([d["m"], d["type"], d["span"], d["span_rot"], d["delta"],
                        d["R_x"], d["R_y"], d["quadrants"], d["doubletop"],
                        d.get("edge_single_adjacent", "")])
    print("done", flush=True)


if __name__ == "__main__":
    main()
