"""Dump a quotient.py Model as a plain-text 0/1 system for quotient_search.c.

The geometry, the orbit quotient and the fixed-line forcing all live in
quotient.py; this script only serialises the result of

    model_for(name, rep, q=7, m=3, force=True)

(the one call the task fixes) so the C enumerator never re-implements any
geometry.  Nothing here is committed; the files go to output/systems/.

File format (whitespace separated tokens, '#' starts a comment):

    name        <string>
    side        points|lines
    q           <int>
    m           <int>
    order       <int>
    target_size <int>
    nvars       <int>
    ncons       <int>
    trivial_fail 0|1
    forced      <var> <value>          (repeated, one per forced variable)
    c           <rhs> <nterms> <v> <w> <v> <w> ...   (repeated, ncons times)

Terms inside a constraint are sorted by variable index, exactly as
Model.cons stores them.
"""
import argparse
import json
from pathlib import Path

import quotient as Q

HERE = Path(__file__).resolve().parent
SYS_DIR = HERE / "output" / "systems"

IDENT = [1, 0, 0, 0,
         0, 1, 0, 0,
         0, 0, 1, 0,
         0, 0, 0, 1]


def load_reps():
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(Q.SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]
    return reps


def build(name, q, m, side, reps):
    """The exact call the task specifies, with the calibration special case."""
    if name == "W33-identity-m2":
        rep, q, m = IDENT, 3, 2
    else:
        rep = reps[name]
    return Q.model_for(name, rep, q=q, m=m, verbose=True, force=True, side=side)


def system_lines(name, info, mod):
    out = []
    out.append("# quotient_search system dump")
    out.append(f"# cell {name}  side {info['side']}  q {info['q']}  m {info['m']}")
    out.append("# weights are general; no equation is assumed unit-weight")
    out.append(f"name {name}")
    out.append(f"side {info['side']}")
    out.append(f"q {info['q']}")
    out.append(f"m {info['m']}")
    out.append(f"order {info['order']}")
    out.append(f"target_size {info['target_size']}")
    out.append(f"nvars {mod.nvars}")
    out.append(f"ncons {len(mod.cons)}")
    out.append(f"trivial_fail {1 if mod.trivial_fail else 0}")
    for v in sorted(mod.forced):
        out.append(f"forced {v} {mod.forced[v]}")
    for rhs, terms in mod.cons:
        parts = [f"c {rhs} {len(terms)}"]
        for v, w in terms:
            parts.append(f"{v} {w}")
        out.append(" ".join(parts))
    return out


def profile(mod):
    from collections import Counter
    sizes = Counter(len(t) for _r, t in mod.cons)
    weights = Counter(w for _r, t in mod.cons for _v, w in t)
    rhs = Counter(r for r, _t in mod.cons)
    return (dict(sorted(sizes.items())), dict(sorted(weights.items())),
            dict(sorted(rhs.items())))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", required=True)
    ap.add_argument("--side", choices=["points", "lines"], default="points")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    reps = load_reps()
    SYS_DIR.mkdir(parents=True, exist_ok=True)
    mod, info, _geo = build(args.cell, 7, 3, args.side, reps)
    path = Path(args.out) if args.out else SYS_DIR / f"{args.cell}_{args.side}.txt"

    lines = system_lines(args.cell, info, mod)
    path.write_text("\n".join(lines) + "\n")

    sizes, weights, rhs = profile(mod)
    used = set()
    for _r, terms in mod.cons:
        for v, _w in terms:
            used.add(v)
    unconstrained = [v for v in range(mod.nvars)
                     if v not in used and v not in mod.forced]
    print(f"[{args.cell}/{args.side}] wrote {path}")
    print(f"    nvars={mod.nvars} ncons={len(mod.cons)} "
          f"trivial_fail={mod.trivial_fail} forced={len(mod.forced)} "
          f"unconstrained_vars={len(unconstrained)}")
    print(f"    equation sizes {sizes}")
    print(f"    rhs {rhs}")
    print(f"    weights {weights}")
    print(f"    terms {sum(len(t) for _r, t in mod.cons)}")
    if unconstrained:
        # A variable in no equation is free: solutions would come in pairs.
        # None of the cells used here has one, but say so loudly if it happens.
        print(f"    WARNING unconstrained variables present: {unconstrained[:10]}")


if __name__ == "__main__":
    main()
