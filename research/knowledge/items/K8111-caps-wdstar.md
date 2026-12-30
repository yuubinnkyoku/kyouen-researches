---
id: K8111
title: CAPS W(t,d) 関数による d* 構造の全称化 — 補題V (Vandermonde形・I_d の n 多項式表示)・定理UL (上界法則 t ≤ 2d−1 ⟹ I_d > 0・d* ≤ max(2,⌊t/2⌋))・定理ED (W(t,d) < ∞ ⟺ t ≥ 2d)・定理SB (⌊L(d)⌋+1 ≤ W_d ≤ d²−3d+6・系ASY: W_d/d² → 1)・定理LIM (lim_{t→∞}W(t,d) = d)・系TW/系B (W の t 非増加・万能括弧、K8098+K8093 による)・予想SL (W_d = ⌈(6d²−19d+27)/6⌉+η_d)・t ≤ 24 行完全決定
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: [caps-wdstar]
relations:
- type: extends
  target: K8093
  note: 系W (up-ray) により d ≤ d*(t,w) ⟺ W(t,d) ≤ w が成立し d* マップを W 関数に完全帰着。G(M) 自由化を補題V で n の多項式に正規化し ED/LIM の核に使用
- type: extends
  target: K8098
  note: 系T (I_d(t,w)<0 ⟹ I_d(t+1,w)<0、K8093 予想T の全称解決) と K8093 系W から系TW (W(t+1,d) ≤ W(t,d) 全称) が従う。X11 が W-form での回帰証拠 (100 比較 0 違反)。系TW と SB-U を合わせて系B (d ≤ W(t,d) ≤ d²−3d+6, t ≥ 2d) を得る
- type: extends
  target: K8092
  note: 定理U (I_d 厳密増加・単一境界 d*) の上に W(t,d) := min{w ≥ d : I_d < 0} を定義。d* テーブルの t ≤ 24 行を有限厳密計算で完全決定 (d* ≥ 4 領域 w=4→11, w=5→10, w=6,7→9, w≥8→8 を W(·,4) の値として再定式化、X12 で回帰)
- type: related
  target: K8091
  note: 補題I2 (d* ≥ 3 ⟺ t ≥ 7 or (t=6,w≥4)) と定理UL を合わせて t=6・7 行を完全決定。定理LIM の d=3 場合 (t₀(3)=7) も K8091 から
- type: related
  target: K8086
  note: クロス除数問題の存在側 (below-Φ(m+1) への侵入) の d ≥ 3 構造が W(t,d) ≤ w の形で読み取れる (d=1 は K8092、一般 m の勝者判定は残課題)
artifacts:
- path: research/experiments/caps-wdstar-20261230/README.md
  role: proof
  note: 補題V 導出 (Vandermonde 恒等式)・定理UL 4ケース手証明 (t=3/t=4/t≥5∧d≥4/t=2d−1 先頭項消滅)・定理ED (UL + 首項係数 2d−1−t < 0 の次数論法)・定理SB-L (Case A: δ=2d·frac(L) ≥ 1 と C ≥ 2^{2d−1} > 8d⁴ チェーン d≥9 + Cauchy、Case B ⟺ d=5 の同定 (mod d ≡ −5・偶奇) と直接計算)・定理SB-U (正規化 T₁ exact・1−T₁=(d²+5)/Den、T₂ ≤ (2/3)M 差多項式 18d⁴−48d³+50d²+12d+52 Cauchy、tail ≤ 2C(d−1,4)u³(1+u)^{d−5} < (1/6)M、eps < (1/6)M)・定理LIM (v ≤ 1/(d−2) 常成立・和上界・eps・κ ≥ 8d−6 > e(d−1)+1、t₀(d)=10d−7)・系TW/系B (K8098+K8093 による)・予想SL 機構 (19/6 相殺・w₀ 整数化・O(1/d²) 剰余符号反転 d=9→15)・t_d(d) ~ (2e−2)d 機構・スコープ明記
- path: research/experiments/caps-wdstar-20261230/scripts/verify_wdstar.py
  role: verifier
  note: X1-X15 fail-closed 機械検証 (engine 回帰 675点・補題V 2660点・UL 走査 4862点・UL ケース 5798リンク・系 456点・ED 140点・up-ray 2117点・SB-L 98/98+チェーン+Cauchy・SB-U 98/98+厳密 Fraction+Cauchy・SL 98/98・W表+系TW 回帰+t_d+行決定 336点・K8091/K8092 回帰・LIM 122点)
- path: research/experiments/caps-wdstar-20261230/output/wdstar_verification.json
  role: evidence
  note: 全ゲート報告 (all_pass: true) + W_d 表 d=3..100 + W(t,d) 表 d=3..12 + 対角閾値 t_d(d) d=3..14 + t ≤ 12 行 W リスト
- path: research/experiments/caps-wdstar-20261230/MANIFEST.sha256
  role: manifest
scope: W(t,d) 関数軸 (行内位置不使用)。補題V・定理UL・定理ED・定理SB-L・定理SB-U・系ASY・定理LIM・系B は全 t ≥ 3・d ≥ 3 (w ≥ d) の全称定理 (手証明 + fail-closed 機械確認; SB は d ≤ 100 直接 + 明示チェーン/Cauchy 根限界による全 d ≥ 9 (下界)・d ≥ 12 (上界) 拡張)。系TW は導入定理 (K8098 系T + K8093 系W) からの全称系。t ≤ 24 行は有限厳密計算による完全決定 (単一 w の主張は有限計算で厳密)。t_d(d) は d ≤ 150 で有限厳密決定。予想SL (d ≤ 600)・予想D3 (差分 {3,4}, d ≤ 150)・(2e−2)d 機構は有限証拠のみで全称主張しない。W(t,d) の一般閉形式・勝者判定・d ≥ 3 のティア値・11×11 判定 (verdicts 不消費)・ゲーム勝敗には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 手証明 (README 完全記述、UL 4ケース・SB-L Case A/B・SB-U 3分割・LIM チェーン) + 機械検証 X1-X13 ALL PASS (~1秒): X1 engine 回帰 675点 0 bad、X2 補題V 3形式一致 2660点 0 bad、X3 UL 走査 4862点 0 bad、X4 UL 証明ケースチェーン 5798リンク 0 bad、X5 系走査 456点 0 bad、X6 ED 二分法 140点 0 bad、X7 up-ray 2117点 0 bad、X8 SB-L (Case B 同定 d=3..200、I_d(2d,⌊L⌋)>0 98/98、リンク d=9..60+Cauchy/比率) 0 bad、X9 SB-U (I_d(2d,d²−3d+6)<0 98/98、厳密 Fraction d=12..100、差多項式 18d⁴−… Cauchy、2d²<(d−3)³、5^{2d−1}≥48d²) 0 bad、X10 予想SL 98/98 d=3..100 (W_100=9688)、X14 追記: 予想SL d=101..600 500/500 (計 598/598、W_600=358105、η=1 は d≡3 mod 6 ≥15 の 99 点)・高速形式 (G閉形式・縦Pascal) 819点一致・t_d d=15..24 (49,52,…,80)・W表 d≤16・行 t=13..16 brute==W-form・SB括弧スポット d=1000,10000、X15 追記2: 行 t=17..24 決定 (brute==W-form w≤40・W(2d,d)==SL d=9..12: 57,73,91,111・系TW 回帰)・t_d d=25..150 (t_d(150)=513)・差分 {3,4} 147/147・倍加3位置 18 点 (9,…,144) 間隔 {7,9} のみ、X11 W表 110点・系TW (K8098 W-form) 回帰 100比較 0違反・t_d d=3..14・行決定 336点 0 bad、X12 K8091/K8092 回帰 0 bad、X13 LIM 122点 0 bad。
---

# K8111: W(t,d) 関数による d* 構造の全称化

K8093 系W (up-ray) により d* マップは W(t,d) := min{w ≥ d : I_d < 0} に
完全帰着する。本キットは W を主対象として構造を全称定理化した。

## 定理群 (全称・手証明 + 機械確認)

1. **補題V**: I_d = (2d−1−t)C(n,t−1) + 2Σ_{i=1}^{d−2}C(d−1,i+1)C(n,t−1−i)
   − 2d−t+3 (n = N−d+1)。Vandermonde 恒等式による。右辺は n の次数 t−1
   の多項式で首項係数 2d−1−t。
2. **定理UL**: d ≥ 3, t ≤ 2d−1 ⟹ I_d > 0。よって d* ≤ max(2,⌊t/2⌋)、
   t ≤ 5 ⟹ d* = 2、t=6/7 行 (K8091 と合わせ) 完全決定。
   証明は 4 ケース (t=3, t=4, t≥5∧d≥4, t=2d−1 で先頭項消滅)。
3. **定理ED**: W(t,d) < ∞ ⟺ t ≥ 2d。(⟸) は補題V の次数論法
   (首項係数 < 0 で I_d → −∞)。
4. **定理SB**: ⌊L(d)⌋+1 ≤ W_d ≤ d²−3d+6、
   L(d) = d²−(7/2)d+6−5/(2d)。とくに **W_d/d² → 1** (系ASY)。
   下界は δ = 2d·frac(L(d)) の Case A/B 場合分け (B ⟺ d=5 を同定)、
   上界は正規化 T₂+tail+eps の 3 分割 (T₂ ≤ (2/3)M は差多項式
   18d⁴−48d³+50d²+12d+52 の Cauchy 根限界で全 d ≥ 12)。
5. **定理LIM**: lim_{t→∞} W(t,d) = d。t₀(3) = 7 (K8091)、
   d ≥ 4 は t₀(d) = 10d−7 (v ≤ 1/(d−2) が常に成立することを使う
   明示チェーン)。
6. **系TW / 系B**: W(t+1,d) ≤ W(t,d) (K8098 系T + K8093 系W による
   全称系)。よって d ≤ W(t,d) ≤ d²−3d+6 (t ≥ 2d)。
   W は t について非増加の整数階段で、t < 2d で ∞ (ED)、t = 2d で
   W_d ≈ d² (SB)、t → ∞ で d に収束 (LIM)。大域構造確定。

## 予想 (有限証拠のみ)

- **予想SL**: W_d = ⌈(6d²−19d+27)/6⌉ + η_d、
  η_d = 1 ⟺ [d ≡ 3 (mod 6) ∧ d ≥ 15]。d = 3..600 で 598/598 厳密成立
  (W_100 = 9688, W_600 = 358105; 追記で d ≤ 100 → d ≤ 600 に拡大、
  η=1 は 99 点すべて d ≡ 3 mod 6)。機構: 19/6 相殺・d ≡ 3 (mod 6) ⟺ w₀ ∈ ℤ・
  d = 9 → 15 間の剰余符号反転。dF/dw ≈ −1/d² と剰余が同オーダーのため
  2 次精度評価が必要 (未着手)。
- **対角閾値**: t_d(d) = 7,11,14,…,80 (d≤24) に加え X15 で d ≤ 150 まで
  完全決定 (t_d(150)=513、全表は output JSON)。t_d(d) ~ (2e−2)d。
- **予想D3**: t_d(d+1)−t_d(d) ∈ {3,4} (d = 4..150 で 147/147、3 が 82 回・
  4 が 65 回)。倍加3 (2 ステップ差分 6) の発生位置は
  9,18,25,…,144 の 18 点、間隔は {7,9} のみ。全称予想 (証明は次課題)。
  (機構: Σ → (e−2)(d−2))。

## t ≤ 24 行の完全決定

W(t,d) の有限厳密値 (W(8,4)=8, W(9,4)=6, W(10,4)=5, W(10,5)=14,
W(11,4)=4, W(11,5)=9, W(12,4)=4, W(12,5)=7, W(12,6)=22,
W(13,5)=6, W(13,6)=13, W(14,6)=10, W(14,7)=32, W(15,6)=8, W(15,7)=18,
W(16,6)=7, W(16,7)=13, W(16,8)=44、さらに X15 で W(17,8)=24, W(18,9)=57,
W(19,9)=31, W(20,10)=73, W(21,10)=39, W(22,11)=91, W(23,11)=48, W(24,12)=111
等) により、t ≤ 24 の全行で d*(t,w) が全 w について確定した
(例: t=24 行は w=8→7, 9..11→8, 12..18→9, 19..33→10, 34..110→11, w≥111→12)。
W(2d,d)=W_d (d=9..12: 57,73,91,111) は予想SL と回帰一致。

## 検証

verify_wdstar.py (X1-X15, fail-closed) ALL PASS (~4.5 秒)。
W_d 表・W(t,d) 表・t_d 表は output/wdstar_verification.json に同梱。
