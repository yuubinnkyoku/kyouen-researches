"""Round 113 mutation driver.

Applies one textual break at a time and requires the named test to fail.  A surviving
mutant is a gap in the suite; an anchor that does not occur exactly once is reported as
such rather than silently skipped.

Usage: ``uv run --locked python mutate.py [name ...]``
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NEWLINE = chr(10)

MUTATIONS = [
    ("unit_scan_accepts_every_nonzero", "engine.py",
     "            if value in (1, -1):" + NEWLINE + "                units += 1",
     "            if value != 0:" + NEWLINE + "                units += 1",
     "test_morse.CensusArtifact.test_unit_scan_and_equal_blocks_match_the_census"),
    ("unit_scan_equal_becomes_at_least", "engine.py",
     "            equal = size_below[live_below[i]] == size_o",
     "            equal = size_below[live_below[i]] >= size_o",
     "test_morse.CensusArtifact.test_unit_scan_and_equal_blocks_match_the_census"),
    ("matching_ignores_the_graph", "engine.py",
     "        if not adj[root] or match_left[root] >= 0:",
     "        return left_n + right_n",
     "test_morse.RealRows.test_matching_never_exceeds_the_smaller_side"),
    ("cancel_skips_the_pivot_clearing", "engine.py",
     "        for row, entry in pivot.items():",
     "        for row, entry in ():",
     "test_morse.CollapseEngine.test_filled_triangle"),
    ("cancel_leaves_the_row_above", "engine.py",
     "        column.pop(tau, None)",
     "        column.pop(-1, None)",
     "test_morse.CollapseEngine.test_pivot_row_is_dropped_from_the_matrix_above"),
    ("collapse_tracks_the_wrong_degree", "engine.py",
     "        alive[deg - 1].discard(sig)",
     "        alive[deg].discard(sig)",
     "test_morse.CollapseEngine.test_filled_triangle"),
    ("d2_gate_never_fires", "engine.py",
     "            if any(acc.values()):",
     "            if False:",
     "test_morse.CollapseEngine.test_d2_gate_actually_fires"),
    ("strata_lose_the_multiplicity", "engine.py",
     "        out[size] = out.get(size, 0) + 1",
     "        out[size] = 1",
     "test_morse.CensusArtifact.test_strata_keys_are_the_orbit_sizes"),
    ("bound_forgets_the_cap", "run.py",
     "    cap = min(matching_pairs, orbits // 2)",
     "    cap = matching_pairs",
     "test_morse.CensusArtifact.test_bounds_function"),
    ("equal_block_check_uses_the_wrong_side", "engine.py",
     "            if size_below[live_below[i]] == size_o and a_column.get(i, 0) != value:",
     "            if size_below[live_below[i]] != size_o and a_column.get(i, 0) != value:",
     "test_morse.CensusArtifact.test_equal_size_blocks_agree_without_a_limit"),
]


# Mutants that are provably equivalent on the measured rows, with the reason.  Recorded
# rather than deleted: a surviving mutant that cannot fail is a statement about the data.
EQUIVALENT = {
    "unit_scan_equal_becomes_at_least":
        "no unit position of A has a strictly larger lower-degree orbit size; checked on "
        "8 rows covering all four boards and both sides, greater = 0 everywhere, so "
        "== and >= differ nowhere reachable",
}


def run(target, timeout=900):
    """Run one test with bytecode caching off.

    A mutation that keeps the file size the same (``==`` to ``!=``) can otherwise be
    served from a stale ``__pycache__`` entry and survive for a reason that has nothing
    to do with the test.
    """
    for base, _dirs, files in os.walk(HERE):
        if os.path.basename(base) != "__pycache__":
            continue
        for name in files:
            try:
                os.remove(os.path.join(base, name))
            except OSError:
                pass
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    got = subprocess.run([sys.executable, "-B", "-m", "unittest", target],
                         cwd=HERE, capture_output=True, text=True, timeout=timeout,
                         env=env)
    return got.returncode, (got.stdout or "") + (got.stderr or "")


def main():
    only = set(sys.argv[1:])
    report = {"round": 113, "mutants": []}
    for name, path, old, new, target in MUTATIONS:
        if only and name not in only:
            continue
        full = os.path.join(HERE, path)
        with open(full, encoding="utf-8", newline="") as handle:
            original = handle.read()
        if original.count(old) != 1:
            report["mutants"].append({"name": name, "status": "anchor-not-unique",
                                      "count": original.count(old)})
            print("%-40s ANCHOR %d" % (name, original.count(old)), flush=True)
            continue
        try:
            with open(full, "w", encoding="utf-8", newline="") as handle:
                handle.write(original.replace(old, new))
            code, output = run(target)
        finally:
            with open(full, "w", encoding="utf-8", newline="") as handle:
                handle.write(original)
        caught = code != 0
        if caught:
            status = "caught"
        elif name in EQUIVALENT:
            status = "equivalent"
        else:
            status = "survived"
        entry = {"name": name, "target": target, "status": status}
        if status == "equivalent":
            entry["reason"] = EQUIVALENT[name]
        report["mutants"].append(entry)
        print("%-40s %s" % (name, status.upper()), flush=True)
        if status == "survived":
            print(output[-400:])
    caught = sum(1 for m in report["mutants"] if m["status"] == "caught")
    equivalent = sum(1 for m in report["mutants"] if m["status"] == "equivalent")
    report["caught"] = caught
    report["equivalent"] = equivalent
    report["total"] = len(report["mutants"])
    path = os.path.join(HERE, "output", "mutations.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = json.dumps(report, sort_keys=True, indent=1) + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("caught %d, equivalent %d, total %d; wrote %s"
          % (caught, equivalent, len(report["mutants"]), path))
    return 0 if caught + equivalent == len(report["mutants"]) else 1


if __name__ == "__main__":
    sys.exit(main())
