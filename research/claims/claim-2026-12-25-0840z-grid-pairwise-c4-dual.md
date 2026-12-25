---
claim_id: claim-2026-12-25-0840z-grid-pairwise-c4-dual
session: 2026-12-25 0840z fastlane
status: CLOSED
created: 2026-12-25
items: [K3246]
---

# claim: C4双対定理（per-φ双射・joint逆写像非存在・衝突の必要条件・K3246）

## 目標

K3244 open「C4の逆: Kの不変因子からペアワイズgcd多重集合を復元する
構成的アルゴリズムの有無」を解決する。

## 主張（仮番号 K3246）

1. **C4D-INVERSE**: per-φでは逆写像は存在して明示的。
   z = (k−1) − |cs_φ| 個のゼロを埋めて D = {s_2..s_k} を降順復元し
   P_φ = {t_i: 多重度 i}。K3239 + K3244 L2 の即係。
   (k, cs_φ) ↔ P_φ は構成的双射。
2. **C4D-FAIL**: joint多項式多重集合 P_joint の逆写像は存在しない。
   明示反例（k=3・n=(12,12,12)）: A: cof = ((x+1)²ψ, (x+1)ψ, 1) と
   B: cof = ((x+1)²ψ, (x+1), ψ) は cs・H・dim K すべて一致（K_A ≅ K_B）だが
   P_A = {(x+1)ψ, 1, 1} ≠ P_B = {x+1, ψ, 1}。K3244 C4の写像は単射でない。
3. **C4D-NEC**: joint非決定性には k ≥ 3 かつ cs ≠ ∅ なφが2つ以上必要
   （k=2は単一ペア・cs=∅のφは全ペアmin=0）。証明つき。

## 検証

- core 3728（K3243/K3244/K3245と同一ケース空間）+ ext 2072 = 5802ケース
  ALL PASS・fail 0・決定的（byte-identical再実行2回+キット内1回）・
  stdlibのみ・純多項式演算・約0.2秒・exit 0。
- per-φラウンドトリップ: 逆写像17708・前向き三角形数再構成17708
  （K3244の17704チェックと同一空間）。
- 反例A/B: cs・H・dim（2ルート）・加群キー一致・P_joint不一致の6チェック全成立。
- センサス: 191モジュールクラス・6クラスがP_joint多重・at-risk（k≥3かつ≥2φ）
  67クラス中6衝突・at-risk外0（必要条件と整合）。

## エピステミック開示

- K3244 C4（前向き）はK3244の定理。C4D-INVERSE/FAIL/NECが本項の新規。
- 反例の同型はK3239分類定理による（不変因子一致 ⟹ 同型）。
- センサス統計は有限データ。11×11空盤UNKNOWN不変・verdicts不消費・
  check.py/build.py未実施（repo checkoutなし・慣例開示）。
- K番号は仮番号（出版時に最新mainで空き確認）。q点版・固定幅には未到達。

## CLOSE (2026-12-25 0840z)

- 出版完了: commit 698f0eb8（main・単一コミット9ファイル）。
- fetch-back照合: 9/9 byte-exact一致（remote raw == local raw）。
- K3244 open「C4逆写像」はK3246（C4D-INVERSE/FAIL/NEC）で解決済みとしてクローズ。
