"""Structural identification of the maximal safe sets of the doily games.

s = 1 : maximal safe sets should be the 6 ovoids (stars at a vertex, size 5)
        and the 20 triads (the three pairs of a 3-element subset, size 3).
s = 2 : maximal safe sets of size 10 should be the complements of the 6 ovoids;
        the other sizes are recorded so that they can be matched against the
        minimal blocking sets.

Also reports, for s = 2, the complement size of every maximal safe set and
checks minimality of the complement as a blocking set by brute force.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

PAIRS = [(i, j) for i in range(1, 7) for j in range(i + 1, 7)]
IDX = {p: k for k, p in enumerate(PAIRS)}
N = len(PAIRS)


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


LINES = []
for part in partitions(list(range(1, 7))):
    m = 0
    for a, b in part:
        m |= 1 << IDX[(min(a, b), max(a, b))]
    LINES.append(m)
LINES = sorted(set(LINES))
POP = [bin(m).count("1") for m in range(1 << N)]
FULL = (1 << N) - 1


def is_safe(m: int, s: int) -> bool:
    return all(POP[m & L] <= s for L in LINES)


def bits(m: int) -> list[tuple[int, int]]:
    return [PAIRS[i] for i in range(N) if (m >> i) & 1]


def classify_partial_spread(m: int) -> str:
    b = bits(m)
    common = set(b[0]) & set(b[1])
    for e in b[2:]:
        common &= set(e)
    if len(b) == 5 and common:
        return "ovoid(star)"
    verts = {v for e in b for v in e}
    if len(b) == 3 and len(verts) == 3:
        return "triad(triangle)"
    return "other"


def main() -> None:
    out: dict = {}

    # ---- s = 1 ----
    max1 = [m for m in range(1 << N) if is_safe(m, 1) and all(
        not is_safe(m | (1 << x), 1) for x in range(N) if not (m >> x) & 1
    )]
    cls: dict[str, int] = {}
    for m in max1:
        c = classify_partial_spread(m)
        cls[c] = cls.get(c, 0) + 1
    print("s=1 maximal safe sets:", len(max1), cls)
    out["s1_maximal_counts"] = cls
    assert set(cls) == {"ovoid(star)", "triad(triangle)"}, cls

    # ---- s = 2 ----
    max2 = [m for m in range(1 << N) if is_safe(m, 2) and all(
        not is_safe(m | (1 << x), 2) for x in range(N) if not (m >> x) & 1
    )]
    by_size: dict[int, list[int]] = {}
    for m in max2:
        by_size.setdefault(POP[m], []).append(m)
    print("s=2 maximal safe sets by size:", {k: len(v) for k, v in by_size.items()})

    complement_sizes: dict[str, int] = {}
    min_block_examples: dict[str, list[str]] = {}
    for k, ms in sorted(by_size.items()):
        c = FULL ^ ms[0]
        complement_sizes[str(k)] = POP[c]
        # check every proper subset of the complement fails to block
        minimal = True
        for x in range(N):
            if not (c >> x) & 1:
                continue
            sub = c & ~(1 << x)
            if all(POP[sub & L] > 0 for L in LINES):
                minimal = False
                break
        all_minimal = all(
            all(
                not all(POP[((FULL ^ m) & ~(1 << x)) & L] > 0 for L in LINES)
                for x in range(N)
                if ((FULL ^ m) >> x) & 1
            )
            for m in ms
        )
        print(f"  size {k:2d}: {len(ms):3d} sets, complement size {POP[c]:2d}, "
              f"complement blocking-minimal on sample={minimal}, all_minimal={all_minimal}")
        out.setdefault("s2_complement_size", {})[str(k)] = POP[c]
        out.setdefault("s2_complement_minimal", {})[str(k)] = all_minimal

    # are the 10-element maximal sets exactly complements of ovoids?
    ovoids = [m for m in range(1 << N) if POP[m] == 5 and is_safe(m, 1)]
    assert len(ovoids) == 6
    comp_ovoids = {FULL ^ o for o in ovoids}
    got = set(by_size.get(10, []))
    print("maximal 10-sets == complements of ovoids:", got == comp_ovoids)
    out["s2_size10_equals_complement_ovoids"] = got == comp_ovoids

    # maximal 9-sets: what do their complements look like?
    ex = by_size.get(9, [])[:3]
    out["s2_size9_examples"] = [
        {"set": [[int(a), int(b)] for a, b in bits(m)],
         "complement": [[int(a), int(b)] for a, b in bits(FULL ^ m)]}
        for m in ex
    ]
    print("size-9 example complement:", out["s2_size9_examples"][0]["complement"])

    (OUT / "doily_identify.json").write_text(
        json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("wrote", OUT / "doily_identify.json")


if __name__ == "__main__":
    main()
