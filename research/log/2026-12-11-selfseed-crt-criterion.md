# 2026-12-11 セッションログ — 自己増殖傾きの CRT 半位相判定と u,v ≤ 2000 掃引（K2148）

高速レーン・第13成果。K2146（第12成果・18:20Z）の開放問題①②に直接着手。

## 実施内容

1. **CRT 半位相判定定理の発見と全称証明**（紙証明+機械検証）:
   可解 ⟺ 各素数冪 p^a ‖ uv で ρ_p = η² の分裂環位数 m_p が偶数 ∧
   半位相合同系 k ≡ m_p/2 (mod m_p) が CRT 可解。
   補題A（D'' ≡ v⁴, 4u⁴, u⁴, 4v⁴ (mod p) → p^a で平方剰余・分裂）
   + 補題B（分裂環で r′ = r⁻¹ より x_k ≡ 0 ⟺ ρ^k ≡ −1・2行証明）。
   K2146 T4' の局所障害は m_p 奇数（odd-order 障害）として説明される。
2. **掃引拡張 u,v ≤ 2000**（sweep_ext.js・RESUME 対応）:
   有効 924,148 → localOK 28,066 → 可解ちょうど 1,412
   （累積 5/24/39/102/391/1412 @ 100/200/300/500/1000/2000）。
   kmin 中央値 5,135・最大 235,221（軌道法では族当たり最大 23 万歩、
   CRT 判定は素数冪の位数計算のみ）。障害分解 odd-order 24,267 (91.1%)・
   CRT 不整合 2,387。全族 boundsCheck allPass（mod 2w・整数不等式）。
   ≤300 の可解 39 族は材料化証人（sha256 固定）。
3. **T3 骨格との整合**: 全 1,412 族の初出 d₃ ≥ 10^911（Fibonacci 型下界・
   実現最小 (37,53,1) の 10^2389）→ 骨格窓への新族寄与は厳密に 0。
4. **検証**: compare_100.js で K2146 出版 selfseed_sweep_100.json と
   完全一致（2,302 有効・96 localOK・5 可解・fieldDiffs=0）。
   軌道法 vs CRT 法の相互検証 mismatch=0（全可解 + w ≤ 10^5）。
   criterion_verify.js V1..V7 ALL PASS（V1 補題B 33,200・V2 全族
   ρ^{kmin} ≡ −1 3,386 素数冪・V3 300・V4 199・V5 補題A 74,674・
   V7 証人 sha256 独立再計算 39/39）。

## 実装教訓（機械実証・出版に記録）

- 3因子積 `Dw·y1·y` は w > 約 2.1×10⁵ で w³ > 2^53 を超え Number で
  静かに壊れる。軌道法 vs CRT 法の相互検証が捕捉し、
  `(Dw·y1 % w)` 縮約で修正。巨大掃引の前に独立アルゴリズムの
  相互検証を用意すべきという運用則の実例。
- サンドボックスのファイル読み出しツールは1呼び出し約 64KB 上限で、
  行数指定してもバイト上限で打ち切られる（行数×行長 < 64KB で
  チャンク設計しないと静かな欠落）。出版時のチャンク再構成で
  発見・修正（join 長と sha256 で完全性を検証してから push）。

## 出版

- kit: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/
  （scripts 5・output 7・README・MANIFEST sha256 ピン）。
- item: research/knowledge/items/K2148-four-row-q8-selfseed-crt-criterion.md
  （kind: proposition・status: proved・extends K2146）。
- K2146 アメンド: 開放問題①②の解決を K2148 に参照（③は未解決のまま）。
- 巨大中間产物（sweep_{100..2000}.json・ckpt_*.jsonl）は再生成可能のため
  非出版（K2147 と同じ方針）。unsolvable はサイズ制約で p1/p2 分割。

## エピステミック状態の開示

判定定理・補題A/B は全称（紙証明+機械検証）。掃引は u,v ≤ 2000 の
計算機有限全称（両側の決定が厳密）。可解 1,412 族の存在は厳密
（うち 39 族は材料化証人）。11×11 空盤は UNKNOWN のまま・
verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・
check.py/build.py は checkout なしで未実行・パソコン到達不可（scheduled task）。
