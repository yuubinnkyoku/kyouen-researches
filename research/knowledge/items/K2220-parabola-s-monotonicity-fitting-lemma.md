---
id: K2220
title: "放物線零和盤の単調性の精密化: フィッティング補題「T ⊆ board(n) が盤 N ≥ n で安全かつ飽和なら盤 n でも飽和」は無条件に成立（初等証明・機械検証）、しかし制限 T ∩ board(n) は飽和を保存せず（既知証人 20/20 で破壊・3〜22点未被覆）・盤端はみ出し証人（s1d・s1j・貪欲2件が実在）を経由する推移は無効 — K2200 §4 の「s(33)=10 確定なら単調性により s(34..39)=10 も確定」には論理的ギャップがあり、s(n) 値の塊の確定には各盤のはみ出し証人の直接排除が必要"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-s40-witness-chain-0100z-20261213/
topics: [geometry, maximal-safe, verification, parabola]
aliases:
- fitting lemma for saturated safe sets on nested parabola boards
- restriction of a saturated set need not be saturated (20/20 machine instances)
- sticky-out witnesses block the monotonic collapse s(33)=10 => s(34..39)=10
relations:
- type: refines
  target: K2200
  note: "K2200 §4・2254z ログの「単調性（大きい盤面の極大安全集合は小さい盤面でも極大）により s(33)=10 確定なら s(34..39)=10 も確定」を精密化: フィッティング版は成立するが、無条件版は成立せず、当該の推移には盤 34..39 の 9 点はみ出し証人の排除が別途必要"
- type: related
  target: K2191
  note: "s(n) の块構造（s=9 ブロック n=25.. 等）の確定方法論に影響: 探索完走による下界確定は fitting を満たす証人にのみ自動的に波及する"
artifacts:
- path: research/experiments/parabola-s40-witness-chain-0100z-20261213/scripts/monotonic_check.mjs
  role: verifier
  note: "フィッティング補題の有限検証（既知証人全件の fitting 盤走査）・制限破壊の実測・はみ出し証人の検出"
- path: research/experiments/parabola-s40-witness-chain-0100z-20261213/output/monotonic_check.txt
  role: data
  note: "検証出力（fitting OK=63/63・制限破壊 20/20・はみ出し 4/20（0100z 証人 W40/W41/W42 含む））"
- path: research/experiments/parabola-s40-witness-chain-0100z-thirdparty-xcheck-0150z-20261213/scripts/indep_xcheck_0150z.py
  role: verifier
  note: "0150z 長期レーンの独立検証器（純 Python・整数 Bareiss・出版キットとコード共有なし）: M軸で (a) 63/63 (b) 20/20（各証人の未被覆点数が出版 monotonic_check.txt と全件一致）(c) 4/20 を独立再現"
scope: "放物線零和盤 board(n) = [−n,n] ∩ ℤ 上の飽和（極大）安全集合の入れ子盤間挙動。フィッティング補題は全称命題（証明付き・機械検証は補助）。制限非保存とはみ出し証人の実在は機械実証（有限）。ギャップ分析は K2200 §4 の論証の妥当性解析であり、s(34..39) の値そのものの主張ではない"
evidence: "命題1（フィッティング補題）の証明: exterior_n = board(n) \\ T は exterior_N = board(N) \\ T の部分集合（T ⊆ board(n) ⊆ board(N)）。p ∈ exterior_n のとき盤 N での飽和性から sum(τ) = −p なる 3 点組 τ ⊆ T が存在し、τ ⊆ T ⊆ board(n) なので盤 n でも同じ 3 点組が p をブロックする。安全性は T のみに依存。∎ 命題2（制限非保存）: 端の要素 x（|x| = maxAbs(T)）を含むブロック三つ組は T ∩ board(maxAbs−1) には存在しない。既知証人 20 件（2254z 出版 15 + 貪欲 2 + 0100z W40/W41/W42）のすべてで T ∩ board(maxAbs−1) が飽和でなくなる（3〜22 点未被覆・monotonic_check.txt）。はみ出し証人: maxAbs(T) = maxSat(T) となる証人は s1d（34 を使用）・s1j（34 を使用）・貪欲 2 件（±32 を使用）の 4/20 で実在（10 点サイズ）。ギャップ: 盤 n+1 の 9 点証人が ±(n+1) を含む場合、それは盤 n の証人ではなく（board(n) に収まらない）、s(n) のいかなる結果もそれを排除しない。s(33)=10 は盤 33 に収まる 9 点証人の不在のみを意味する"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: proved
  classification: [maximal-safe, monotonicity]
  coverage: フィッティング補題は全 n ≤ N・全 T ⊆ board(n)。機械実証は既知証人 20 件
  conditions: 標準の飽和・安全定義（K2200 と同一）
  verification: [mathematical-proof, machine-check]
  certificate: 補題の初等証明（本文）+ monotonic_check.mjs による既知証人全件の有限検証
  independent_check: 検証は Node 実装（core.mjs・K2200 出版 Python 検証器と意味論一致・cross-check 済み）。0150z 長期レーンの独立 Python 検証器（indep_xcheck_0150z.py・コード共有なし）で (a)(b)(c) 全軸を独立再現（未被覆点数は 20 証人全件で出版値と一致）
  note: "上界（証人の存在）への影響はない: K2200 の 10 点証人連鎖の主張はすべて無条件の構成的主張のままである"
---

# K2220: 放物線零和盤 s(n) の単調性の精密化

## 1. 命題1: フィッティング補題（無条件・証明付き）

**T ⊆ board(n)、n ≤ N とし、T が盤 N で安全かつ飽和なら、T は盤 n でも飽和である。**

証明: exterior_n = board(n) \ T ⊆ board(N) \ T = exterior_N（T ⊆ board(n) に注意）。
p ∈ exterior_n を任意に取る。盤 N での飽和性により sum(τ) = −p なる
3 点組 τ ⊆ T が存在する。τ ⊆ T ⊆ board(n) なので、同一の 3 点組が盤 n
でも p をブロックする。安全性は T 単独の性質。∎

機械検証: 既知証人（2254z 出版 15 件・貪欲 2 件・0100z W40/W41/W42）の
各々について fitting 盤 n ∈ [maxAbs(T), maxSat(T)] の全域で covers(T, n)
が成立（63 事例・0 違反・monotonic_check.txt）。

## 2. 命題2: 制限は飽和を保存しない（機械実証）

T の端の要素（|x| = maxAbs(T)）を削った制限 T' = T ∩ board(maxAbs(T)−1)
は一般に飽和でない。既知証人 **20/20 すべて**で飽和が破壊され、
3〜22 点が未被覆になる（monotonic_check.txt）。破壊の機構: 端の要素 x を
含むブロック三つ組（各証人で最大 C(9,2)=36 個）が制限では失われる。

## 3. はみ出し証人の実在

maxAbs(T) = maxSat(T)、すなわち**飽和盤の端 ±maxSat を要素として使用する**
証人が実在する: s1d = {−20,−12,−8,−4,−1,0,1,6,30,34} と s1j =
{−17,−12,−8,−7,−6,−4,0,3,6,34}（ともに盤 34 の 10 点証人・34 を使用）・
貪欲証人 2 件（±32 を使用）の **4/20**。10 点サイズでは盤端はみ出しは
珍しくない。

## 4. K2200 §4 の推移のギャップ

K2200 §4・2254z ログ記載の「単調性（大きい盤面の極大安全集合は小さい
盤面でも極大）により s(33)=10 確定なら s(34..39)=10 も確定」について:

- フィッティング補題が与えるのは: **盤 n+1 の 9 点証人が board(n) に
  収まる場合に限り**、それは盤 n の 9 点証人でもある（したがって
  s(n)=10 と矛盾する）。
- 盤 n+1 の 9 点証人が ±(n+1) を使用する場合（§3 と同型のはみ出し）、
  それは board(n) の集合でなく、s(n) の結果から排除されない。
  制限（§2）は飽和を保存しないので、制限経由の議論も立たない。
- **したがって上記の推移はそのままでは無効**であり、s(34..39)=10 の
  確定には (a) 各盤 34..39 の 9 点証人（はみ出し込み）の直接探索
  （0050z レーンの n=34 k=9 がまさにこれ）または (b) はみ出し 9 点証人
  を排除する追加の議論が必要。

影響範囲: 上界（証人の存在）への影響は一切ない。K2200 の
s(34)..s(39) ≤ 10・0100z の s(40)..s(42) ≤ 10 はすべて無条件の構成的
主張である。影響するのは**下界の波及**（s(n)=10 を s(n+1)..へ拡張する
方向）の自動性のみ。

## 5. 限界

- 補題は初等だが s(n) 表の「ブロック確定」の記述に必須の基礎となる。
- §2・§3 は有限実証（既知証人）であり、一般則としての「制限は常に
  飽和を破壊する」は主張しない（破壊されない例が存在する可能性は
  排除していない）。
- 9 点のはみ出し証人が盤 34..39 に存在するかは未解決（k=9 完全探索の
  領域・0050z/2312z/2254z レーン運用中）。

## 6. 第三者検証（0150z 長期レーン・2026-12-13）

0150z 長期レーンが本項の機械検証を独立実装（純 Python・整数 Bareiss・
出版キットとコード共有なし・キット
`parabola-s40-witness-chain-0100z-thirdparty-xcheck-0150z-20261213/`）で
再現した:

- (a) フィッティング下方飽和: **63/63 事例・0 違反**（出版カウントと一致）。
- (b) 制限破壊: **20/20**・各証人の未被覆点数（3〜22）が出版
  monotonic_check.txt と**全件一致**。
- (c) はみ出し証人: **4/20 = s1d, s1j, greedy32_17f0, greedy32_alias**
  （出版と一致）。
- 併せて maxSat 再導出（出版 15 証人 pub 値全件一致・貪欲 2 件は 32）と
  monotonic_check.mjs 再実行（内容 byte-identical）も確認。

