# 2026-12-25 grid-pairwise-c4-dual (0840z fastlane)

## セッション概要

- 経路: K3245（0755z・K3239残open 3件解決）出版後、次の最高価値課題として
  K3244 open「C4逆写像」に着手。K3245のログに記録した優先順位
  （TIGHT g側特徴づけとの統一 → C4逆写像）の2番目。設計は紙上で先に固まった:
  per-φでは (k, cs_φ) ↔ P_φ がK3239+K3244 L2の即係として双射になり、
  逆写像は「ゼロ埋めで {s_2..s_k} を復元して多重度 i を付ける」の1行。
  jointでは ψ の割り当て替えで同型KのP_jointが変わる反例が構成でき、
  さらに必要条件（k≥3・≥2φ）が3行で証明できる。
- 成果物:
  - `research/experiments/grid-pairwise-c4-dual-0840z-20261225/`
    （検証キット: scripts/grid_pairwise_c4_dual_verify.py・
    outputs/grid_pairwise_c4_dual_verify.json+.log・README.md（完全証明書）・
    MANIFEST-sha256・MANIFEST-dependencies.txt）
  - `research/knowledge/items/K3246-grid-pairwise-c4-dual.md`
  - `research/claims/claim-2026-12-25-0840z-grid-pairwise-c4-dual.md`
- 検証結果: core 3728 + ext 2072 = 5802ケース ALL PASS・fail 0・
  決定的（byte-identical再実行2回+キット内1回）・純多項式演算（行列なし）・
  約0.2秒。per-φラウンドトリップ17708+17708・反例6チェック全成立。
- 追加発見: core/extセンサス内に6クラスの自然衝突
  （191モジュールクラス中・at-risk 67クラス中6・at-risk外0）。
  反例を構成しなくてもケース空間内にjoint非決定性が自然発生している。

## 技術メモ（再発防止・次セッション向け）

- **逆写像の鍵はゼロ埋め**: cs_φ は {s_2..s_k} の正部分しか保持しないので、
  ゼロの個数 z = (k−1) − |cs_φ| が k から復元できる点が本質。
  s_1 はどのペア最小値にも現れない（K3244 C4の「Pはs_1を決定しない」の裏返し）。
- **反例の作り方**: 2つのφの正値の「どの座標に置くか」を入れ替える。
  per-φソート済み多重集合は不変だが、ペアごとの積（gcd多項式）は変わる。
  n=(12,12,12) は x^12+1 = (x+1)^4(x²+x+1)^4 で2つのφが同じ冪を持つので
  cof の割り当て自由度が最大。cof_3 = 1（自明成分）も許容される
  （g_3 = x^12+1・W_3 = 0・K3238設定の退化端）。
- **必要条件の証明**: cs_ψ = ∅ ⟹ #{r: v_{ψ,r} > 0} ≤ 1 ⟹ 全ペアで
  min = 0。k=2 はペアが1つ。よって ≥2φ かつ k≥3 が必要。
- K3245 kit の算術コア（factor_xn1・v_phi・divisor_list・TUPLES）をそのまま
  継承すると core ケース数 3728 が自動的に再現される（センサス比較アンカー）。

## 次の候補（K3247以降・優先度順）

- K3244 open「TIGHT witness喪失のg側特徴づけ」とGENのmg≥2条件の統一
  （K3245ログから引き継ぎ・gの(x+1)-冪消費が両方を動く）。
- at-riskクラス内衝突の完全特徴づけ（どの(cs, k)なら割り当て替えが実現可能か）。
- 衝突クラスでのTIGHT挙動: 同じKでもP_jointが違えばペアワイズwitness構造が違い、
  ord(τ|_K)は同じでもGとのtight比較が変わりうるか。
- SPL分裂の標準性・全x同変分裂の分類（K3245 open）。
- q点版・固定幅へのORB/GEN/SPL/C4D移植。

## エピステミック状態

- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。
- 並走セッション（n11長期レーン）は出版直前の最新main再取得で回避確認。
