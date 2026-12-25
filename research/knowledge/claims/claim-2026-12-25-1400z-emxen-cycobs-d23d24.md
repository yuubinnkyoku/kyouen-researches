# claim 2026-12-25 1400z: emxen-cycobs-d23d24

- **status: CLOSED**
- session: 2026-12-25 1400z fastlane（同一実行内第6キット）
- kit: research/experiments/emxen-cycobs-d23d24-1400z-20261225/
- K item: K3267-emxen-cycobs-d23d24（新規）・K3266-emxen-cycobs-d21d22（更新）

## claim

K3266 の open_questions「残る未掃引: dim 23 の 7 ケースと dim 24 の
(13,13)」を部分解決し、gcd>1 積符号の非 cyclic 掃引を
**dim ≤ 24 で 49/51 ケース**に拡張する（**dim 24 の掃引が完結**）
定理パッケージ emxen-cycobs-d23d24 を出版する。

主要な結果:

1. **SWEEP-D23-LIGHT（computed・有限完全）**: dim 23 の軽い 5 ケース
   （(4,22)・(5,20)・(8,18)・(10,15)・(10,16)）の**全 39 候補
   （制限なし）**の重量分布（Gray-code 全語列挙・2^23 語/候補）が
   W_C とすべて不一致 → **5 ケースすべて非 cyclic**。
   各ケースで W_C は語列挙 × 閉形式の二重計算一致・候補数は
   指数列挙 × 母関数係数の二重一致・全候補 A_2 = 0（A2-LEM）。
2. **D24-1313（computed・有限完全・W 列挙不要）**: dim 24 の
   gcd>1 ケースは (13,13) のみ（coverage 列挙で機械検証）。
   N=169 は奇数で mult=1、x^169+1 = (x+1)·Φ_13·Φ_169（次数 1, 12,
   156・すべて既約・Φ_169 は ord_169(2)=156 により 156 次既約）で
   **deg g = 145 が因子次数構成から作れない → 候補 0 →
   (13,13) は候補不在（DIM-OBS）により非 cyclic**。
   W_C 全語列挙（2^24 語）は不要。
3. **COVERAGE**: 3 ≤ m ≤ n・gcd > 1・dim ≤ 24 はちょうど 51 ケース
   （36 + 7 + 7 + 1）。dim 23 は 5 掃引 + 2 繰越・dim 24 は 1 掃引完了。
4. **境界の有限陈述（更新）**: gcd > 1 ∧ (dim ≤ 22 ∨ dim = 24) で
   「cyclic ⟺ min(m,n) = 2」。**dim 24 の gcd>1 掃引が完結**。
5. **HEAVY-DEFER（記録）**: 残る (6,20)（176 候補）・(12,14)
   （393 候補）は全候補 A_2 = 0（A2-LEM 検証済み）だが W 比較が
   重く次回レーンに繰越。候補数は二重路で記録。
6. **FAC**: 14 N（新規 5: 88, 150, 160, 168, 169 + K3266 hex 照合 9）
   の derive-from-scratch 因子分解。K3266 JSON の factors_hex 表と
   9 N 全一致。
7. **K3266-CANDS（独立アンカー）**: K3266 の 7 ケースの候補数が
   7/7 再現。

**探索の副産物（手計算の訂正）**: (13,13) は当初「候補 1 =
(x+1)·Φ_13 で A2-LEM 即排除」と手計算したが、mult の見落とし
（N=169 奇数で mult=1・j1 ≤ 1）による誤りで、正しくは**候補 0**
（deg 145 は到達不能）。結論は同じ非 cyclic だが根拠は A2-LEM ではなく
DIM-OBS。検証器は到達可能次数集合の列挙で機械検証する。

検証: 単一ファイル検証器 scripts/emxen_cycobs_d23d24_verify.py
（stdlib のみ・決定的・約 81 秒・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）が **6 checks ALL PASS**:
fac_verify・coverage_check・d24_1313・sweep_d23_light・heavy_defer・
k3266_cands_recheck。

## 反映

- kit 4 ファイル（README・scripts/emxen_cycobs_d23d24_verify.py・
  outputs/emxen_cycobs_d23d24_verify.json・
  outputs/emxen_cycobs_d23d24_verify.log）。
- K3267 item（新規）: SWEEP-D23-LIGHT・D24-1313・COVERAGE・境界・
  HEAVY-DEFER・手計算の訂正の記録。
- K3266 item（更新）: open_questions を更新（dim 23 の 5/7 と
  dim 24 の (13,13) を解決扱い・残り (6,20)・(12,14)）・
  K3267 への related 追加。
- log: research/log/log-2026-12-25-emxen-cycobs-d23d24-1400z.md。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明**のまま
  （49/51 ケースは計算証拠・K3267 open_questions に記録）。
- K3267 は出版前に search_commits で空き確認（total_count = 0）。
