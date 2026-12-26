#!/usr/bin/env python3
"""Independent audit/classification of apply_trades.exe events (task-62).

Reads only scratch inputs/outputs and tracked files read-only:
  pools.json.gz, pool.bin, trades.bin, events.bin
  tracked wplane geometry modules / Y0 for independent validation
Writes results_summary.json and prints a detailed report.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
POOLS = ROOT / "research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz"
WPLANE_DIR = ROOT / "research/experiments/w37-3ovoid-plane-20261205"
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
NW = 7
MASK64 = (1 << 64) - 1
PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mask_words(mask: int) -> tuple[int, ...]:
    return tuple((mask >> (64 * k)) & MASK64 for k in range(NW))


def words_mask(row) -> int:
    m = 0
    for k in range(NW):
        m |= int(row[k]) << (64 * k)
    return m


def geometry():
    sys.path.insert(0, str(WPLANE_DIR))
    import wplane  # type: ignore

    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    return lines


def validate_mask(mask: int, lines):
    if mask.bit_count() != 100:
        return False, f"nlines={mask.bit_count()}"
    loads = [0] * 400
    x = mask
    while x:
        b = x & -x
        x ^= b
        l = b.bit_length() - 1
        for p in lines[l]:
            loads[p] += 1
    c = Counter(loads)
    return (c == {2: 400}), dict(sorted(c.items()))


def skew_profile(mask: int, lines, adj400) -> dict[int, int]:
    """Exact nonadjacent common-neighbour histogram on the selected 100 lines."""
    ls = []
    x = mask
    while x:
        b = x & -x
        x ^= b
        ls.append(b.bit_length() - 1)
    assert len(ls) == 100
    pos = [-1] * 400
    for i, l in enumerate(ls):
        pos[l] = i
    adj = [0] * 100
    for i, l in enumerate(ls):
        nb = adj400[l]
        a = 0
        while nb:
            b = nb & -nb
            m = b.bit_length() - 1
            nb ^= b
            if pos[m] >= 0:
                a |= 1 << pos[m]
        adj[i] = a
    h = Counter()
    for i in range(100):
        ai = adj[i]
        for j in range(i + 1, 100):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    return dict(sorted(h.items()))


def main() -> None:
    t0 = time.time()
    with gzip.open(POOLS, "rt", encoding="utf-8") as f:
        pools = json.load(f)
    items = []
    for group, expected in (("A", 186), ("B", 1428), ("E", 7)):
        assert len(pools[group]) == expected
        for j, rec in enumerate(pools[group]):
            items.append(dict(group=group, j=j, mask=int(rec["hex"], 16), hex=rec["hex"].lower(),
                              source=rec.get("source"), profile_label=rec.get("profile_label")))
    n = len(items)
    assert n == 1621
    masks = [it["mask"] for it in items]
    pool_index = {m: i for i, m in enumerate(masks)}
    assert len(pool_index) == n
    groups = [it["group"] for it in items]
    A_masks = masks[:186]
    B_masks = masks[186:186 + 1428]
    print(f"[1] loaded {n} pool covers A/B/E = 186/1428/7; elapsed {time.time()-t0:.2f}s")

    # Independent geometry validation of all 1621 explicit covers from wplane.build(7).
    lines = geometry()
    for i, m in enumerate(masks):
        ok, detail = validate_mask(m, lines)
        assert ok, (i, groups[i], detail)
    print(f"[2] revalidated 1621/1621 pool covers from wplane geometry: 100 lines, loads {{2:400}}; elapsed {time.time()-t0:.2f}s")

    # ---- binary inputs ---
    pool_raw = (HERE / "pool.bin").read_bytes()
    nbin = int(np.frombuffer(pool_raw, dtype="<u4", count=1, offset=0)[0])
    assert nbin == n
    pool_words = np.frombuffer(pool_raw, dtype="<u8", count=n * NW, offset=4).reshape(n, NW)
    for i, m in enumerate(masks):
        assert tuple(int(x) for x in pool_words[i]) == mask_words(m), i

    trade_raw = (HERE / "trades.bin").read_bytes()
    nt = int(np.frombuffer(trade_raw, dtype="<u4", count=1, offset=0)[0])
    assert nt == 282813
    tr = np.frombuffer(trade_raw, dtype="<u8", count=nt * 2 * NW, offset=4).reshape(nt, 2 * NW)
    Pwords = tr[:, :NW]
    Nwords = tr[:, NW:]
    assert not (Pwords & Nwords).any()
    p_sizes = np.array([sum(int(x).bit_count() for x in row) for row in Pwords], dtype=np.int16)
    n_sizes = np.array([sum(int(x).bit_count() for x in row) for row in Nwords], dtype=np.int16)
    assert np.array_equal(p_sizes, n_sizes)
    assert p_sizes.min() == 44 and p_sizes.max() == 95
    size_hist = Counter(int(a) for a in p_sizes)
    tracked = json.loads((ROOT / "research/experiments/w37-m2-walk-round13-20261226/trades_summary.json").read_text())
    assert {str(k): v for k, v in sorted(size_hist.items())} == tracked["size_hist"]
    assert len(size_hist) and tracked["unique_trades"] == nt

    # Independent origin bijection audit: rebuild every canonical trade key from
    # pool differences A-A and A-B, compare with trades.bin masks.
    origin_keys = set()
    origin_pair_counts = {"A-A": 0, "A-B": 0}
    for i in range(len(A_masks)):
        mi = A_masks[i]
        for j in range(i + 1, len(A_masks)):
            mj = A_masks[j]
            P = mi & ~mj
            N = mj & ~mi
            origin_keys.add((min(P, N), max(P, N)))
            origin_pair_counts["A-A"] += 1
    for mi in A_masks:
        for mj in B_masks:
            P = mi & ~mj
            N = mj & ~mi
            origin_keys.add((min(P, N), max(P, N)))
            origin_pair_counts["A-B"] += 1
    assert origin_pair_counts == {"A-A": 17205, "A-B": 265608}
    assert len(origin_keys) == nt
    bin_keys = set()
    for i in range(nt):
        P = words_mask(Pwords[i])
        N = words_mask(Nwords[i])
        assert P.bit_count() == N.bit_count() == int(p_sizes[i])
        bin_keys.add((min(P, N), max(P, N)))
    assert bin_keys == origin_keys, "trades.bin differs from independently regenerated pair differences"
    print(f"[3] trades.bin: {nt} distinct signed trades 44..95, histogram matches tracked; bijective with "
          f"A-A {origin_pair_counts['A-A']} + A-B {origin_pair_counts['A-B']} pair differences; elapsed {time.time()-t0:.2f}s")

    # ---- events ----
    ev_raw = (HERE / "events.bin").read_bytes()
    total_hdr = int(np.frombuffer(ev_raw, dtype="<u4", count=1, offset=0)[0])
    ev = np.frombuffer(ev_raw, dtype="<u4", count=total_hdr, offset=4)
    assert len(ev_raw) == 4 + 4 * total_hdr
    assert len(np.unique(ev)) == len(ev), "duplicate packed event"
    tids = ev >> 12
    dirs = ev & 1
    sids = (ev >> 1) & 0x7FF
    assert int(tids.max()) < nt and int(sids.max()) < n
    M = len(ev)
    print(f"[4] decoded {M} unique packed events: forward(dir0)={int((dirs==0).sum())} "
          f"reverse(dir1)={int((dirs==1).sum())}; elapsed {time.time()-t0:.2f}s")

    # Vectorised independent membership check of every claimed applicability.
    Cwords = pool_words[sids]
    dir0 = dirs == 0
    P_eff = np.where(dir0[:, None], Pwords[tids], Nwords[tids])
    N_eff = np.where(dir0[:, None], Nwords[tids], Pwords[tids])
    assert np.all((Cwords & P_eff) == P_eff), "some event source does not contain its in-side"
    assert np.all((Cwords & N_eff) == 0), "some event source meets its out-side"
    # Target = C - P + N = C XOR (P|N); P,N disjoint so XOR P XOR N.
    Twords = Cwords ^ Pwords[tids] ^ Nwords[tids]
    assert np.all((Twords & P_eff) == 0)
    assert np.all((Twords & N_eff) == N_eff)
    print(f"[5] all {M} events satisfy exact source containment/disjointness by independent numpy mask check; elapsed {time.time()-t0:.2f}s")

    # Build target masks and classify inside/outside explicit pool.
    target_idx = np.full(M, -1, dtype=np.int32)
    outside_masks: dict[int, list[tuple[int, int, int]]] = {}
    for j in range(M):
        tmask = words_mask(Twords[j])
        ti = pool_index.get(tmask)
        if ti is None:
            outside_masks.setdefault(tmask, []).append((int(tids[j]), int(sids[j]), int(dirs[j])))
        else:
            target_idx[j] = ti
    inside = target_idx >= 0
    n_in = int(inside.sum())
    n_out = M - n_in
    print(f"[6] targets: inside pool1621={n_in} events, outside={n_out} events, distinct outside masks={len(outside_masks)}; elapsed {time.time()-t0:.2f}s")

    # Per-trade endpoint structure.
    fwd_idx = np.flatnonzero(dirs == 0)
    rev_idx = np.flatnonzero(dirs == 1)
    assert len(fwd_idx) == len(rev_idx) == nt, (len(fwd_idx), len(rev_idx), nt)
    assert len(np.unique(tids[fwd_idx])) == nt and len(np.unique(tids[rev_idx])) == nt
    # index arrays by trade id if every trade has exactly one event of each dir
    fwd_sid = np.full(nt, -1, dtype=np.int64)
    fwd_tgt = np.full(nt, -1, dtype=np.int64)
    rev_sid = np.full(nt, -1, dtype=np.int64)
    rev_tgt = np.full(nt, -1, dtype=np.int64)
    fwd_sid[tids[fwd_idx]] = sids[fwd_idx]
    fwd_tgt[tids[fwd_idx]] = target_idx[fwd_idx]
    rev_sid[tids[rev_idx]] = sids[rev_idx]
    rev_tgt[tids[rev_idx]] = target_idx[rev_idx]
    assert (fwd_sid >= 0).all() and (rev_sid >= 0).all()
    endpoints_only = bool(n_out == 0 and np.array_equal(fwd_tgt, rev_sid) and np.array_equal(rev_tgt, fwd_sid))
    if n_out == 0:
        assert np.array_equal(fwd_tgt, rev_sid)
        assert np.array_equal(rev_tgt, fwd_sid)
    print(f"[7] per-trade: every trade has exactly 1 forward hit + 1 reverse hit; "
          f"endpoints_only (forward target=reverse source and reverse target=forward source)={endpoints_only}")

    # Independent direct-mask brute-force cross-check written by verify_direct.exe.
    direct_crosscheck = dict(run=False)
    dpath = HERE / "direct_events.bin"
    if dpath.exists():
        d_raw = dpath.read_bytes()
        d_total = int(np.frombuffer(d_raw, dtype="<u4", count=1, offset=0)[0])
        d_ev = np.frombuffer(d_raw, dtype="<u4", count=d_total, offset=4)
        assert len(d_raw) == 4 + 4 * d_total
        # Thread write order differs; compare as multisets by sorting; events are unique.
        same_set = bool(np.array_equal(np.sort(ev), np.sort(d_ev)) and len(d_ev) == M)
        assert same_set, "direct-mask brute force and bitset engine disagree"
        direct_crosscheck = dict(
            run=True,
            program="verify_direct.c -> verify_direct.exe",
            method="direct 400-bit mask predicates (C&P)==P,(C&N)==0 / (C&N)==N,(C&P)==0 for every trade-cover pair; no containment bitsets",
            directed_tests=2 * nt * n,
            events=d_total,
            event_sets_identical=same_set,
            direct_events_bin_sha256=sha256(dpath),
            direct_run_log=(HERE / "direct_run.log").read_text().splitlines(),
        )
        print(f"[7b] independent direct-mask brute force: {d_total} events, event set identical to bitset engine={same_set}")

    # Event transition counts by pool group.
    transitions = Counter()
    transitions_dir = Counter()
    for j in np.flatnonzero(inside):
        gs = groups[int(sids[j])]
        gt = groups[int(target_idx[j])]
        transitions[f"{gs}->{gt}"] += 1
        transitions_dir[f"{gs}->{gt}|dir{int(dirs[j])}"] += 1
    src_group = Counter(groups[int(sids[j])] for j in range(M))
    tgt_group = Counter(groups[int(target_idx[j])] for j in np.flatnonzero(inside))
    distinct_src = {g: len({int(x) for x in sids if groups[int(x)] == g}) for g in ("A", "B", "E")}
    distinct_tgt = {g: len({int(target_idx[j]) for j in np.flatnonzero(inside) if groups[int(target_idx[j])] == g}) for g in ("A", "B", "E")}
    print(f"    event transitions: {dict(sorted(transitions.items()))}")
    print(f"    source group counts: {dict(sorted(src_group.items()))}; target group counts: {dict(sorted(tgt_group.items()))}")
    print(f"    distinct source covers by group: {distinct_src}; distinct target covers by group: {distinct_tgt}")
    assert transitions == {"A->A": 34410, "A->B": 265608, "B->A": 265608}, transitions
    assert src_group == {"A": 300018, "B": 265608}

    # Reconstruct originating pair for every trade from its two endpoint events and
    # verify it equals {A-A,A-B} pair multiset (already bijective masks).
    endpoint_pair_set = set()
    for t in range(nt):
        s1, s2 = int(fwd_sid[t]), int(rev_sid[t])
        assert s1 != s2
        endpoint_pair_set.add((min(s1, s2), max(s1, s2)))
    assert len(endpoint_pair_set) == nt
    orig_pair_set = set()
    for i in range(len(A_masks)):
        for j in range(i + 1, len(A_masks)):
            orig_pair_set.add((i, j))
    for i in range(len(A_masks)):
        for j in range(len(B_masks)):
            orig_pair_set.add((i, 186 + j))
    assert endpoint_pair_set == orig_pair_set
    print(f"    endpoint source pairs are bijective with all {len(orig_pair_set)} originating A-A + A-B pairs")

    # ---- Outside target validation / profiles (expected zero; fully handled if positive) ----
    outside_info = []
    if outside_masks:
        # build adjacency and Y0 info for classification
        pt_lines = [[] for _ in range(400)]
        for l, L in enumerate(lines):
            for p in L:
                pt_lines[p].append(l)
        adj400 = [0] * 400
        for p in range(400):
            mem = pt_lines[p]
            for a in mem:
                for b in mem:
                    if a != b:
                        adj400[a] |= 1 << b
        y0_solution = json.loads(Y0_PATH.read_text())["solution"]
        assert len(y0_solution) == 100 and len(set(y0_solution)) == 100
        y0 = sum(1 << int(l) for l in y0_solution)
        for m, prov in sorted(outside_masks.items()):
            ok, detail = validate_mask(m, lines)
            hist = skew_profile(m, lines, adj400) if ok else None
            label = next((k for k, v in PROFILES.items() if hist == v), None) if hist else None
            info = dict(mask_hex=format(m, "0100x"), valid_2cover=ok, loads=detail, profile_label=label,
                        profile_hist=hist, overlap_Y0=(m & y0).bit_count(),
                        in_known1428_direct=False, n_events=len(prov),
                        first_events=[dict(trade_id=a, source_idx=b, source_group=groups[b], dir=c) for a, b, c in prov[:8]])
            outside_info.append(info)
        print(f"[8] outside masks validated={sum(x['valid_2cover'] for x in outside_info)}/{len(outside_info)}; "
              f"profiles={dict(Counter(str(x['profile_label']) for x in outside_info))}")
    else:
        print("[8] outside masks: NONE -> no new target to profile/validate; all generated targets are explicit pool members already validated in [2]")

    # ---- report ----
    targets_out = outside_info
    result = dict(
        task="task-62",
        round=14,
        title="Exhaustive application of all 282,813 large m2 difference trades to the explicit 1,621-cover pool",
        verdict=("NEGATIVE: across all 282,813 canonical signed trades x 1,621 covers x 2 orientations "
                 "(916,879,746 directed applicability tests), exactly 565,626 applications exist: one forward "
                 "+ one reverse per trade, and every target is the opposite originating endpoint in the "
                 "explicit pool. 0 additional inside-pool events, 0 outside targets, 0 new covers/profiles."),
        inputs=dict(
            pools_path=str(POOLS.relative_to(ROOT)).replace("\\", "/"),
            pools_sha256=sha256(POOLS),
            pool_counts=dict(A=186, B=1428, E=7, total=1621, distinct=1621),
            trades_summary_path="research/experiments/w37-m2-walk-round13-20261226/trades_summary.json",
            trades_summary_sha256=sha256(ROOT / "research/experiments/w37-m2-walk-round13-20261226/trades_summary.json"),
            pool_bin_sha256=sha256(HERE / "pool.bin"),
            trades_bin_sha256=sha256(HERE / "trades.bin"),
            events_bin_sha256=sha256(HERE / "events.bin"),
            apply_run_log=(HERE / "apply_run.log").read_text().splitlines(),
        ),
        regeneration=dict(
            pair_groups=dict(A_A=17205, A_B=265608, total=282813),
            unique_canonical_signed_trades=nt,
            duplicates_across_pairs=0,
            size_hist={str(k): v for k, v in sorted(size_hist.items())},
            min_side=44,
            max_side=95,
            matches_tracked_trades_summary=True,
            bijective_with_origin_pair_differences=True,
            orientation="P=D1\\D2, N=D2\\D1; stored once as unordered canonical {P,N}; both directions applied to every cover.",
        ),
        exhaustive_application=dict(
            method="C/OpenMP; 26 uint64 words per cover-line containment bitset; AND contain[l] over in-side, OR contain[l] over out-side",
            pool_n=n,
            trades_nt=nt,
            orientations=2,
            directed_applicability_tests=2 * nt * n,
            forward_dir0_hits=int((dirs == 0).sum()),
            reverse_dir1_hits=int((dirs == 1).sum()),
            total_events=M,
            expected_trivial_endpoint_events=2 * nt,
            extra_events_beyond_endpoints=M - 2 * nt,
        ),
        event_audit=dict(
            unique_packed_events=M,
            every_source_satisfies_containment_and_disjointness=True,
            every_trade_has_exactly_one_forward_and_one_reverse_hit=True,
            every_forward_target_equals_its_reverse_source=(bool(np.array_equal(fwd_tgt, rev_sid)) if n_out == 0 else None),
            every_reverse_target_equals_its_forward_source=(bool(np.array_equal(rev_tgt, fwd_sid)) if n_out == 0 else None),
            endpoints_only=endpoints_only,
            inside_pool_events=n_in,
            outside_pool_events=n_out,
            distinct_outside_targets=len(outside_masks),
            inside_event_transitions=dict(sorted(transitions.items())),
            inside_event_transitions_by_dir=dict(sorted(transitions_dir.items())),
            source_group_event_counts=dict(sorted(src_group.items())),
            target_group_event_counts=dict(sorted(tgt_group.items())),
            distinct_source_covers_by_group=distinct_src,
            distinct_target_covers_by_group=distinct_tgt,
            endpoint_source_pairs=len(endpoint_pair_set),
            endpoint_source_pairs_equal_all_origin_pairs=True,
        ),
        independent_direct_crosscheck=direct_crosscheck,
        outside_targets=dict(
            count=len(outside_masks),
            records=targets_out,
        ),
        conclusions=dict(
            new_outside_2cover_found=False,
            new_asymmetric_or_walk_resistant_2cover_found=False,
            reason=("All valid applications are trivial endpoint swaps of the pair D1<->D2 that generated the trade; "
                    "no third cover in the explicit pool and no cover outside it contains either side while avoiding the other."),
            scope=("Finite exhaustive statement over the explicit 1,621-cover pool A186+B1428+E7 and all 282,813 "
                   "distinct canonical pairwise difference trades among A-A and A-B. It is not a statement about "
                   "all 2-covers of W(3,7), nor about other trades. The pool E covers are not endpoints of any "
                   "generating pair and receive zero nontrivial applications."),
        ),
        elapsed_seconds=round(time.time() - t0, 2),
    )
    (HERE / "results_summary.json").write_text(json.dumps(result, indent=1) + "\n")
    print(f"[9] wrote results_summary.json; elapsed {time.time()-t0:.2f}s")


if __name__ == "__main__":
    main()
