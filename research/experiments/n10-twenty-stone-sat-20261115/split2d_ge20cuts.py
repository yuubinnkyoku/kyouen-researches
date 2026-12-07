#!/usr/bin/env python3
"""Generate the |S n T| = j x |S n U| = j' (j, j' = 0..9) exhaustive 2-D case
split of n10_ge20_cuts.cnf.

Refines the published 1-D split (split_ge20cuts.py, |S n T| = j only) by also
pinning the identity-image U-block counter. The base CNF enforces both
|S n T| <= 9 and |S n U| <= 9 (at-most-9 cut units), so the 100 pairs
(j, j') cover every model of the base CNF: all-UNSAT over the 100 sub-CNFs
proves the base CNF UNSAT (same soundness argument as the 1-D split, one
level finer). Each sub-CNF differs from the base by 2-4 unit clauses.

Purpose: reset-resilience. The 1-D sub-instances may each run ~1h on the
1.0-CPU sandbox and die to environment resets before deciding; 100 finer
sub-instances are expected to decide in minutes each, and the per-instance
record file makes progress durable across resets and sessions.
"""
import hashlib
from build_n10_cuts import T, U, d4_images

BASE = "n10_ge20_cuts.cnf"
NT = len(T)  # 19
NU = len(U)  # 20


def cut_specs():
    return sorted(d4_images(T) | d4_images(U), key=lambda f: sorted(f)[:1])


def block_offset(target):
    specs = cut_specs()
    off = 2100
    tf = frozenset(target)
    for f in specs:
        if f == tf:
            return off
        off += len(f) * 10
    raise RuntimeError("target image not found among cut blocks")


def units_for(boff, ncells, j):
    """Exact-pin |S n block| = j via the block's final counter row."""
    if j == 0:
        return [-(boff + (ncells - 1) * 10 + 1)]
    return [boff + (ncells - 1) * 10 + j, -(boff + (ncells - 1) * 10 + j + 1)]


def main():
    with open(BASE) as fh:
        lines = fh.read().splitlines()
    header = lines[0].split()
    assert header[:4] == ["p", "cnf", "5220", "74020"], header
    body = lines[1:]
    assert len(body) == 74020, len(body)

    boff_T = block_offset(T)
    boff_U = block_offset(U)
    # sanity: each block's at-most-9 negative unit must be a clause
    assert f"-{boff_T + (NT - 1) * 10 + 10} 0" in body, "T-block final unit not found"
    assert f"-{boff_U + (NU - 1) * 10 + 10} 0" in body, "U-block final unit not found"
    total = 2100 + sum(len(f) * 10 for f in cut_specs())
    assert total == 5220, total

    out = {}
    for j in range(10):
        for jp in range(10):
            units = units_for(boff_T, NT, j) + units_for(boff_U, NU, jp)
            unit_lines = ["%d 0" % u for u in units]
            text = "p cnf 5220 %d\n" % (len(body) + len(units)) + "\n".join(body + unit_lines) + "\n"
            name = "n10_ge20_cuts_tj%du%d.cnf" % (j, jp)
            with open(name, "w") as fh:
                fh.write(text)
            out[(j, jp)] = {"file": name, "units": units, "md5": hashlib.md5(text.encode()).hexdigest()}
    with open("split2d_gen.log", "w") as fh:
        for (j, jp), v in sorted(out.items()):
            fh.write("%d %d %s %s\n" % (j, jp, v["units"], v["md5"]))
    print("wrote 100 sub-CNFs; md5s in split2d_gen.log")
    # consistency vs the published 1-D split: projecting out the U units of
    # (j, j') leaves exactly the 1-D tj units; report a few spot md5s
    for (j, jp) in [(0, 0), (5, 5), (9, 9)]:
        print(j, jp, out[(j, jp)]["units"], out[(j, jp)]["md5"])
    return out


if __name__ == "__main__":
    main()
