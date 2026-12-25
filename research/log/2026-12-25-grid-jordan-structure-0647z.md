# 2026-12-25 grid-jordan-structure (0647z fastlane)

## セッション概要

- 経路: K3241 (0609z) のopen(a)「偶数ケースのe_π閉形式」とopen(b)「XのA/T上の
  Jordanブロックサイズ完全決定」を解決する全称定理セット（L1/L2/TB/TC/TA'/TD）を
  導出し、決定的検証キットで機械検証。
- 成果物:
  - `research/experiments/grid-jordan-structure-0647z-20261225/`（検証キット:
    scripts/grid_jordan_verify.py・outputs/grid_jordan_verify.json+.log・README.md
    （完全証明）・MANIFEST-sha256・MANIFEST-dependencies.txt）
  - `research/knowledge/items/K3242-grid-jordan-structure.md`
  - `research/claims/claim-2026-12-25-0647z-grid-jordan-structure.md`
- 検証結果: 1533コードケース+2559 e_π+2256 Jordan π+1533半単純/ジャンプ+
  37機構スポット+3回帰 ALL PASS・決定的（byte-identical再実行・elapsed欄以外）・
  約5秒・stdlibのみ・exit 0。

## 数学的核心（新規性）

1. **本質的因子の一意性**: t_r = v₂(c_r) = B − b_r なので essential ⟺
   2b_r > B は2因子同時に成立不能。K3241 open(a)が想定した「混合モノミアル」
   場合は空疎（非本質的因子は (1+y_s)^{c_s} = 1 で全χ成分スカラー化）。
2. **e(χ)閉形式**: 2^{b*−t*}（あるs≠r*でv_s>0）または⌈v*/2^{t*}⌉。
   上界 e_π ≤ 2^{v₂(D)} を証明し、tight条件を完全分離。
3. **完全ブロック公式**: K_j(χ) = a_j·P − max(0,a_j−v*)·Q。
   F₂次元公式はdeg π倍なし（スカラー拡大の次元保存・各根が自分のχを通る）。
4. **半単純性判定の修正**: 本質的因子があっても g_s = 1 (s≠r*) かつ
   g_{r*}の因数多重度 ≤ 2^{t*} なら半単紅。最小反例 (3,4),(1,x+1)
   （g_T = x³+1無平方）。census 77ケースの非自明なessential-semisimple。
   K3241の「本質的 ⟹ ジャンプ」という素朴な読みは誤りだったことが判明
   （rad等式自体は全パリティで正しいまま）。

## 実装上の教訓（内部メモ・再発防止）

- 混合基数ストライド（n_rが奇数を含む）のインデックス組立はビットORでなく
  加算で行うこと（ORはストライドが2の冪のときしか衝突しない）。
- rad(1)の判定はpopcount偶数 ⟺ (x+1) | rad（評価は1の係数和のparity）。
- ψ列はインデックスでなく1<<インデックス（ベクトル）を返すこと。
- T = 0（全g_r = x^{n_r}+1）のとき核は空で g_T = x^N+1（規約）。
- Jordan次元のF₂照合でdeg πを掛けないこと。

## 環境・運用

- 0647zセッション。main tip出版前は9565f2bc（n11長期レーンのbatteryが
  5-10分間隔でpush中）。出版直前に最新mainを再取得してK3242未使用・
  同名キット不存在を確認のうえ単一コミット+claims CLOSEの2段push。
- 11×11長期レーンへの接続: 記録のみ（K3242 open_questionsに記載）。
  構造補題の枝刈り効果は今回の対象外（円積代数の商の多重度構造が必要に
  なった時点でTCが閉形式を与える）。
