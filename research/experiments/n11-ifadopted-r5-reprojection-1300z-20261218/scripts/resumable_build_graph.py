#!/usr/bin/env python3
"""resumable_build_graph.py -- checkpointed rebuild of the dependency graph.

This host's sandbox kills background processes between tool calls, so the
10-15 min monolithic rebuild (run_build_capped.py) cannot survive as a nohup
job here. This driver runs the SAME published build logic
(build_dependency_graph.py: selected_roots -> canonical_pair -> build_root,
unmodified, imported and called) but saves the accumulated builder state to
a pickle checkpoint AFTER EACH COMPLETED ROOT and supports a wall-clock
budget, so the build can be advanced in foreground slices of a few minutes
each. Per-root results are pure functions of the pinned inputs, so slicing
changes wall-clock only, never results. The Board lru_caches are capped
exactly like run_build_capped.py (canonical/legal/completion 100k,
children 4k; pure functions of (self, mask)).

Usage:
  python3 resumable_build_graph.py <graph_out.gz> <summary_out.json> <ckpt.pkl> [budget_seconds]

Exits 0 with {"done": false, "roots": N} progress on stdout when the budget
is exhausted before all 20 roots are complete; exits 0 and writes both
outputs when finished.
"""
from __future__ import annotations

import gzip
import json
import pickle
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
BUILD_DIR = REPO / "research/experiments/n11-joint-s5-proof-planning-20261012/scripts"
sys.path.insert(0, str(BUILD_DIR))

import build_dependency_graph as bdg  # noqa: E402


def main() -> None:
    graph_out = Path(sys.argv[1])
    summary_out = Path(sys.argv[2])
    ckpt_path = Path(sys.argv[3])
    budget = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
    started = time.monotonic()

    for name, cap in (("canonical", 100_000), ("legal", 100_000),
                      ("children", 4_000), ("completion", 100_000)):
        raw = getattr(bdg.Board, name).__wrapped__
        setattr(bdg.Board, name, lru_cache(maxsize=cap)(raw))

    board = bdg.Board(11)
    cache = bdg.load_exact_s5_cache(board)

    if ckpt_path.exists():
        with ckpt_path.open("rb") as stream:
            state = pickle.load(stream)
        print(f"resumed: roots={len(state['roots'])} s4={len(state['s4_masks'])} "
              f"s5={len(state['s5_masks'])}", flush=True)
    else:
        state = {"roots": [], "seen_pair": set(), "s5_index": {},
                 "s5_masks": [], "s4_index": {}, "s4_masks": [],
                 "s4_status": [], "s4_cost": [], "specs_done": 0}

    specs = bdg.selected_roots(0)
    for i, spec in enumerate(specs):
        if i < state["specs_done"]:
            continue
        pair, first, reply = bdg.canonical_pair(board, spec["first"], spec["reply"])
        if pair not in state["seen_pair"]:
            root = bdg.build_root(
                board,
                spec | {"first": first, "reply": reply,
                        "origin_first": spec["first"],
                        "origin_reply": spec["reply"]},
                cache, state["s5_index"], state["s5_masks"],
                state["s4_index"], state["s4_masks"], state["s4_status"],
                state["s4_cost"])
            state["roots"].append(root)
            state["seen_pair"].add(pair)
            print(f"root done: {root['origin_first']},{root['origin_reply']} "
                  f"({root['role']}) roots={len(state['roots'])} "
                  f"s4={len(state['s4_masks'])} s5={len(state['s5_masks'])} "
                  f"elapsed={time.monotonic() - started:.0f}s", flush=True)
        else:
            # deduplicated pair (same canonical two-stone root): matches the
            # published main(), which skips it without building
            print(f"root dedup: {spec['first']},{spec['reply']} skipped", flush=True)
        state["specs_done"] = i + 1
        with ckpt_path.open("wb") as stream:
            pickle.dump(state, stream, protocol=4)
        if time.monotonic() - started > budget:
            print(json.dumps({"done": False, "roots": len(state["roots"])}))
            return

    # ---- all roots complete: assemble exactly as bdg.main() does -----------
    roots = state["roots"]
    s4_masks = state["s4_masks"]
    s4_status = state["s4_status"]
    s4_cost = state["s4_cost"]
    s5_masks = state["s5_masks"]
    unresolved_firsts = {row["origin_first"] for row in roots
                         if row["role"] != "known-loss-baseline"}
    if len(unresolved_firsts) != 19:
        raise ValueError(f"expected 19 unresolved first moves, found {len(unresolved_firsts)}")

    loss_classes = sum(1 for status in s4_status if status == bdg.STATUS_LOSS)
    unknown_classes = sum(1 for status in s4_status if status == bdg.STATUS_UNKNOWN)
    win_classes = sum(1 for status in s4_status if status == -1)

    graph = {
        "schema": "n11-joint-s5-dependency-graph-v1",
        "trust_boundary": (
            "S3/S4/S5 geometry comes from the independent integer-geometry Board. "
            "S4 LOSS/UNKNOWN/WIN labels use only the current solver-trusted exact S5 cache. "
            "UNKNOWN children are the only cost items; no unknown verdict is asserted."
        ),
        "source_hashes": {
            "opening_analysis_sha256": bdg.sha(bdg.OPENINGS),
            "cached_second_reply_ranking_sha256": bdg.sha(bdg.RANKING),
            "central_reply_frontier_sha256": bdg.sha(bdg.FRONTIER),
            "current_exact_s5_cache_sha256": bdg.sha(bdg.CACHE),
            "independent_geometry_sha256": bdg.sha(bdg.BOARD_SOURCE),
        },
        "parameters": {"extra_replies_per_first": 0},
        "counts": {
            "roots": len(roots),
            "s4_classes_total": len(s4_masks),
            "s4_classes_loss": loss_classes,
            "s4_classes_unknown": unknown_classes,
            "s4_classes_win_excluded": win_classes,
            "s5_cost_universe": len(s5_masks),
            "exact_s5_cache_rows": len(cache),
        },
        "roots": roots,
        "s4_masks": [[mask & ((1 << 64) - 1), mask >> 64] for mask in s4_masks],
        "s4_status": s4_status,
        "s4_cost": s4_cost,
        "s5_masks": [[mask & ((1 << 64) - 1), mask >> 64] for mask in s5_masks],
    }

    graph_out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(graph_out, "wt", encoding="utf-8", newline="\n") as stream:
        json.dump(graph, stream, separators=(",", ":"))

    summary = {
        "schema": "n11-joint-s5-dependency-summary-v1",
        "source_hashes": graph["source_hashes"],
        "parameters": graph["parameters"],
        "counts": graph["counts"],
        "graph_bytes_gzip": graph_out.stat().st_size,
        "roots": [
            {key: value for key, value in row.items() if key not in ("thirds", "pair_mask")}
            | {"pair_mask": row["pair_mask"],
               "third_count": len(row["thirds"]),
               "options_per_third_min": min(len(item["options"]) for item in row["thirds"]),
               "options_per_third_max": max(len(item["options"]) for item in row["thirds"]),
               "options_per_third_mean": round(
                   sum(len(item["options"]) for item in row["thirds"]) / len(row["thirds"]), 3)}
            for row in roots
        ],
    }
    with summary_out.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"done": True, "roots": len(roots),
                      "counts": graph["counts"]}, indent=2))


if __name__ == "__main__":
    main()
