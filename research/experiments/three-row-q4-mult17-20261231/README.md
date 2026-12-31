# three-row q=4: mult=17 初出 1.36e21、Pell 帰結、mult=19 不在 ≤1e23（2026-12-31 0330z fast lane）

前レーン（K8270、1e13 全数探索）で「初出不明の最小 mult」だった 17 の初出を
構成的検証付きで確定し、あわせて全偶数パターンに対する Pell 帰結を定理として
確立、mult=19 の不在を 1e23 まで拡大した。search6@1e13 の split 素数上限
ギャップも閉包した（K8272）。

## 主結果

1. **mult=17 の初出: s\* = 1364235543532185324760**（≈1.36e21、構成的検証済み）。
   - s\*²+8 = 2³·3²·17¹⁶·531206624399055429569
     （q = 531206624399055429569 は素数、q ≡ 1 mod 8、MR 14 底で決定的範囲内）。
   - D = (16+1)(1+1) = 34、S = 0（f=16 が奇数指数側）→ mult = (34−0)/2 = 17。
   - パターン {1,16}。17 個の正準解 (a1,a2) がすべて互いに相異なり、
     正準方程式 a2(s−a2) = 2a1(s−a1)+2 を BigInt で直接検証（G4 ゲート:
     combos=34=D、hits=17=mult、selfConj=0=S、境界 a1≥0, 1≤a2<s/2）。
   - **s\* 未満の不在は完全**: (i) {1,16}/{33}/{34} の超集合（p^16, p^33,
     p^34 | s²+8、split p ≤ (s\*²+8)^{1/16} = 437 ≤ 750）を 1e23 まで
     完全列挙し mult フィルタで 17 は s\* が最小、(ii) {4,6} は Pell 帰結
     （下記）により s ≤ 1.21e46 で不在。
2. **mult=17 span は 1e23 以下に 125 個**、すべて構成的検証済み（0.1 秒）。
   すべて {1,16} パターン（17^16 進数列 s ≡ ±r mod 17^16 由来）。
   2 番目以降: 1896064312137494863467, 1899508654164520878051, ...
   （全 125 個の因数分解付きリストは output/bigint116_cands_1e23.json）。
3. **Pell 帰結（定理・初等証明）**: split 指数がすべて偶数のパターン
   {f₁,…,f_r}（S=1 側）をもつ span は、s²+8 = 2^a·m² と書け、
   a ∈ {0,1,2} は s ≥ 3 で不可能（(m−s)(m+s)=8、(m−x)(m+x)=2、
   s²≡2 mod 4 の各不可能性）、a = 3 のみ。このとき s = 2x、
   x² − 2W² = −2（W = m）で、解は Pell 家族
   x_k + W_k√2 = √2(3+2√2)^k（k ≥ 1、s_k = 2x_k）に限る。
   したがって当該パターンの span は「W_k の split 部分の指数の多重集合が
  ちょうど {f₁/2,…,f_r/2}」である Pell メンバーでのみ現れる。
   - k = 1..60（s_60 = 12122640838758863184926859150285827064813674400
     ≈ 1.21e46）までの W_k を完全因数分解した結果:
     split 部分が {2,3}（mult=17 の {4,6}）の k は 0 個、
     {1,6}（mult=19 の {2,12}）も 0 個。
     → **{4,6} パターンの mult=17 span と {2,12} パターンの mult=19 span は
     s ≤ 1.21e46 に存在しない**（超集合ではなく全称不在、列挙は 60 項のみ）。
   - Pell メンバーが k ≤ 60 で実現する mult 値 (D−1)/2:
     0 (k=1, s=8), 1, 4, 13 (k=10, s=63977712 = K8270 の mult=13 初出と同一),
     22 (k=34), 40 (k=18), 121, 364, 1093, 9841（span 性は mult=13 のみ
     K8270 で構造検証済み。他は候補値として記録）。
4. **mult=19 は s ≤ 1e23 に不在**（4 パターン {1,18}/{37}/{38}/{2,12} を
   網羅: 初めの 3 つは p^18/p^37/p^38 超集合列挙 15 候補・全棄却、
   {2,12} は Pell 帰結で ≤1.21e46 不在）。1e13 から 10 桁拡大。
5. **search6@1e13 の split 素数上限ギャップ閉包（K8272）**: 出版済み
   search6@1e13 は split p ≤ 1e4 のみ列挙していたが、1e13 での完全性には
   p ≤ (1e26+8)^{1/6} = 21544 が必要。区間 (1e4, 21544] の 299 個の
   split 素数について Hensel 根を p^6 までリフトし候補を列挙した結果
   **0 件**（期待値 ~0、各素数の候補期待 ~2e13/p^6）。→「51 強制 mult の
   1e13 不在」等の既出版の主張は厳密に復元される。1e12 実行（p 上限
   ちょうど 1e4）と search11@1e15 には影響なし。

## 手法

- パターン分解: mult=17 ⟺ (D,S) ∈ {(34,0),(35,1)} ⟺ {33},{1,16},{34},{4,6}。
  mult=19 ⟺ (38,0),(39,1) ⟺ {37},{1,18},{38},{2,12}。
- ラダー（Number 両精度 s ≤ 2^53）: mult17_targeted.js が {4,6} を CRT
  (p^6, q^4) 進数列、{1,16}/{33}/{34} を p^16 等進数列で列挙し mult フィルタ。
  1e13/1e14/1e15/9e15 の各水準で独立の walk-path 検証（verify46/verify116）
  と集合完全一致（miss=0 両方向）。9e15 で mult=17 は 0（raw46=738、
  inertPass=151、ニアミスは mult=35/70/140 = {1,4,6}/{3,4,6} 構造）。
- BigInt 拡張（bigint116.js）: s > 2^53 を BigInt で扱い、p^e 進数列
  （e ∈ 16,33,34、後の一般化で任意指数リスト）を列挙。小素数との剰余は
  hi/lo 分割（s = hi·10¹² + lo）で Number 演算、試割は D_partial = Π(f+1)
  の増分追跡付きで D > 2·target+1 または inert 奇数指数で即時棄却
  （棄却は不在主張に対して健全: D は単調増加、inert 奇数は mult=0）。
  残余因子 ≤ (Smax²+8)/17^16 ≤ 2.1e26 を rho+MR で完全因数分解（積検証・
  残留類検証込み）。1e23 で 4110 候補、125 件が mult=17。
- 構成的検証（combo_verify_big.js）: 既刊 combo_verify.js（K8269
  combo_windows 系譜）の BigInt s 対応版。要素演算は元のまま BigInt、
  factorS(s) の Number 制限のみ、因数分解を外部から与える形に変更。
  ゲートは kit G4 と同一: combos=D、hits=mult、selfConj=S、
  正準方程式・境界・相異なり性。セルフテストは既刊 9 span を再現
  （915 → (58,126),(72,161),(128,369) が出版値と一致）。

## 検証ゲート（すべて PASS）

- G1 `bigint116.js validate`: 9e15/1e15/1e14/1e13 で raw=0 を再現
  （Number ラダー + verify116 と一致）。
- G2 `pell46.js crossval`: Pell メンバー ≤ 9e15 とラダー raw46 の両方向
  一致（この水準では重なり空: raw46 に平方余因子候補 0、Pell 側の
  資格メンバー 0。帰結自体は本文の初等証明による）。
- G3 `combo_verify_big.js selftest`: 9 既刊 span 完全再現。
- G4 `combo_verify_big.js verify bigint116_cands_1e23.json 17`:
  125 候補すべて構成的検証 PASS（combos=34, hits=17, selfConj=0、
  正準方程式・境界・distinct 全チェック）。
- G5 winner 独立再検証: 積検証、17^16 = 48661191875666868481、
  q ≡ 1 mod 8、q の MR（14 底、決定的範囲 < 3.317e24 内）、
  正準方程式の直接代入 3 件。
- ラウンドトリップ: 全候補で p^e | s²+8 を BigInt 再検証
  （全ランド roundtripBad = 0）。

## ファイル

- `scripts/first_occurrence.js` — K8270 kit から verbatim（分類器・Hensel・
  multFromFac の正本）
- `scripts/mult17_targeted.js` — Number-s ラダー（run/verify46/verify116/
  compare/roundtrip）
- `scripts/pell46.js` — Pell 帰結の実装（check k=1..60 / crossval）
- `scripts/bigint116.js` — BigInt-s 超集合列挙（exponents と target mult を
  パラメータ化; validate モード付き）
- `scripts/combo_verify_big.js` — 構成的検証の BigInt s 版（selftest/verify）
- `scripts/gap_closure.js` — K8272 ギャップ閉包
- `output/ladder_9e15.json` — 9e15 ラダー全結果（水準サマリ + 候補因数分解）
- `output/pell46_report.json` — k=1..60 の W_k split 部分全記録
- `output/bigint116_cands_1e23.json` — 125 件の mult=17 span（因数分解付き）
- `output/winners125_constructive.txt` — 125 件構成的検証ログ + s\* の 17 解
- `output/mult19_scan_1e23.txt` — mult=19 4 パターン走査ログ
- `output/pell46_crossval.txt` — G2 ログ
- `output/gap_closure.txt` — K8272 ログ

再現: `node scripts/bigint116.js validate`、
`node scripts/bigint116.js run 100000000000000000000000 0 999999999 16,33,34 17`
（≈2 分）、`node scripts/pell46.js check 60`（≈3 分）、
`node scripts/combo_verify_big.js selftest`、
`node scripts/combo_verify_big.js verify output/bigint116_cands_1e23.json 17`、
`node scripts/gap_closure.js`。

## 宣言との対応（2026-12-31-0330z-fast-lane-mult17-search14-declaration.md）

- (a) search6@1e13 カバレッジギャップ erratum+閉包: 完了（K8272）。
- (b) mult=17 の 1e14 全数探索: superseded。ターゲット方式 + BigInt 拡張で
  初出そのものを 1.36e21 に確定（1e14 不在の問いは解消）。汎用 search14
  （p^6 全数 1e14）は chunk 0-3（17 進行、s ≤ 4.05e13、spans ~87k/chunk）
  まで実施済みで残り 37 chunk は未実行。他の K_min=6 mult（35, 49, 52, 70,
  73, 87, 94, 98 等）の 1e14 ステータスは次回実行候補。
- (c) 1e15 ストレッチ: superseded（9e15 ラダー + 1e23 BigInt で置換）。

## 規約開示

- K 番号は仮番号（K8272–K8275、統合時に再採番）。
- verdicts 不消費、11×11 空盤 UNKNOWN 不変、WIN/LOSS 判定は chain-owner 専権。
- check.py / build.py は未実行（実行環境がユーザー PC に到達不能のため、
  AGENTS.md の開示規約に従い明記）。
- 素数判定: MR 12–14 底。決定的範囲 < 3.317e24（s\* の q を含む初出付近の
  全 cofactor は範囲内）。1e23 に近い hit の一部 cofactor（≤2.1e26）は
  確率的 MR（1 試行あたり誤り < 4^−12、全 125 件で < 3e-5）。
- Number 両精度: s ≤ 2^53 の経路のみ厳密、超える s はすべて BigInt 経路。
- Pell メンバーの mult 値 22/40/121/364/1093/9841 は因数分解レベルの候補値
  （span 性は未検証、mult=13 のみ K8270 で構造検証済みの同一 s）。
