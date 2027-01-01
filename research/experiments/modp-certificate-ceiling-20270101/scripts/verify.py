#!/usr/bin/env python3
"""Finite checks for the odd-prime mod-p certificate ceiling.

No repository file is modified except output/verification.json.  The math
proof and its exact scope live in ../README.md; this script does not use the
projection theorem to compute any census.
"""
from __future__ import annotations

from itertools import combinations
import hashlib
import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
ROUND61 = REPO / "research/experiments/original-claims/output/round61_split_prime_verified.json"
OUT = EXP / "output"


def det4(points: list[tuple[int, int]]) -> int:
    """Translated 3x3 determinant, independently checked against the lift."""
    x, y = points[0]
    rows = [(a - x, b - y, (a - x) ** 2 + (b - y) ** 2) for a, b in points[1:]]
    a, b, c = rows
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def lift_det_mod(points: list[tuple[int, int]], p: int) -> int:
    """Direct 4x4 determinant of [1,x,y,x^2+y^2] by elimination mod p."""
    matrix = [[1, x % p, y % p, (x * x + y * y) % p] for x, y in points]
    determinant = 1
    for col in range(4):
        pivot = next((row for row in range(col, 4) if matrix[row][col] % p), None)
        if pivot is None:
            return 0
        if pivot != col:
            matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
            determinant = -determinant
        value = matrix[col][col] % p
        determinant = determinant * value % p
        inverse = pow(value, -1, p)
        for row in range(col + 1, 4):
            factor = matrix[row][col] * inverse % p
            for k in range(col + 1, 4):
                matrix[row][k] = (matrix[row][k] - factor * matrix[col][k]) % p
    return determinant % p


def grid_points(p: int) -> list[tuple[int, int]]:
    return [(x, y) for x in range(p) for y in range(p)]


def safe(subset: tuple[tuple[int, int], ...], p: int) -> bool:
    return all(det4(list(quad)) % p != 0 for quad in combinations(subset, 4))


def determinant_cross_checks() -> dict:
    total = 0
    mismatches = []
    for p in (2, 3, 5):
        for quad in combinations(grid_points(p), 4):
            points = list(quad)
            total += 1
            left = det4(points) % p
            right = lift_det_mod(points, p)
            if left != right:
                mismatches.append({"p": p, "quad": quad, "det4": left, "lift": right})
    return {"quadruples": total, "mismatches": mismatches}


def grid_census(p: int, sizes: list[int] | None = None) -> list[dict]:
    points = grid_points(p)
    if sizes is None:
        sizes = list(range(len(points) + 1))
    rows = []
    for size in sizes:
        count = 0
        witness = None
        for subset in combinations(points, size):
            if safe(subset, p):
                count += 1
                if witness is None:
                    witness = subset
        rows.append({"size": size, "safe_count": count, "witness": witness})
    return rows


def pg32_census() -> dict:
    points = list(range(1, 16))
    planes = []
    for a in points:
        mask = 0
        for x in points:
            if (a & x).bit_count() % 2 == 0:
                mask |= 1 << (x - 1)
        planes.append(mask)
    counts = [0] * 16
    witnesses: dict[int, list[int]] = {}
    for mask in range(1 << 15):
        if all((mask & plane).bit_count() <= 3 for plane in planes):
            size = mask.bit_count()
            counts[size] += 1
            witnesses.setdefault(size, [x for x in points if mask & (1 << (x - 1))])
    examples = {}
    for example in ({3, 4, 6, 8, 9}, {1, 2, 4, 8, 15}):
        mask = sum(1 << (x - 1) for x in example)
        examples[str(sorted(example))] = {
            "max_plane_intersection": max((mask & plane).bit_count() for plane in planes),
            "first_coordinate_zero_count": sum((x >> 3) & 1 == 0 for x in example),
        }
    maximum = max(size for size, count in enumerate(counts) if count)
    return {
        "safe_counts_by_size": {str(size): count for size, count in enumerate(counts) if count},
        "maximum": maximum,
        "maximum_witness": witnesses[maximum],
        "examples": examples,
    }


def round61_regression() -> dict:
    raw = ROUND61.read_bytes()
    records = json.loads(raw)["records"]
    rows = []
    total = 0
    for record in records:
        p = record["p"]
        points = [tuple(point) for point in record["coordinates"]]
        count = 0
        mod_zero = 0
        integer_zero = 0
        lift_sample_mismatch = 0
        for indices in combinations(range(len(points)), 4):
            quad = [points[i] for i in indices]
            determinant = det4(quad)
            mod_zero += determinant % p == 0
            integer_zero += determinant == 0
            if count < 50:
                lift_sample_mismatch += determinant % p != lift_det_mod(quad, p)
            count += 1
        total += count
        rows.append({
            "p": p,
            "quadruples": count,
            "mod_zero": mod_zero,
            "integer_zero": integer_zero,
            "lift_sample_mismatch": lift_sample_mismatch,
        })
    return {
        "source": "research/experiments/original-claims/output/round61_split_prime_verified.json",
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "total_quadruples": total,
        "records": rows,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    determinants = determinant_cross_checks()
    grids = {
        "2": grid_census(2),
        "3": grid_census(3),
        "5": grid_census(5, [6, 7]),
    }
    pg32 = pg32_census()
    round61 = round61_regression()

    expected_grid_counts = {
        "2": {0: 1, 1: 4, 2: 6, 3: 4, 4: 0},
        "3": {0: 1, 1: 9, 2: 36, 3: 84, 4: 108, 5: 36,
              6: 0, 7: 0, 8: 0, 9: 0},
        "5": {6: 1600, 7: 0},
    }
    grid_mismatches = []
    for p, rows in grids.items():
        actual = {row["size"]: row["safe_count"] for row in rows}
        if actual != expected_grid_counts[p]:
            grid_mismatches.append({"p": p, "actual": actual, "expected": expected_grid_counts[p]})
    round61_bad = [row for row in round61["records"]
                   if row["mod_zero"] or row["integer_zero"] or row["lift_sample_mismatch"]]
    checks = {
        "determinant_mismatches_empty": not determinants["mismatches"],
        "determinant_quadruple_count": determinants["quadruples"] == 12777,
        "grid_counts_match": not grid_mismatches,
        "pg32_maximum_is_five": pg32["maximum"] == 5,
        "pg32_examples_valid": all(row["max_plane_intersection"] <= 3
                                    for row in pg32["examples"].values()),
        "round61_total": round61["total_quadruples"] == 12086667,
        "round61_all_zero_and_samples_match": not round61_bad,
    }
    report = {
        "all_pass": all(checks.values()),
        "checks": checks,
        "determinant_cross_checks": determinants,
        "grid_censuses": grids,
        "grid_count_mismatches": grid_mismatches,
        "pg32": pg32,
        "round61": round61,
        "round61_bad_records": round61_bad,
        "scope": "Finite checks only; the odd-prime projection proof and even-prime exclusion are in README.md.",
    }
    (OUT / "verification.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "all_pass": report["all_pass"],
        "checks": checks,
        "determinant_quadruples": determinants["quadruples"],
        "pg32_maximum": pg32["maximum"],
        "round61_quadruples": round61["total_quadruples"],
    }, ensure_ascii=False, sort_keys=True))
    if not report["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
