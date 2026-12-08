# 2026-12-08 dimcirc round28 — cap プロファイル完全分類定理 (K1869)

## 経緯

- round27 [K1868 命題 4] が b=7 m=10..17 + (2,6,10) の cap セルで
  「feasible 行プロファイルはちょうど 2 つ (gen-reachable + full-cover)」
  を機械全列挙で観測。round28 (本セッション) が b=8 m=11..13 の cap
  セルで同じ 2 プロファイル構造を観測 (profile_scan_r28.json)。
- 2 つの独立した b 値で同じ構造が出たことから全称命題を予想し、
  代数的に証明した（実験 → 予想 → 全称証明 → 独立検証のフルサイクル）。

## 定理の内容

線形 cap T = 3b+m−2 (m ≥ b+2) における必要条件 feasible プロファイル
(n3,n2,n1,n0) は、(b,m) によらず:

- m ≤ 3b: ちょうど 2 つ — gen (m−b−2, 3b−m+2, 0, 0) (Sum2 U−1) と
  full-cover (m−b−1, 3b−m, 1, 0) (Sum2 U ちょうど・1 点行ちょうど 1 つ)
- m = 3b+1: gen のみ ((2b−1, 1, 0, 0))
- m = 3b+2: gen のみ = all-3s ((2b, 0, 0, 0))・この点で線形分支と
  6b 分支が一致 (3b+m−2 = 6b)
- m ≥ 3b+3: 0 個（線形値は Sum2 予算で到達不能 → cap は 6b 分支へ）

証明は 3 行の不等式操作: n0 ≥ 0 と n1 ≥ 0 の組み合わせで
n3 ≥ m−b−2、n0 ≥ 0 と Sum2 予算で n3 ≤ m−b−1 に狭窄し、各 n3 値で
n2 が両側から一意に挟まる。K item (K1869) に全文。

## 独立検証

- verify_cap_profile_thm.py: 定理予測 vs 早期打ち切りなし quadruple
  loop 全列挙を b=1..12 × m=b+2..3b+4 の 192 セルで比較。
  **mismatches=0・PASS** (verify_cap_profile_thm.json)。
- 既存データとの整合: b=7 (round27 profile_scan27.json)・b=8
  (profile_scan_r28.json)・b=10 m=13 の gen (1,19,0,0) は round29
  pre-reg の記録と一致。r30 の (2,7,17) T=36 ターゲットには
  gen (8,6,0,0)・full-cover (9,4,1,0) を予測。

## 意義

1. 全 cap セルの witness 探索が「cold (gen) + full-cover warm」の
   2 プロファイル被覆で必要条件空間を漏れなくカバーできることの
   全称根拠（b=7/b=8 で実証済みの戦略の一般正当化）。
2. full-cover witness の構造制約（1 点行ちょうど 1 つ・空行なし・
   Sum2 全使い切り）が (b,m) に依らず従う。
3. K1755 の分岐境界 m = 3b+2 が Sum2 予算のみから独立に導出される
   （分岐構造の説明）。

## エピステミック整理

必要条件空間の分類であり witness の存在には言及しない。K1759/K1848
（証明済み）を前提とする。SA 陰性・witness 探索は本定理の外。


## 追記 (14:5xZ): cap−1 プロファイル完全分類 (K1870)

同じ手法を T = cap−1 = 3b+m−3 に適用。n3 ∈ {m−b−3, .., m−b} の
4 値に狭窄し、各値で n2 が一意（n3 = m−b−1 のみ 2 値）に確定:
ちょうど 5 プロファイル P1..P5（Sum2 使用 U−3, U−2, U−1, U, U）。
full-cover は P4（空行 1 つ）と P5（1 点行 3 つ）の 2 形態。一般域 b+3 ≤ m ≤ 3b−3 で 5 個・
端点で脱落 (m = b+2: 4・m = 3b−2, 3b−1: 4・m = 3b: 3・
m = 3b+1: 2・m = 3b+2, 3b+3: 1・m ≥ 3b+4: 0)。
verify_capm1_profile_thm.py が b=1..12 × m=b+2..3b+4 の 192 セルで
mismatches=0 PASS。(2,8,13) T=34・(2,8,12) T=33・b=7 m=14..17 中間
[round27] の既存列挙と完全一致。K1870 として出版。


## 訂正 (15:1xZ)

初版の追記で P4 の Sum2 を U−1 と誤記していた。正しくは
P4 = (m−b−1, 3b−m, 0, 1) の Sum2 = 2m−3 = U で **P4 も full-cover**
（空行 1 つ・1 点行なし）。profile_scan_r28.json の full-cover 2 種
と整合。K1870 item に訂正履歴を追記して修正版を出版。
