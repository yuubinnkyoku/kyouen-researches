"""Regenerate the tables of README.md from output/model.json.  Never hand-edit them."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARTIFACT = os.path.join(HERE, "output", "model.json")

HEADER = "## 結果（`output/model.json` から生成）\n"


def main():
    payload = json.load(open(ARTIFACT, encoding="utf-8"))
    boards = {board["q"]: board for board in payload["boards"]}
    lines = [HEADER]
    lines.append("### spread と交わり\n")
    lines.append("| q | 点 | 線 | spread 数 | 線あたり | 交わらない 2 線あたり | 交わり | 二重数え上げ |")
    lines.append("|:--|:--|:--|:--|:--|:--|:--|:--|")
    for q in sorted(boards):
        board = boards[q]
        distribution = ", ".join("%s: %d" % (k, v) for k, v in sorted(
            board["distribution"].items(), key=lambda kv: int(kv[0])))
        lines.append("| %d | %d | %d | %d | %s | %d | {%s} | %d |" % (
            q, board["points"], board["lines"], board["spreads"],
            ", ".join(str(x) for x in board["spreads_per_line"]),
            board["spreads_through_pair"], distribution, board["double_count"]))
    lines.append("")
    lines.append("### 二重数え上げが強制する分布との一致\n")
    lines.append("| q | 強制された分布 | 実測 | 一致 |")
    lines.append("|:--|:--|:--|:--|")
    for q in sorted(boards):
        board = boards[q]
        forced = payload["forced"][str(q)]
        target = {k: forced[k] for k in ("1", str(q + 1))}
        measured = {k: board["distribution"].get(k, 0) for k in ("1", str(q + 1))}
        lines.append("| %d | {1: %d, %d: %d} | %s | %s |" % (
            q, target["1"], q + 1, target[str(q + 1)],
            ", ".join("%s: %d" % (k, measured[k]) for k in ("1", str(q + 1)) if measured[k]),
            "はい" if target == measured else "いいえ"))
    lines.append("")
    lines.append("### 対称行列モデル（1 組の交わらない 2 線の上で）\n")
    lines.append("| q | 両方に交わらない線 | parametrize された数 | 像 = 全体 | 単射 | スカラー行列の本数 | regulus の大きさ |")
    lines.append("|:--|:--|:--|:--|:--|:--|:--|")
    for q in sorted(boards):
        board = boards[q]
        model = board["model"] or {}
        lines.append("| %d | %s | %s | %s | %s | %s | %d |" % (
            q, model.get("skew_to_both"), model.get("parametrised"),
            "はい" if model.get("image_equals_skew") else "いいえ",
            "はい" if model.get("parametrisation_injective") else "いいえ",
            model.get("scalar_forms"), len(board["regulus"])))
    lines.append("")
    lines.append("### 共通線集合は Q⁺(3,q) の一組の rule か\n")
    lines.append("| q | 検査した共通集合 | 二次形式の次元・零点数 | 期待する零点数 |")
    lines.append("|:--|:--|:--|:--|")
    for q in sorted(boards):
        board = boards[q]
        quadric = board["quadric"]
        shapes = ", ".join("%s: %d" % (k, v) for k, v in sorted(quadric["shapes"].items()))
        lines.append("| %d | %d | %s | %d |" % (
            q, quadric["checked"], shapes or "(該当なし)", (q + 1) * (q + 1)))
    lines.append("")
    lines.append("### 共通線集合と「基準の regulus」の一致\n")
    lines.append("| q | 検査した対 | 基準 regulus と一致 | 交わりの内訳 |")
    lines.append("|:--|:--|:--|:--|")
    for q in sorted(boards):
        board = boards[q]
        common = board["common_sets"]
        overlap = ", ".join("%s: %d" % kv for kv in sorted(
            common["overlap"].items(), key=lambda kv: int(kv[0])))
        lines.append("| %d | %d | %d | %s |" % (
            q, common["checked"], common["exact"], overlap or "(該当なし)"))
    lines.append("")
    gates = payload["gates"]
    lines.append("ゲート: %d 通過、%d 失敗。" % (gates["passed"], gates["failed"]))
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.write(main())
