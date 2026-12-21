"""Extension-signature census for the doily GQ(2,2) Kyouen game.

For every safe set S and each s in {1,2} this records
  * E(S) = the set of sizes of maximal safe supersets of S,
  * the Grundy value of S,
and then reports the joint distribution, plus a direct test of the localised
parity corollary: if E(S) is contained in a single parity class, then
G(S) = (M - |S|) mod 2 for every M in E(S).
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


def run(s: int) -> dict:
    safe = bytearray(1 << N)
    for m in range(1 << N):
        safe[m] = all(POP[m & L] <= s for L in LINES)

    grundy = [0] * (1 << N)
    esize: list = [None] * (1 << N)
    sig_hist: dict[str, dict[str, int]] = {}
    theorem_checked = 0
    theorem_fail = 0
    even_class_nonzero = []

    for m in sorted(range(1 << N), key=lambda z: -POP[z]):
        if not safe[m]:
            continue
        seen = set()
        ext = set()
        maximal = True
        for x in range(N):
            if (m >> x) & 1:
                continue
            mm = m | (1 << x)
            if safe[mm]:
                maximal = False
                seen.add(grundy[mm])
                ext |= esize[mm]
        g = 0
        while g in seen:
            g += 1
        grundy[m] = g
        esize[m] = {POP[m]} if maximal else ext

        parities = {v % 2 for v in esize[m]}
        sig = "E=" + ",".join(str(v) for v in sorted(esize[m]))
        row = sig_hist.setdefault(sig, {})
        row[str(g)] = row.get(str(g), 0) + 1
        if len(parities) == 1:
            theorem_checked += 1
            pred = None
            for M in esize[m]:
                p = (M - POP[m]) % 2
                if pred is None:
                    pred = p
                elif pred != p:
                    pred = "INCONSISTENT-E"
            if pred != g % 2:
                theorem_fail += 1
                if len(even_class_nonzero) < 5:
                    even_class_nonzero.append(
                        {"size": POP[m], "E": sorted(esize[m]), "G": g}
                    )

    total = sum(sum(r.values()) for r in sig_hist.values())
    out = {
        "s": s,
        "n_safe": total,
        "signature_histogram": {
            k: {kk: vv for kk, vv in sorted(v.items(), key=lambda t: int(t[0]))}
            for k, v in sorted(sig_hist.items(), key=lambda t: t[0])
        },
        "localised_parity_checked": theorem_checked,
        "localised_parity_failures": theorem_fail,
        "localised_parity_failure_examples": even_class_nonzero,
    }
    print(f"--- s={s} : {total} safe positions, {len(sig_hist)} signatures ---")
    for sig, row in sorted(sig_hist.items()):
        print(f"  {sig:22s} {row}")
    print(
        f"  localised parity corollary: checked {theorem_checked}, "
        f"failures {theorem_fail}"
    )
    return out


def main() -> None:
    result = {f"s{s}": run(s) for s in (1, 2)}
    (OUT / "doily_signature.json").write_text(
        json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("wrote", OUT / "doily_signature.json")


if __name__ == "__main__":
    main()
