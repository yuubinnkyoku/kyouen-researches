"""K(s) ladder for the doily GQ(2,2), for the even-q contrast with W(3,3).

K(s) = max |S| with |S ∩ L| <= s for every line, computed by full enumeration of
all 2^15 subsets, together with the counting ceiling s(q^2+1) = 5s and whether
that ceiling is attained (attained iff every line has exactly s points of S).
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

pairs = [(i, j) for i in range(1, 7) for j in range(i + 1, 7)]
idx = {p: k for k, p in enumerate(pairs)}
N = len(pairs)


def partitions(items):
    if not items:
        yield []
        return
    a = items[0]
    for k in range(1, len(items)):
        b = items[k]
        rest = items[1:k] + items[k + 1 :]
        for tail in partitions(rest):
            yield [(a, b)] + tail


lines = []
for part in partitions(list(range(1, 7))):
    m = 0
    for a, b in part:
        m |= 1 << idx[(min(a, b), max(a, b))]
    lines.append(m)
lines = sorted(set(lines))
POP = [bin(m).count("1") for m in range(1 << N)]

ladder = {}
for s in range(0, 4):
    best = -1
    count = 0
    exact = 0
    for m in range(1 << N):
        inter = [POP[m & L] for L in lines]
        if max(inter) <= s:
            k = POP[m]
            if k > best:
                best, count, exact = k, 1, 0
            elif k == best:
                count += 1
            if k == 5 * s and min(inter) == s:
                exact += 1
    # count the extremal sets and how many have every line exactly s
    n_ext = 0
    n_exact = 0
    for m in range(1 << N):
        if POP[m] != best:
            continue
        inter = [POP[m & L] for L in lines]
        if max(inter) <= s:
            n_ext += 1
            if min(inter) == s:
                n_exact += 1
    ladder[str(s)] = {
        "ceiling": 5 * s,
        "K": best,
        "attained_ceiling": best == 5 * s,
        "count_extremal": n_ext,
        "count_with_every_line_exactly_s": n_exact,
    }
    print(f"s={s}: ceiling {5*s}, K={best}, extremal {n_ext}, every-line-exactly-s {n_exact}")

result = {"board": {"points": N, "lines": len(lines), "line_size": 3}, "ladder": ladder}
(OUT / "doily_ladder.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", OUT / "doily_ladder.json")
