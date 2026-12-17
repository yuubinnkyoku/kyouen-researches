---
id: K2561
title: "最小 witness 表 M*(q0) の完全決定（q0=1..64）: 54+2 分母は M* = minM・8 loophole 分母は出版 witness が大域最小 + loophole valley の carrier 希薄性（中間 carrier 4 件・ncut5min > nfull* の実例 2 件）+ OB'×K2560 走査フィルタ ∏(e+1) ≥ 5 の系"
kind: proposition
status: proved
topics:
- first-appearance
- class-invariant
- number-theory
- circle-lattice-points
- search-pruning
aliases:
- minimal witness M*(q0) = the smallest M with ncut5min(M) = first(q0); complete table q0=1..64: M*(1)=5, M*(2)=10, M*=minM for the 54 non-loophole denominators of q0=3..64, and M* = the published witness for the 8 loophole denominators {9,21,25,41,46,47,53,63} (all eight witnesses are globally minimal)
- carrier sparsity: within [minM, witnessM] only 2-3 F-members have any primitive >=5 class; 4 new intermediate carriers 1723189 (q0=25, ncut5min=101=nfull*), 3806725 (q0=41, 94=nfull*), 6569225 (q0=47, 108 > nfull*=103), 10960325 (q0=53, 122 > nfull*=108)
- ncut5min is not monotone in M and can exceed nfull*: two intermediate carriers have ncut5min strictly above nfull* (a new non-monotonicity pattern distinct from K2554's q0=63)
- scan filter corollary: K2543 OB' (r2 >= 4m for q0 >= 3) x r2(M) = 4*prod(e+1) for M in F (K2560) implies any F-member carrying a primitive >=5 class satisfies prod(e+1) >= 5 for EVERY q0 >= 3 (odd and even alike); the 0315z plan's weaker even-q0 filter prod >= 3 is unnecessary
relations:
- type: depends_on
  target: K2560
  note: witness の族 F 制限（全称定理）が走査の完全性を保証する。q0=9・46 に限っては F 制限なしの全整数走査でも最小性を独立に確定
- type: depends_on
  target: K2544
  note: minq 大域最小（M < minM は原始 >=5 類を持たない）が走査下限を保証し、非 loophole 54 分母の M* = minM を与える
- type: depends_on
  target: K2554
  note: first = ncut* 同一性定理により witness 条件 ncut5min(M) = first が定義される
- type: corroborates
  target: K2543
  note: OB'（r2 >= 4m・D4 orbit >= 4）の走査フィルタ系 ∏(e+1) >= 5（q0 >= 3 すべて）を明示化し、走査ドメイン 1,048,205 F メンバー・遭遇全 160 原始 >=5 類で機械検証（違反 0）
- type: extends
  target: K2559
  note: loophole 8 分母の witness が大域最小であることを確定し、valley の中間 carrier を追加した
- type: corroborates
  target: K2559
  note: dichotomy（minM の原始類の ncut5 最小値 ∈ {first, nfull*}）を 3 vantage（Node window 法・Python combinations 法・出版 brute-force）で 64/64 再確認（INTERMEDIATE 0）
artifacts:
- path: research/experiments/loophole-minwitness-0430z-20261217/outputs/minwitness-table.json
  role: data
  note: 主表（8 走査 + mincheck 64 行 + q0=1,2 + nfull* 再計算 8/8 出版一致 + orbit 検証統計）
- path: research/experiments/loophole-minwitness-0430z-20261217/scripts/minwitness_scan.js
  role: verifier
  note: F 全列挙走査（DFS・Cornacchia・window 法 ncut5・self-test 200・内部 assert 電池）
- path: research/experiments/loophole-minwitness-0430z-20261217/scripts/xcheck_minwitness.py
  role: verifier
  note: 独立第 2 実装（Tonelli-Shanks・combinations 法・sieve+DFS 二重 F 列挙）・361/361 一致
- path: research/experiments/loophole-minwitness-0430z-20261217/scripts/brute_vantage.py
  role: verifier
  note: 出版 class_check.py brute-force による第 3 vantage（landscape 20/20・q0=9,46 全整数走査・102 サンプル）
- path: research/experiments/loophole-minwitness-0430z-20261217/README.md
  role: documentation
  note: 手法・結果・検証電池・own-bug 開示
scope: M* 表は q0=1..64 の有限決定。大域最小性は定理（K2560・K2544・K2543）と隙間のない F 全列挙（1,048,205 メンバー・prodEE 制限なし）に基づく。carrier 希少性・中間 carrier の値は有限計算による確定事実（全称形は主張しない）。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: exhaustive_F_scan_1048205_members_three_vantage_agreement_361_checks_published_bruteforce_20_20_all_integer_scan_q9_q46_sieve_count_8_8_determinism_3x_byte_identical_mutations_4_4_kill_dichotomy_64_64_three_vantages_orbit_lemma_zero_violations_160_classes
---

# 最小 witness 表 M*(q0) の完全決定

## 定義と主結果

**M\*(q0) := min{M : ncut5min(M) = first(q0)}**（first を達成する最小の M。
K2554 同一性定理により first = ncut\* なので、これは「first を達成する
最小の carrier」である）。

| 範囲 | M\* | 根拠 |
|------|-----|------|
| q0=1 | 5 | r₂(5)=8・類 (0,0)・ncut5 = 5 = first(1)・M<5 は r₂ ≤ 4 |
| q0=2 | 10 | 類 (1,1) size 8・ncut5 = 4 = first(2)・M<10 は原始 ≥5 類なし |
| q0=3..64 非 loophole 54 分母 | **minM(q0)** | dichotomy first 側（ncut5min(minM) = first・3 vantage 64/64）+ K2544（M < minM は原始 ≥5 類なし） |
| loophole 8 分母 {9,21,25,41,46,47,53,63} | **出版 witness**（32,045・1,022,125・1,769,377・4,119,025・791,282・7,193,425・11,153,545・51,642,565） | 下記の走査 |

**8 loophole 分母の大域最小性の証明構造**（すべて定理または完全列挙）:
1. witness ∈ F（K2560）。
2. M < minM は原始 ≥5 類を持たない（K2544 minq 大域最小）。
3. F ∩ [minM, witnessM] を昇順に**隙間なく全列挙**（prodEE ∈ {2,3,4}
   も除外せず処理）し、ncut5min = first を満たす最初の M が witness
   と一致した。走査 F メンバー総数 1,048,205（最大は q0=63 の 717,370）。

q0=9 について手計算で候補とされていた
{27,898, 28,250, 28,561, 28,730, 31,117, 31,450} は 6 件すべて
first(9)=34 を達成しない（原始 ≥5 類すら持たない）ことも確定。

**q0=9・46 の特別強化**: この 2 分母は範囲が小さいため F 制限なしの
**全整数 M 走査**（出版 brute-force rep 列挙）でも最小性を確定した
（carrier は F 外も含めて 2 件のみ・witness は 32,045 / 791,282 のみ）。
この 2 分母については K2560 に依存しない独立の最小性証明である。

## loophole valley の carrier 希薄性

区間 [minM, witnessM] で原始 ≥5 類を持つ F メンバー（carrier）は
各 q0 とも 2〜3 個のみ:

| q0 | minM（ncut5min） | 中間 carrier（ncut5min） | witness = M\*（ncut5min） |
|----|------------------|--------------------------|---------------------------|
| 9 | 27,625（35 = nfull\*） | なし | 32,045（34 = first） |
| 21 | 929,305（89 = nfull\*） | なし | 1,022,125（82） |
| 25 | 1,623,449（101） | **1,723,189**（101 = nfull\*） | 1,769,377（89） |
| 41 | 3,788,705（94） | **3,806,725**（94 = nfull\*） | 4,119,025（86） |
| 46 | 772,850（37） | なし | 791,282（36） |
| 47 | 5,784,025（103） | **6,569,225**（**108 > nfull\***） | 7,193,425（95） |
| 53 | 10,414,625（108） | **10,960,325**（**122 > nfull\***） | 11,153,545（107） |
| 63 | 45,351,085（213） | なし | 51,642,565（190） |

観察（有限・全称形は主張しない）:
- **ncut5min は M について単調でなく、nfull\* を上回りうる**
  （q0=47: 6,569,225 の 108 > nfull\* = 103・q0=53: 10,960,325 の
  122 > 108）。K2554 の q0=63（ncut の M 非単調性）とは別型の実例で、
  「minM の類が最もコンパクト」とは限らない。
- q0=25・41 の中間 carrier は ncut5min = nfull\* を与え、valley の
  ランドスケープは nfull\* を平たん部として複数回横切る。
- 中間 carrier の因数分解: 1,723,189 = 13·41·53・61・
  3,806,725 = 5²·13²·17·53・6,569,225 = 5²·13·17·29·41・
  10,960,325 = 5²·17²·37·41（すべて F 内・当然 ∏(e+1) ≥ 5）。
  q0=25 の中間 carrier は minM（17·29·37·89）・witness（17·29·37·97）
  と素因数を共有しない別族である点が共通核ヒューリスティック
  （K2559 アドエンダム）の例外となる。

## OB'×K2560 走査フィルタの系（0315z 次回課題②の決着）

> **系**: q0 ≥ 3 で M ∈ F が原始 ≥5 類を持つなら ∏(e+1) ≥ 5
> （奇数・偶数 q0 とも）。

証明: K2543 OB'（原始類の D₄ 軌道 ≥ 4 ⟹ r₂(M) ≥ 4m ≥ 20）と
r₂(M) = 4·∏(e+1)（M ∈ F・2 の冪は r₂ に寄与しない）を合わせるだけ。∎

0315z が計画した「奇数 q0 で ∏ ≥ 5・偶数 q0 で ∏ ≥ 3」のうち偶数側の
弱いフィルタは不要（OB' は q0 の偶奇を区別しない）。機械検証:
走査 1,048,205 F メンバーのうち ∏(e+1) ∈ {2,3,4} のものは原始 ≥5 類
を 1 つも持たず（違反 0）、遭遇した全 160 原始 ≥5 類でユニット軌道は
自由（{±ρ, ±iρ} の 4 類・同サイズ・すべて原始）・r₂ ≥ 4m ≥ 20・違反 0。

## 検証

3 vantage 完全一致: Node（DFS・Cornacchia・window 法）⇔ Python 独立実装
（Tonelli-Shanks・combinations 法・sieve+DFS 二重 F 列挙）361/361・
出版 class_check.py brute-force（landscape 20/20・q0=9, 46 全整数走査・
102 サンプル違反 0）・F 計数の第 3 方法（bad[] sieve）8/8 一致。
決定性 3 回 byte-identical・変異 4/4 KILL（primitivity 反転・span
off-by-one・5→4 部分集合・w0 符号反転）。dichotomy 64/64・nfull\* 再計算
は 8 loophole 分母すべて出版値一致。

own-bug 1 件（出版前修正・開示）: 初版 Node DFS の訪問下限が
global min(minM) で、q0=9 範囲の偶数メンバー 218 件（M = 2v,
v ∈ [13,813, 16,022]）を取りこぼし。Python vantage の fCount 不一致
（426 vs 644）が即捕捉。結果への影響なし（218 件はすべて非 carrier）。

## エピステミック状態

M\* 表は有限決定（q0=1..64）。大域最小性の根拠は定理 + 完全列挙。
carrier 希少性・中間 carrier・ncut5min > nfull\* は有限事実。
dichotomy は有限事実のまま（全称形は予想・本項の 3 vantage 再確認を
含む 64/64）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし環境の慣例開示）・
PC 到達不可（scheduled task）。

## 次課題

1. **valley の理論化**: 中間 carrier の存在条件（なぜ 4/8 の分母にのみ
   1 個だけ現れるか）・ncut5min > nfull\* となる幾何的条件。
2. **M\* の q0=65..100 拡張**: minM（K2544 表外）の決定が先決
   （FIRSTHIT 走査の 1e8 超え）。
3. **倍加二分法の厳密化**（K2557 次課題2・K2560 次課題2）:
   M→2M で類 ρ mod m（m 奇数）は 2 類 ρ' = (a−b, a+b) と
   ρ'+(m,m) mod 2m に分裂し、**ちょうど 1 つが原始**
   （a,b 同偶 ⟹ ρ' 非原始・ρ'+(m,m) 原始 / a,b 逆偶 ⟹ その逆。
   奇素因数は gcd(a−b, a+b, 2m) に入り得ないため g | 2）。
   この選択された亜類の点が ((1+i)/2) 相似でどのように縮むかが
   ncut5min(2M) < first(m)（6/6 観察）の証明の鍵。

## アドエンダム: 0530z 次課題3の修正（2 類分裂は誤り・K2563）

次課題3の記述「M→2M で類は 2 類に分裂し、ちょうど 1 つが原始」は
**誤りだった**。K2563（奇数側倍加二分法の全称証明）で確定したところに
よると、M が奇数のとき 2M の表現はすべて (1+i)z（両座標奇数・
全単射）で逆偶奇となるため、(1+i)z mod 2m の剰余類は一意に決まり、
**像は常に単一の原始類に落ちる**（2 類への分裂は起きず、亜類の選択は
不要）。gcd の議論（奇素因数は g | 2 に入り得ない）自体は正しい。
縮みは点ごとの相似 D = S(C) または S(C) − (1/2,1/2)
（S(x,y) = ((x−y)/2, (x+y)/2)・45° 回転 1/√2 縮小）で正確に制御され、
スパン等式 ncut5(D) = ndiagMin(C)/2 + 1 が成り立つ。これがすべての
奇数 m ≥ 3 で first(2m) ≤ first(m) − 1 であることの証明の核になった。
詳細は K2563 と kit
`research/experiments/doubling-dichotomy-proof-0530z-20261217/` を参照。