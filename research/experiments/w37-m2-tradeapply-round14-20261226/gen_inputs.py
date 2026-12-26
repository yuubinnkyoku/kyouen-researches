#!/usr/bin/env python3
"""Regenerate the 282,813 round13 m2 difference trades from tracked pools.

Reads (read-only, tracked):
  research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz
  research/experiments/w37-m2-walk-round13-20261226/trades_summary.json
Writes (scratch, temporary binary inputs for apply_trades.exe):
  pool.bin     : uint32 n, then n * 7 little-endian uint64 (400-bit masks)
  trades.bin   : uint32 nt, then nt * (7 uint64 P, 7 uint64 N)
  trades_regen_summary.json

The regeneration is deterministic and is checked against the tracked
trades_summary.json: same number of unique canonical signed trades and the
same side-size histogram 44..95.
"""
from __future__ import annotations

import gzip
import json
import struct
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
POOLS = ROOT / "research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz"
TRACKED_SUMMARY = ROOT / "research/experiments/w37-m2-walk-round13-20261226/trades_summary.json"
MASK64 = (1 << 64) - 1
NWORDS = 7


def words(mask: int) -> tuple[int, ...]:
    return tuple((mask >> (64 * k)) & MASK64 for k in range(NWORDS))


def main() -> None:
    t0 = time.time()
    with gzip.open(POOLS, "rt", encoding="utf-8") as f:
        pools = json.load(f)
    # Pool order is exactly A, B, E as used by the independent tracked verifier.
    items: list[tuple[str, int, int, str]] = []
    for group in ("A", "B", "E"):
        for j, rec in enumerate(pools[group]):
            m = int(rec["hex"], 16)
            assert 0 <= m < (1 << 400)
            items.append((group, j, m, rec["hex"]))
    n = len(items)
    assert n == 1621
    masks = [it[2] for it in items]
    assert len(set(masks)) == n
    A = masks[:186]
    B = masks[186:186 + 1428]
    assert len(A) == 186 and len(B) == 1428
    print(f"loaded pools total={n} A={len(A)} B={len(B)} E=7 elapsed={time.time()-t0:.2f}s")

    # Reconstruct every difference: P=D1\\D2, N=D2\\D1.  Deduplicate signed
    # trades up to orientation: key=(min(P,N), max(P,N)); both orientations
    # are applied later by apply_trades.exe.  This is the exact add_trade()
    # canonicalisation of tracked analyze_trades.py.
    trades: dict[tuple[int, int], int] = {}
    npairs = 0
    for i in range(len(A)):
        mi = A[i]
        for j in range(i + 1, len(A)):
            mj = A[j]
            P = mi & ~mj
            N = mj & ~mi
            assert P.bit_count() == N.bit_count() and P and N and not (P & N)
            key = (P, N) if P < N else (N, P)
            trades[key] = P.bit_count()
            npairs += 1
    for i in range(len(A)):
        mi = A[i]
        for j in range(len(B)):
            mj = B[j]
            P = mi & ~mj
            N = mj & ~mi
            assert P.bit_count() == N.bit_count() and P and N and not (P & N)
            key = (P, N) if P < N else (N, P)
            trades[key] = P.bit_count()
            npairs += 1
    assert npairs == 17205 + 265608 == 282813
    assert len(trades) == 282813, len(trades)
    nt = len(trades)
    hist = Counter(trades.values())
    tracked = json.loads(TRACKED_SUMMARY.read_text())
    assert tracked["unique_trades"] == nt
    assert {str(k): v for k, v in sorted(hist.items())} == tracked["size_hist"]
    assert min(hist) == tracked["min_a"] == 44 and max(hist) == tracked["max_a"] == 95
    print(f"regenerated trades={nt} npairs={npairs} size range {min(hist)}..{max(hist)} "
          f"hist MATCHES tracked trades_summary.json elapsed={time.time()-t0:.2f}s")

    # Deterministic trade order: (side size, canonical P, N).  Has no semantic
    # effect on the application; makes runs byte-reproducible.
    ordered = sorted(((a, P, N) for (P, N), a in trades.items()), key=lambda t: (t[0], t[1], t[2]))
    assert len(ordered) == nt

    with open(HERE / "pool.bin", "wb") as f:
        f.write(struct.pack("<I", n))
        for m in masks:
            f.write(struct.pack("<7Q", *words(m)))
    with open(HERE / "trades.bin", "wb") as f:
        f.write(struct.pack("<I", nt))
        for a, P, N in ordered:
            assert P.bit_count() == a and N.bit_count() == a and not (P & N)
            f.write(struct.pack("<14Q", *words(P), *words(N)))
    summary = dict(
        pool_n=n,
        pool_groups=dict(A=186, B=1428, E=7),
        pools_sha256=__import__("hashlib").sha256(POOLS.read_bytes()).hexdigest(),
        pairs_A_A=17205,
        pairs_A_B=265608,
        pairs_total=npairs,
        unique_signed_trades=nt,
        duplicates_across_pairs=npairs - nt,
        size_hist={str(k): v for k, v in sorted(hist.items())},
        matches_tracked_trades_summary=True,
        orientation="Each record is one unordered canonical signed trade {P,N}; apply_trades applies P->N and N->P to every pool cover.",
        note="Endpoints of each originating pair are reconstructed sources; pool.bin includes only tracked A/B/E masks.",
    )
    (HERE / "trades_regen_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(f"wrote pool.bin {(HERE/'pool.bin').stat().st_size} bytes, trades.bin {(HERE/'trades.bin').stat().st_size} bytes")


if __name__ == "__main__":
    main()
