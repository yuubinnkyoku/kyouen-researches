# 2026-12-03 w107: f=6 (6乗) 死の構造 — 定理 D₆ (K1587 予言の機械検証)

## 背景

w106 (K1586/K1587) で一般 f 素数分類を確定し、f=6 の死の構造を予言した
(ブロック {3,7}・衝突 {5,13}・flag 素数 p ≡ 3 (mod 4)・2-slack 深さ 3・
3-slack 深さ 2・dead₂∪dead₃ ⊆ dead₆)。w107 はこれを直接検証した。

## やったこと

- w106.js のコアを不改変複製し、d6 モード (sixth 像・B₆ 規則・LDC₆・衝突 {5,13}・
  構成的生存・転移行列 (f2/f3/f6)・witness・collapse-check) を追加した w107.js を作成。
- k=4..50・NPGL/GSPLIT 両側・5,267 実現パターン (w106 と同一集合) で全照合。

## 結果 (すべて違反 0)

- **LDC₆**: dead₆ ⟺ flag₂ ∨ killer ∨ collision{5,13} (5,267 照合)。
- **D₆ パターン形式**: dead₆ ⟺ flag₂ ∨ tw2 ∨ tw3 ∨ tw7 ∨ tw5 ∨ tw13 ∨ 3-slack キラー。
- **単調性**: dead₂ ⟹ dead₆ ∧ dead₃ ⟹ dead₆。転移行列 AAA:648 AAD:137 ADD:236
  DAD:3549 DDD:697 (DDA/ADA 型 0)。dead₂=4,246・dead₃=933 は w102/w104 公表値と
  完全一致 (独立回帰)。
- **7-block は 7|k 不要** (7∤k 死亡 740 件)、**3-block は 3|k 不要** (3∤k 死亡 1,622 件)。
  f=3 の 7 衝突・f=2 の 3 衝突 (p|k ∧ B_p off 必要) との差を直接実証。
- **K1₆ (新規・全称証明)**: f=6 に B型キラーは存在しない (ε₃=−1 ⟹ flag₆、
  3 ≡ 3 (mod 4))。f=3 の B型 158 件との差を v₂(p−1) ≤ v₂(f) 分岐で説明。
  系: B型は奇素数 p|f で v₂(p−1) > v₂(f) のときのみ可能 (f=10 が次の候補)。
- **L₆**: 飢餓 witness ⊆ {2,3,5,7,13} (証明スケッチ付き)。
- 死亡 4,619 (87.7%) = flag 2,109 + killer-only 2,164 + 衝突 346 (5: 278、13: 68、
  264 はキラーと併存)。キラーソース: 2-slack 1,013 / 3-slack 156 / 3-block 1,011 /
  7-block 248 / 複合 0。B₆ 規則照合 79,272 ペア OK。
- 構成的生存: 生存 648 全てで r = s·u を構成。死亡の局所失敗 346 は衝突と、
  検証失敗 2,164 は killer-only と完全一致 (LDC₆ の分解の独立確認)。

## 成果物

- research/experiments/w107-f6-death-structure-20261203/ (README.md・proof.md・w107.js・outputs 3 本)
- research/knowledge/items/K1588-f6-death-structure.md (kind: proposition / status: proved)
- K1587 の限界節・f=6 予想節を機械検証済みに更新 (本文の定理・分類は不変)

## 次の候補

1. f=8 (ブロック {3,5}・衝突 {17}・2-slack 深さ 5・非 flag 素数 p ≡ 1 (mod 16)・B型不可) —
   K1587 分類の次の予言。powImageData(M,8) は汎用実装済みで d8 モード追加のみ。
2. B型キラーの一般系 (v₂(p−1) > v₂(f) 分岐) の f=10 での検証は重い (M が大きい) ので
   f=8 の後に判断。
3. D_f の⟸方向 (tw ⟹ 死) の任意 k 一般証明 (「realized ⟹ pin は浅い」補題)。

## 備考

- repo は GitHub API 経由で操作 (check.py/build.py 未実行、慣例的開示)。
- 11×11 は本レーンの対象外。本成果は 11×11 の枝刈りに未接続。
- push 時の最新 main は 993892f3 (w106) で競合なし (n11 レーンの同時 push なし)。
