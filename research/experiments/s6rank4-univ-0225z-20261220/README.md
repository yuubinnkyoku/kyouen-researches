# s6rank4-univ-0225z — 定理 R4-UNIV の検証キット

s=6, ep>0 の全有理 spot で q0 rank = 4 exactly (box_q0 未満の達成値はちょうど
{D, minV, F4}) を機械区間認証するキット。詳細な証明構造は proof.md。

## ファイル一覧

- proof.md — 証明 (§0 主張〜§11 慣例開示)
- addendum-ycollapse.md — 補題 Y-COLLAPSE (s=6 ep>0 で第四値 Y が box_q0 を飛び越える機構、rank = 4 の構造的説明)
- r4cert.js — メイン検証器 (node で実行、依存なし)
- ycollapse.js — 補題 Y-COLLAPSE の検証 (grid/qsqrt3/constants/sweep の 4 モード)
- model.js — 盤面 18 点の定義 (repo の model.js と同一)
- xcheck.js — 独立 float クロスチェック (5000 φ × 8568 集合)
- outputs/ — 実行出力 (r4-certify/enum/polyid/sweep + r4-ycollapse-{grid,qsqrt3,constants,sweep})
- MANIFEST-sha256.txt — ファイルの sha256 (MANIFEST 自身を除く)

## 実行方法

node r4cert.js polyid    # 36 恒等式の係数比較認証
node r4cert.js enum      # 161 spot 完全列挙 (vals/達成族/rank4/順序)
node r4cert.js sweep     # 360 spot × 18 族集合の box5 === 整数形 (BigInt)
node r4cert.js certify   # 25722 タスクの strip + interval 全称認証 (約 4 秒)
node r4cert.js <mode> > outputs/r4-<mode>.json   # 出力の保存

node xcheck.js           # 独立 float クロスチェック (約 30 秒)
node ycollapse.js all    # 補題 Y-COLLAPSE の全モード検証

certify のみ結果を stdout に JSON で出力する (それ以外も同様)。
2 回実行で byte 一致することを確認済み (決定性)。

## モード間の関係

- polyid: model ↔ 原子表 ↔ 閉形式の恒等性 (§1, §2)
- enum: 有限だが完全な列挙による独立確認 (§9)
- sweep: 整数形との一致の拡大確認 (§2)
- certify: 全称主張の本体 (§4-§7)。strip (§6.1) + interior (§6.2) の 2 段階。
- xcheck: certify と独立のコード経路による float での一致確認 (§9)

## エピステミック状態

[PROVED] (機械区間認証)。ただし repo 慣例に従い:
実装は決定性・float クロスチェックで多重確認したが、機械検証一般と同様に
実装バグの可能性は完全には排除されない。手証明の形式検証 (Lean 等) は未実施。
