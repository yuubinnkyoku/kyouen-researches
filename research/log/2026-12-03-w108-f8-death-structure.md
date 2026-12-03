# 2026-12-03 w108: f=8 (8乗) 死の構造 — 定理 D₈ (K1587 予言の第2弾検証)

## 背景

w107 (K1588) で f=6 予言を機械検証し、K1587 の分類 (ブロック・衝突・flag・2-slack
深さ・奇 slack・B型可能性) が正確であることを確認した。w108 は次の f=8 予言を検証した。
f=8 は奇素因数を持たない最初の f で、「奇 slack なし・B型キラー不可能」の退化形が
純粋に現れる。

## やったこと

- w107.js を 8 乗に拡張した w108.js (d8 モード: eighth 像・B₈ 規則・LDC₈・衝突 {17}・
  構成的生存・転移行列 (f2/f4/f8)・witness・collapse-check) を作成。
- k=4..50・NPGL/GSPLIT 両側・5,267 実現パターン (w106/w107 と同一集合) で全照合。

## 結果 (すべて違反 0)

- **LDC₈**: dead₈ ⟺ flag₈ ∨ killer ∨ collision{17} (5,267 照合)。
- **D₈ パターン形式**: dead₈ ⟺ flag₈ (p ≢ 1 (mod 16)) ∨ tw2 (A₄/A₈/A₁₆/A₃₂・
  2-slack 深さ 5) ∨ tw3 (A₃ off 単独) ∨ tw5′ (A₅ off 単独) ∨ tw17 (A₁₇∧B₁₇ ∧ 17|k)。
  奇 slack なしのためスラックキラー項なしの純粋形。
- **単調性が完全な全順序チェーン**: 転移行列 (f2,f4,f8) は AAA:492 AAD:61 ADD:468
  DDD:4246 の4種のみ。dead₂ (4,246) ⊊ dead₄ (4,714) ⊊ dead₈ (4,775)、
  dead₂/dead₄ は w102/w106 公表値と完全一致 (独立回帰)。
- **3-block・5-block は p|k 不要** (3∤k 死亡 1,622・5∤k 死亡 993)。
- **17 衝突**: 76 死亡 (k=17, 34 のみ)。
- **K1₈ (全称)**: B型キラー 0 (K1588 一般系の直接実証)。
- **L₈**: 飢餓 witness ⊆ {2,3,5,17} (f=6 の {2,3,5,7,13} に対し 7 が外れ 17 が入る)。
- 死亡 4,775 (90.7%) = flag 2,687 + killer 2,012 + 17衝突 76。
  キラーソース: 2-slack 955 / 3-block 813 / 5-block 312 / 複合 0。
  B₈ 規則照合 79,272 ペア OK。構成的生存 492 全成功、死亡の局所失敗 76 は 17 衝突と、
  検証失敗 2,012 は killer-only と完全一致。

## 成果物

- research/experiments/w108-f8-death-structure-20261203/ (README.md・proof.md・w108.js・outputs 3 本)
- research/knowledge/items/K1589-f8-death-structure.md (kind: proposition / status: proved)
- K1587・K1588 の限界節の f=8 次候補記述を実証済みに更新 (本文の定理は不変)

## 次の候補

1. f=9 (奇 f・ブロックなし・衝突 {3,7,19}・flag なし・3-slack 深さ 3・B型可能):
   「奇 f は flag なし・B型あり」の f=3 との比較。f=3 で実現した B型 3-slack の
   f=9 版 (深さ 3) が最初の B型 実現候補。
2. D_f の⟸方向 (tw ⟹ 死) の任意 k 一般証明 (「realized ⟹ pin は浅い」補題)。
3. 17 衝突の厚み検証 (k=51 延長)。

## 備考

- repo は GitHub API 経由で操作 (check.py/build.py 未実行、慣例的開示)。
- 11×11 は本レーンの対象外。
- w107 の f=8 flag 条件の誤記 (p ≡ 1 (mod 8) → 正しくは p ≡ 1 (mod 16)) は
  w107 push 直後に訂正済み (commit 21489774)。w108 の理論値は訂正後の値を使用。
