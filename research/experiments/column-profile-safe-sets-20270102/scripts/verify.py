#!/usr/bin/env python3
"""Independent bounded verification for the uniform-2 column-profile experiment."""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
OUT = EXP / "output"
DET4_PATH = REPO / "research/experiments/original-claims/scripts/round25_forced_verify.py"
spec = importlib.util.spec_from_file_location("round25_forced_verify", DET4_PATH)
round25 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(round25)
det4 = round25.det4


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def canonical_hash(path: Path) -> str:
    value = load(path)
    value.pop("elapsed_seconds", None)
    raw = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return sha256(raw).hexdigest()


def pair_list(n: int) -> list[tuple[int, int]]:
    return [(f, g) for f in range(n) for g in range(f + 1, n)]


def level(cells: tuple[int, int, int, int], n: int) -> int:
    counts = Counter(cell % n for cell in cells)
    multiplicities = sorted(counts.values())
    if multiplicities == [2, 2]:
        return 22
    if multiplicities == [1, 1, 2]:
        return 211
    if multiplicities == [1, 1, 1, 1]:
        return 1111
    return 0


_DATA: dict[int, dict] = {}


def board_data(n: int) -> dict:
    if n in _DATA:
        return _DATA[n]
    pairs = pair_list(n)
    pair_masks = [[(1 << (x + n * f)) | (1 << (x + n * g)) for f, g in pairs]
                  for x in range(n)]
    forbidden = []
    by_level = {22: [], 211: [], 1111: [], 0: []}
    for cells in combinations(range(n * n), 4):
        points = [(cell % n, cell // n) for cell in cells]
        if det4(points) != 0:
            continue
        mask = sum(1 << cell for cell in cells)
        lev = level(cells, n)
        forbidden.append((cells, mask, lev))
        by_level[lev].append(mask)
    triggers = [[[] for _ in pairs] for _ in range(n)]
    for cells, mask, lev in forbidden:
        if lev == 0:
            continue
        x = max(cell % n for cell in cells)
        new_cells = [cell for cell in cells if cell % n == x]
        previous = mask
        for cell in new_cells:
            previous &= ~(1 << cell)
        for p, (f, g) in enumerate(pairs):
            allowed = {x + n * f, x + n * g}
            if all(cell in allowed for cell in new_cells):
                triggers[x][p].append(previous)
    for by_pair in triggers:
        for p, values in enumerate(by_pair):
            by_pair[p] = sorted(set(values))
    data = {
        "pairs": pairs,
        "pair_masks": pair_masks,
        "forbidden": forbidden,
        "by_level": by_level,
        "triggers": triggers,
        "trigger_count": sum(len(values) for by_pair in triggers for values in by_pair),
    }
    _DATA[n] = data
    return data


def parse_assignment(text: str, n: int) -> list[tuple[int, int]]:
    result = []
    for part in text.split(";"):
        left, right = part.split(":")
        f, g = map(int, right.split("-"))
        assert int(left) == len(result)
        assert 0 <= f < g < n
        result.append((f, g))
    assert len(result) == n
    return result


def assignment_points(assignment: list[tuple[int, int]], n: int) -> list[tuple[int, int]]:
    return [(x, y) for x, pair in enumerate(assignment) for y in pair]


def direct_levels(points: list[tuple[int, int]], n: int, data: dict) -> list[int]:
    mask = sum(1 << (x + n * y) for x, y in points)
    return [sum((mask & q) == q for q in data["by_level"][lev]) for lev in (22, 211, 1111)]


def independent_census(n: int, expected: dict, mismatches: list[dict]) -> dict:
    data = board_data(n)
    pairs = data["pairs"]
    checks = 0
    histogram = Counter()
    min_level_histogram = Counter()
    zero_22_211_level1111 = Counter()
    records = []
    safe_configs = 0
    zero_22 = 0
    zero_22_211 = 0
    min_bad = None
    min_bad_configs = 0
    for assignment in product(pairs, repeat=n):
        mask = 0
        for x, p in enumerate(assignment):
            mask |= data["pair_masks"][x][pairs.index(p)]
        direct = [sum((mask & q) == q for q in data["by_level"][lev]) for lev in (22, 211, 1111)]
        sums = [f + g for f, g in assignment]
        formula_22 = sum(sums[x] == sums[z] for x in range(n) for z in range(x + 1, n))
        formula_211 = 0
        for x in range(n):
            u, v = assignment[x]
            for y in range(n):
                if y == x:
                    continue
                for z in range(y + 1, n):
                    if z == x:
                        continue
                    for w in assignment[y]:
                        for t in assignment[z]:
                            e = ((t - u) * (t - v) * (y - x)
                                 + (z - x) * (z - y) * (y - x)
                                 - (z - x) * (w - u) * (w - v))
                            formula_211 += e == 0
        checks += 1
        if direct[0] != formula_22 or direct[1] != formula_211:
            mismatches.append({"check": f"python-census/n{n}/config{checks}",
                               "direct": direct, "formula_22": formula_22, "formula_211": formula_211,
                               "assignment": assignment})
            if len(mismatches) > 20:
                break
        total = sum(direct)
        histogram[total] += 1
        records.append((total, direct))
        if direct[0] == 0:
            zero_22 += 1
            if direct[1] == 0:
                zero_22_211 += 1
                zero_22_211_level1111[direct[2]] += 1
        if total == 0:
            safe_configs += 1
        if min_bad is None or total < min_bad:
            min_bad = total
            min_bad_configs = 1
        elif total == min_bad:
            min_bad_configs += 1
    if min_bad is not None:
        for total, direct in records:
            if total == min_bad:
                min_level_histogram[",".join(map(str, direct))] += 1
    actual = {
        "config_count": checks,
        "safe_configs": safe_configs,
        "min_bad": min_bad,
        "min_bad_configs": min_bad_configs,
        "bad_histogram": dict(sorted(histogram.items())),
        "min_level_histogram": dict(sorted(min_level_histogram.items())),
        "zero_22_configs": zero_22,
        "zero_22_211_configs": zero_22_211,
        "zero_22_211_level1111_histogram": dict(sorted(zero_22_211_level1111.items())),
        "forbidden_quadruples": len(data["forbidden"]),
        "forbidden_by_level": {str(key): len(value) for key, value in data["by_level"].items()},
    }
    map_keys = {"bad_histogram", "min_level_histogram", "zero_22_211_level1111_histogram", "forbidden_by_level"}
    for key, value in actual.items():
        expected_value = expected[key]
        if key in map_keys:
            value = {str(k): v for k, v in value.items()}
            expected_value = {str(k): v for k, v in expected_value.items()}
        if value != expected_value:
            mismatches.append({"check": f"python-census/n{n}/{key}", "actual": value, "expected": expected_value})
    return {"checks": checks, "summary": actual}


def independent_dfs(n: int, expected: dict, mismatches: list[dict]) -> dict:
    data = board_data(n)
    pairs = data["pairs"]
    assignment = [0] * n
    nodes = 0
    safe_configs = 0
    witnesses = []

    def visit(x: int, mask: int) -> None:
        nonlocal nodes, safe_configs
        if x == n:
            safe_configs += 1
            if len(witnesses) < 20:
                witnesses.append(";".join(f"{xx}:{pairs[p][0]}-{pairs[p][1]}" for xx, p in enumerate(assignment)))
            return
        for p in range(len(pairs)):
            nodes += 1
            if any((mask & previous) == previous for previous in data["triggers"][x][p]):
                continue
            assignment[x] = p
            visit(x + 1, mask | data["pair_masks"][x][p])

    visit(0, 0)
    for key, actual in (("nodes", nodes), ("safe_configs", safe_configs), ("witnesses", witnesses),
                        ("trigger_count", data["trigger_count"]), ("forbidden_quadruples", len(data["forbidden"]))):
        if actual != expected[key]:
            mismatches.append({"check": f"python-dfs/n{n}/{key}", "actual": actual, "expected": expected[key]})
    return {"nodes": nodes, "safe_configs": safe_configs, "trigger_count": data["trigger_count"]}


def verify_witness(text: str, n: int, expected_bad: int | None, mismatches: list[dict]) -> list[int]:
    assignment = parse_assignment(text, n)
    points = assignment_points(assignment, n)
    assert len(set(points)) == 2 * n
    data = board_data(n)
    levels = direct_levels(points, n, data)
    total = sum(levels)
    if expected_bad is None:
        for quad in combinations(points, 4):
            if det4(list(quad)) == 0:
                mismatches.append({"check": f"witness/n{n}/unsafe", "witness": text, "quad": quad})
                break
        if total != 0:
            mismatches.append({"check": f"witness/n{n}/mask-safe", "witness": text, "levels": levels})
    elif total != expected_bad:
        mismatches.append({"check": f"witness/n{n}/bad-count", "witness": text,
                           "actual": total, "expected": expected_bad})
    return levels


def d4_configs(mask: list[int], n: int) -> set[frozenset[int]]:
    points = [(cell % n, cell // n) for cell in mask]
    transforms = [
        lambda x, y: (x, y), lambda x, y: (x, n - 1 - y),
        lambda x, y: (n - 1 - x, y), lambda x, y: (n - 1 - x, n - 1 - y),
        lambda x, y: (y, x), lambda x, y: (y, n - 1 - x),
        lambda x, y: (n - 1 - y, x), lambda x, y: (n - 1 - y, n - 1 - x),
    ]
    return {frozenset(x + n * y for x, y in [transform(x, y) for x, y in points]) for transform in transforms}


def verify_n7_catalog(mismatches: list[dict]) -> dict:
    path = REPO / "research/experiments/n7-all-maximal-20261221/output/rho_n7_k14.json"
    record = load(path)
    representatives = record["rho_ge2_witnesses"]
    configs = set()
    for representative in representatives:
        configs |= d4_configs(representative["mask"], 7)
    data = board_data(7)
    forbidden = [mask for _, mask, _ in data["forbidden"]]
    uniform = 0
    safe = 0
    maximal = 0
    profiles = []
    for config in sorted(configs, key=lambda c: sorted(c)):
        points = [(cell % 7, cell // 7) for cell in config]
        if len(points) == 14 and all(det4(list(quad)) != 0 for quad in combinations(points, 4)):
            safe += 1
        mask = sum(1 << cell for cell in config)
        is_maximal = True
        for cell in range(49):
            if mask >> cell & 1:
                continue
            augmented = mask | (1 << cell)
            if not any((augmented & q) == q for q in forbidden):
                is_maximal = False
                break
        maximal += is_maximal
        counts = [sum(cell % 7 == x for cell in config) for x in range(7)]
        profiles.append(counts)
        uniform += all(count == 2 for count in counts)
    expected_configs = record["configs"]
    if len(configs) != expected_configs:
        mismatches.append({"check": "n7-catalog/config-count", "actual": len(configs), "expected": expected_configs})
    if safe != len(configs) or maximal != len(configs):
        mismatches.append({"check": "n7-catalog/safe-maximal", "configs": len(configs), "safe": safe, "maximal": maximal})
    return {
        "published_complete_catalog_claim": True,
        "catalog_completeness_rederived": False,
        "representatives": len(representatives),
        "d4_configs": len(configs),
        "safe_configs": safe,
        "maximal_configs": maximal,
        "uniform_2_configs": uniform,
        "column_profiles": profiles,
        "scope": "All published D4 configs independently checked; completeness of the source catalog is an in-repo prior, not re-proved here.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-independent-dfs", type=int, default=7)
    parser.add_argument("--skip-full-census", action="store_true")
    args = parser.parse_args()
    mismatches: list[dict] = []
    checks = 0
    report: dict = {"mismatches": mismatches, "scope": {
        "safety": "no four concyclic or collinear; three collinear allowed",
        "negative_dfs": "only completed=true and safe_configs=0 is conclusive",
        "capped_search": "cap without witness is INDET, never a negative proof",
        "python_replay": "n=4..7 replayed; a max-n=9 attempt hit its 300 s verification timeout, so n=8,9 use two calibrated SAT backends instead",
    }}
    input_hashes = {}
    for path in sorted(OUT.glob("*.json")):
        if path.name != "verification.json":
            input_hashes[path.name] = canonical_hash(path)
    report["input_canonical_sha256"] = input_hashes

    census_results = {}
    for n in (4, 5):
        path = OUT / f"census_n{n}.json"
        expected = load(path)
        for witness in expected["safe_witnesses"]:
            verify_witness(witness, n, None, mismatches)
            checks += 1
        for witness in expected["min_witnesses"]:
            verify_witness(witness, n, expected["min_bad"], mismatches)
            checks += 1
        if not args.skip_full_census:
            result = independent_census(n, expected, mismatches)
            census_results[str(n)] = result
            checks += result["checks"]
        if expected["direct_formula_mismatches"] != 0:
            mismatches.append({"check": f"cpp-census/n{n}/direct-formula", "actual": expected["direct_formula_mismatches"]})
    report["independent_censuses"] = census_results

    dfs_results = {}
    for path in sorted(OUT.glob("dfs_n*.json")):
        expected = load(path)
        n = expected["n"]
        data = board_data(n)
        if data["trigger_count"] != expected["trigger_count"] or len(data["forbidden"]) != expected["forbidden_quadruples"]:
            mismatches.append({"check": f"dfs/n{n}/geometry-table", "python_triggers": data["trigger_count"],
                               "cpp_triggers": expected["trigger_count"], "python_forbidden": len(data["forbidden"]),
                               "cpp_forbidden": expected["forbidden_quadruples"]})
        checks += 2
        for witness in expected["witnesses"]:
            verify_witness(witness, n, None, mismatches)
            checks += 1
        if expected["conclusive_negative"] and not (expected["completed"] and expected["safe_configs"] == 0):
            mismatches.append({"check": f"dfs/n{n}/negative-scope"})
        if not expected["completed"] and expected["stop_reason"] in {"node_cap", "time_cap"} and expected["safe_configs"] == 0:
            expected["inconclusive"] = True
        if n <= args.max_independent_dfs and expected["completed"]:
            result = independent_dfs(n, expected, mismatches)
            dfs_results[str(n)] = result
            checks += 1
        dfs_results.setdefault(str(n), {})["cpp"] = {
            key: expected[key] for key in ("nodes", "completed", "stop_reason", "safe_configs",
                                           "conclusive_negative", "conclusive_positive")
        }
        if expected.get("inconclusive"):
            dfs_results[str(n)]["cpp"]["inconclusive"] = True
    report["dfs"] = dfs_results
    report["n7_catalog"] = verify_n7_catalog(mismatches)
    checks += 3

    w9_path = REPO / "research/experiments/original-claims/output/round55_eighteen_verified.json"
    w9 = load(w9_path)["coordinates"]
    w9_points = [tuple(map(int, point)) for point in w9]
    w9_safe = all(det4(list(quad)) != 0 for quad in combinations(w9_points, 4))
    w9_counts = [sum(x == column for x, _ in w9_points) for column in range(9)]
    report["w9"] = {"safe": w9_safe, "column_counts": w9_counts, "uniform_2": all(c == 2 for c in w9_counts)}
    if not w9_safe or w9_counts != [3, 2, 2, 1, 1, 2, 2, 3, 2]:
        mismatches.append({"check": "w9", "safe": w9_safe, "column_counts": w9_counts})
    checks += 2

    identity_path = OUT / "identity_checks.json"
    if identity_path.exists():
        identity = load(identity_path)
        report["identity_checks"] = {key: identity[key] for key in ("all_pass", "checks", "seeds", "det4_sha256")}
        checks += identity["checks"]
        if not identity["all_pass"] or identity["checks"] != 2000:
            mismatches.append({"check": "identity-checks", "all_pass": identity["all_pass"], "checks": identity["checks"]})
    sat_path = OUT / "sat_results.json"
    if sat_path.exists():
        sat = load(sat_path)
        report["sat_verification"] = {
            "all_pass": sat["all_pass"], "complete": sat.get("complete", False),
            "pysat_version": sat["pysat_version"], "calibration": sat["calibration"],
            "cases": [{key: case.get(key) for key in ("n", "backend", "status", "matches_dfs", "cnf_sha256")}
                      for case in sat["cases"]],
        }
        checks += len(sat["cases"]) + len(sat["calibration"])
        if not sat["all_pass"] or not sat.get("complete", False) or len(sat["cases"]) != 12:
            mismatches.append({"check": "sat-summary", "all_pass": sat["all_pass"],
                               "complete": sat.get("complete", False), "cases": len(sat["cases"])})
        for case in sat["cases"]:
            if not case.get("matches_dfs", False):
                mismatches.append({"check": f"sat/n{case['n']}/{case['backend']}/dfs-agreement"})

    report["checks"] = checks
    report["all_pass"] = not mismatches
    (OUT / "verification.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"all_pass": report["all_pass"], "checks": checks,
                      "mismatches": mismatches[:20], "dfs": dfs_results,
                      "n7_uniform_2": report["n7_catalog"]["uniform_2_configs"]}, default=str))
    if mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
