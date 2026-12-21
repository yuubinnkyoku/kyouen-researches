# star3-proof-0110z-20261219 — 系 CC3（一致点の完全決定）+ K2647 の第三独立検証キット

共円ゲーム研究・高速レーン 0110z セッション第 2 成果。

**位置づけ**: (★)・(P3) の k=3 全称化は並走 0040z セッションが
K2647 として出版済み（定理 C3 の 62 セル分解の系）。本キットは
同じ 2 命題を第三の独立手法（比較多項式 + 境界多項式のセル掃引。
0110z C3 の 463 原子セル・0040z の 62 セルクリーク分解とは異なる
原子集合・分解）で再証明し、さらに K2647 には含まれない新結果を加える:

- **系 CC3（新規）**: 有効直線上で W(t) = 2|H_i(t)| となる点は
  t = 2+√3（区分 11/12 の境界 ρ₁₂）のちょうど 1 点で、そのとき
  i = 2。(★)₃ が鋭敏であることを示す（無理点では一致が実際に
  起きる）。同一根認証つき zone 重複監査の完全列挙による。
- **pos 高さ集合の 14 区分地図**: どの rung 高さが W/2 未満かを
  区分毎に特定（K2647 は R 座標のカウントのみ）。
- **378 点の brute 直接検証**（indep3.py・claim map 不使用）。

## 構成

- `proof.md` — 系 CC3 の主張と証明設計、第三独立検証の被覆論証、結果表。
- `scripts/poly.py` — Sturm 根分離・区間細分・有理根検出（C3 kit と同一）。
- `scripts/c3core.py` — C3 証明エンジン（被覆監査付き版・C3 kit と同一）。
  モデル構築・claim 発見・zone_dyadics を star3 から再利用。
- `scripts/star3.py` — 本体。決定的・PROOF COMPLETE。
- `scripts/indep3.py` — 独立検証（brute W で 378 点直接チェック）。
- `outputs/star3_report.json` — 機械可読結果（checks=64, maxpos=2,
  違反 0, fatal_overlaps=0, coincidences=8 すべて同一根認証,
  pos_sets）。
- `outputs/indep3_report.json` — 独立検証結果（0 違反）。
- `outputs/run-log.txt` — 実行ログ。
- `MANIFEST-sha256.txt` — sha256。

## 再現

```bash
python3 scripts/star3.py     # 2>&1 に進行ログ、star3_report.json を生成
python3 scripts/indep3.py    # indep3_report.json を生成
```

依存: Python 3 標準ライブラリのみ（fractions・json）。決定的:
再実行はバイト同一のレポートを生成する。

## エピステミックな位置づけ

- 系 CC3 は全称機械証明（有限セル完全列挙 + Sturm 根分離 + 同一根
  認証による一致点の完全決定）。ヒューリスティックではない。
- (★)₃・(P3)₃ の正本は K2647。本キットは独立検証（verifies）。
- 有理ブレークポイント 0 件を機械確認。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費。11×11 空盤 UNKNOWN 不変。Lean 形式化未実施。
