#!/usr/bin/env python3
"""Run build_dependency_graph.py with the Board lru_caches capped (frugal).

The published Board (independent.py, sha 954d3a10...) uses unbounded
lru_cache on canonical/legal/children. On this 1 GiB cgroup host the
unbounded caches exhaust memory (SIGKILL 137, reproduced twice). All
cached methods wrap PURE functions of (self, mask), so capping changes
memory/speed only, never results. Same deviation class as the 92nd
host's 200k cap, tightened further for this smaller host; asserted
here in-code. An RSS sampler logs peak memory to <rss_log>.

Usage: python3 run_build_capped.py <graph_out> <summary_out> <rss_log>
(lives anywhere inside a repo checkout; the checkout root is found by walking up)
"""
import runpy
import sys
import threading
import time
from functools import lru_cache
from pathlib import Path

# repo checkout root = nearest ancestor containing research/experiments
REPO = Path(__file__).resolve().parent
while not (REPO / "research" / "experiments").is_dir():
    if REPO == REPO.parent:
        raise SystemExit("repo checkout root not found (need research/experiments)")
    REPO = REPO.parent
BOARD_DIR = REPO / "research/experiments/n11-independent-exact-audit-20261010/scripts"
BUILD = REPO / "research/experiments/n11-joint-s5-proof-planning-20261012/scripts/build_dependency_graph.py"

graph_out, summary_out, rss_log = sys.argv[1], sys.argv[2], sys.argv[3]

stop = threading.Event()
def sample_rss():
    peak = 0
    with open(rss_log, "w") as f:
        while not stop.is_set():
            try:
                with open("/proc/self/status") as s:
                    for line in s:
                        if line.startswith("VmRSS:"):
                            kb = int(line.split()[1])
                            if kb > peak:
                                peak = kb
                            f.write(f"{int(time.time())} rss_kb={kb} peak_kb={peak}\n")
                            f.flush()
                            break
            except OSError:
                pass
            time.sleep(2)

sampler = threading.Thread(target=sample_rss, daemon=True)
sampler.start()

sys.path.insert(0, str(BOARD_DIR))
import independent  # noqa: E402

CAPS = {"canonical": 100_000, "legal": 100_000, "children": 4_000,
        "completion": 100_000}
for name, cap in CAPS.items():
    raw = getattr(independent.Board, name).__wrapped__
    setattr(independent.Board, name, lru_cache(maxsize=cap)(raw))
    assert getattr(independent.Board, name).__wrapped__ is raw

# purity smoke check on the capped methods
b = independent.Board(11)
m = (1 << 60) | (1 << 27) | (1 << 3)
assert b.canonical(m) == b.canonical(m)
assert b.legal(m) == b.legal(m)

sys.argv = ["build_dependency_graph.py", "--output", graph_out, "--summary", summary_out]
try:
    runpy.run_path(str(BUILD), run_name="__main__")
finally:
    stop.set()
