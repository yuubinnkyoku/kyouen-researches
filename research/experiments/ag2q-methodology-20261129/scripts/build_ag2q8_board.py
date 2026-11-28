"""AG(2,8) board の独立構築（アフィン平面の直接構成）と census。

origin/main の pg2q8-cap-game-20261125 は PG(2,8) を構成してから
無限遠直線を除いて AG(2,8) を導出した。本スクリプトは独立の検査として
**直接アフィン構成**（GF(8)^2 の点、直線を y = m x + b と x = a で生成）を行い、
盤公理を全数検査したうえで既存 board と曲線集合として一致するかを照合する。

GF(8) = GF(2)[x]/(x^3+x+1)（原始元 g=2）。
点の番号: index = 8*x + y（x, y は GF(8) 元の int 表現 0..7）。
この規約は既存 board_ag2q8.txt の曲線（例: 0 10 20 30 35 41 55 61 が
y = 2*x の直線）と一致することを --reference 照合で確認する。

使い方:
    python build_ag2q8_board.py --reference output/reference/board_ag2q8_main.txt \
        --ag2q7 output/reference/board_ag2q7_main.txt

出力:
    output/board_ag2q8_independent.txt   board ファイル（design-kyouen-witt 系形式）
    output/board_census_ag2q8.json       census（曲線数・サイズヒストグラム・次数・
                                         平行類・公理検査・既存盤照合結果）
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"

Q = 8


def gmul(a: int, b: int) -> int:
    """GF(8) = GF(2)[x]/(x^3+x+1) の積（0b1011 で還元、原始元 2）。"""
    r = 0
    for i in range(3):
        if (b >> i) & 1:
            r ^= a << i
    for bit in (5, 4, 3):
        if (r >> bit) & 1:
            r ^= 0b1011 << (bit - 3)
    return r & 7


def ginv(a: int) -> int:
    for y in range(1, Q):
        if gmul(a, y) == 1:
            return y
    raise ValueError(a)


def build_ag2q8() -> tuple[int, list[list[int]]]:
    n = Q * Q
    curves: list[list[int]] = []
    # 垂直直線 x = a
    for a in range(Q):
        curves.append(sorted(8 * a + y for y in range(Q)))
    # 非垂直直線 y = m x + b（GF(2) 加法 = XOR）
    for m in range(Q):
        for b in range(Q):
            line = []  # y = m*x + b
            for x in range(Q):
                y = gmul(m, x) ^ b  # GF(2) 加法 = XOR
                line.append(8 * x + y)
            curves.append(sorted(line))
    return n, curves


def check_axioms(n: int, curves: list[list[int]]) -> dict:
    sizes = {}
    for c in curves:
        assert len(set(c)) == len(c), "curve has duplicate points"
        sizes[len(c)] = sizes.get(len(c), 0) + 1
    deg = [0] * n
    for c in curves:
        for p in c:
            deg[p] += 1
    pair: dict[tuple[int, int], int] = {}
    for c in curves:
        for i in range(len(c)):
            for j in range(i + 1, len(c)):
                key = (c[i], c[j])
                pair[key] = pair.get(key, 0) + 1
    total_pairs = n * (n - 1) // 2
    assert len(pair) == total_pairs, (len(pair), total_pairs)
    assert set(pair.values()) == {1}, "pair lambda != 1"
    # 平行類: アフィン平面では「共有点なし」が同値関係になる（直線盤の性質）
    cs = [set(c) for c in curves]
    seen = set()
    classes: list[list[int]] = []
    for i in range(len(curves)):
        if i in seen:
            continue
        cls = [i] + [j for j in range(len(curves)) if j != i and not (cs[j] & cs[i])]
        assert len(cls) * len(curves[0]) == n, (i, len(cls))
        cover = set().union(*(cs[j] for j in cls))
        assert len(cover) == n, (i, len(cover))
        seen.update(cls)
        classes.append(sorted(cls))
    return {
        "n": n,
        "curves": len(curves),
        "curve_size_histogram": sizes,
        "point_degree_histogram": {d: deg.count(d) for d in set(deg)},
        "pair_lambda": 1,
        "parallel_classes": len(classes),
        "parallel_class_sizes": sorted(len(c) for c in classes),
    }


def load_board(path: Path) -> tuple[int, list[list[int]]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    n, b = map(int, lines[0].split())
    curves = [[int(t) for t in ln.split()[1:]] for ln in lines[1 : 1 + b]]
    return n, curves


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reference", type=Path, default=OUT / "reference" / "board_ag2q8_main.txt")
    ap.add_argument("--ag2q7", type=Path, default=OUT / "reference" / "board_ag2q7_main.txt")
    args = ap.parse_args()

    n, curves = build_ag2q8()
    stats = check_axioms(n, curves)

    # GF(8) 演算の自己検査（原始元 2 の位数 7）
    order = 1
    e = 2
    while e != 1:
        e = gmul(e, 2)
        order += 1
    assert order == 7, order

    OUT.mkdir(parents=True, exist_ok=True)
    board_path = OUT / "board_ag2q8_independent.txt"
    with board_path.open("w", encoding="utf-8") as fh:
        fh.write(f"{n} {len(curves)}\n")
        for c in curves:
            fh.write(f"{len(c)} " + " ".join(map(str, c)) + "\n")

    result = {
        "board": "AG(2,8) direct affine construction",
        "field": "GF(8)=GF(2)[x]/(x^3+x+1), primitive element 2, addition=XOR",
        "point_index": "8*x+y",
        "construction": "8 vertical lines x=a + 64 lines y=m*x+b (m,b in GF(8))",
        "axioms": stats,
        "board_file": "research/experiments/ag2q-methodology-20261129/output/board_ag2q8_independent.txt",
    }

    # 既存 board（origin/main pg2q8-cap-game-20261125, PG から導出）と照合
    rn, rcurves = load_board(args.reference)
    mine = {tuple(c) for c in curves}
    theirs = {tuple(c) for c in rcurves}
    result["reference"] = {
        "path": str(args.reference),
        "n": rn,
        "curves": len(rcurves),
        "exact_set_match": mine == theirs,
        "missing_in_mine": sorted(theirs - mine)[:3],
        "extra_in_mine": sorted(mine - theirs)[:3],
        "identical_file_order": curves == rcurves,
    }
    assert rn == n and mine == theirs, "reference mismatch"

    # AG(2,7) 既存 board との比較（同じ census を既存盤にも実行）
    a7n, a7curves = load_board(args.ag2q7)
    a7stats = check_axioms(a7n, a7curves)
    result["ag2q7_reference"] = {
        "path": str(args.ag2q7),
        "axioms": a7stats,
        "design": "2-(q^2, q, 1) Steiner (affine plane lines)",
    }
    result["comparison_ag2q7_vs_ag2q8"] = {
        "AG(2,7)": {"n": a7stats["n"], "curves": a7stats["curves"],
                    "curve_size": a7stats["curve_size_histogram"],
                    "degree": a7stats["point_degree_histogram"],
                    "parallel_classes": a7stats["parallel_classes"]},
        "AG(2,8)": {"n": stats["n"], "curves": stats["curves"],
                    "curve_size": stats["curve_size_histogram"],
                    "degree": stats["point_degree_histogram"],
                    "parallel_classes": stats["parallel_classes"]},
        "note": "いずれも 2-(q^2,q,1): v=q^2, b=q^2+q, r=q+1, k=q, lambda=1。"
                "board の curves は楕円曲線的な円ではなくアフィン直線（各 q 点）。",
    }

    census_path = OUT / "board_census_ag2q8.json"
    census_path.write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result["axioms"], ensure_ascii=False))
    print("reference exact_set_match:", result["reference"]["exact_set_match"],
          "identical_file_order:", result["reference"]["identical_file_order"])
    print("wrote", board_path.name, "and", census_path.name)


if __name__ == "__main__":
    main()
