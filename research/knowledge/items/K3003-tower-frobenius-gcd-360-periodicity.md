---
id: K3003
title: "64 体タワーの Frobenius クラス写像の算術構造: 各クラス c (位数 n | 360) で class(g^d) は gcd(d, n) のみに依存し (d=0..720 で確認)、L = lcm(クラス位数) = 360 なので**タワー全体のクラス写像・Frobenius 分割は gcd(d, 360) だけで決まる**。360 の 24 約数 → 24 種のクラス写像; d=1..64 では 19 種で、tower の same-partition groups 11 組はちょうど「gcd(d,360) が同じ d のクラス」(非自明 11 + singleton 8: d=12,15,20,30,36,40,45,60)。恒等写像の d は gcd(d,360)=1 の 17 個 = F128 グループ。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "tower Frobenius class map depends only on gcd(d, 360)"
- "24 divisors of 360 give 24 distinct class maps; d=1..64 gives 19 types = same-partition groups + 8 singletons"
- "identity map iff gcd(d,360)=1 (d=1,7,11,...,61; F128 group)"
relations:
- type: extends
  target: K2977
  note: "64 体タワーの same_partition_groups 11 組 + singleton 8 が gcd(d,360) クラスと完全一致することを説明"
- type: extends
  target: K2964
  note: "F128 グループ (17 体) = gcd(d,360)=1 の d で、Frobenius クラス写像が恒等になるちょうどその集合"
- type: related
  target: K3002
  note: "64 体タワー完成 (d=1..64) を受けた構造解析"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tower_periodicity.py
  role: solver
  note: "gcd(d,n) 依存・gcd(d,360) 依存・24 型・19 型・group 一致・恒等写像 = gcd1 を計算: output/tower_periodicity.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tower_periodicity.json
  role: data
  note: "rows 64 (degree, gcd_360, class_map_id, is_identity_map, n_classes_after_map, class_to_target), gcd_classes, checks (11 個 全 True)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tower_periodicity.log
  role: log
  note: "実行ログ: orders, L=360, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "PERIODIC/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_tower_periodicity.json
  role: verifier
  note: "subagent verifyperiodicity の独立検証: 7 claims 全検証, 64 行一致, W(E6) 再列挙 (51840) で class(g^k) 直接確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_tower_periodicity.py
  role: verifier
  note: "subagent の独立検証スクリプト (W(E6) 再列挙・生 64 geometry の 2304 割当・gcd 算術・group 一致)"
---

## 設定

64 体タワー (d=1..64, q=2^d) では、各フィールドの「Frobenius クラス写像」を
`c ↦ class(g^d)` (g は c の代表元) で定義してきた (全 census で literal g^d と一致を検証済み)。

W(E6) の現れるクラス位数は {1,2,3,4,5,6,8,9,10,12} で、**L = lcm = 360**。
36 の F2 軌道に現れるのは 25 クラスのうち **18 クラス**。

## 結果 (tower_periodicity.py)

1. **クラスごとの gcd(d,n) 依存**: 18 クラスすべてについて、`class(g^d)` は
   `gcd(d, n)` (n=位数) のみに依存する (d=0..720 の剰余類ごとに一定, 矛盾 0)。
2. **gcd(d,360) 依存**: n | 360 なので gcd(d,n) = gcd(gcd(d,360),n)。
   よってクラス写像全体は **gcd(d,360) だけ** で決まる。
   実際 d=1..1000 で sig(d) = sig(gcd(d,360)) が全て成立 (矛盾 0)。
3. **24 型**: 360 の約数は 24 個 (1,2,3,4,5,6,8,9,10,12,15,18,20,24,30,36,40,45,60,
   72,90,120,180,360)。24 約数は **24 個の相異なるクラス写像** を与える。
4. **d=1..64 は 19 型**: 19 = 360 の約数のうち 64 以下 (64 を超える 72,90,120,180,360 を除く 19 個)。
   d=1..64 で sig(a)=sig(b) ⇔ gcd(a,360)=gcd(b,360) が全ペアで成立。
5. **same-partition groups の説明**: tower の 11 組は「gcd(d,360) を共有する d のクラス」
   のうちサイズ ≥2 のものと完全一致。残る 8 個の singleton (d=12,15,20,30,36,40,45,60) は
   gcd が 12,15,20,30,36,40,45,60 の唯一の d。
   クラスサイズ: 17,9,6,5,4,4,3,2,2,2,2,1×8。
6. **恒等写像**: sig(d) が恒等 (class(g^d)=class(g), 18 クラス) になるのは gcd(d,360)=1 の 17 個:
   d = 1,7,11,13,17,19,23,29,31,37,41,43,47,49,53,59,61。これは **F128 グループそのもの**。
7. その他の具体例: gcd=2 クラス d=2,14,22,26,34,38,46,58,62 (9 体 = F4 グループ);
   gcd=3 → d=3,21,33,39,51,57 (F8 group); gcd=4 → d=4,28,44,52 (F16 group);
   gcd=5 → d=5,25,35,55 (F32 group); gcd=6 → d=6,42 (F64 group);
   gcd=8 → d=8,16,32,56,64 (F256 group); gcd=9 → d=9,27,63 (F512 group);
   gcd=10 → d=10,50; gcd=18 → d=18,54; gcd=24 → d=24,48 (F1024 / F262144 / F16777216 グループ)。

## 検証

- ゲート `PERIODIC/*` 2 個 + VERIFYAUT... なし; テスト TowerPeriodicityTests 2 個。
- 独立検証 (subagent verifyperiodicity; verify_tower_periodicity.json): **7 claims 全検証, 不一致なし**。
  - W(E6) を再列挙 (51840, 25 類) し、class(g^k) k=0..11 を構成ルールと照合 (全 25 類, 不一致 0)。
  - 64 体の geometry JSON の rep→class 割当 2304 件すべてが class(g^d) と一致。
  - 算術 (360, 24 約数, 19 型, 11 groups + 8 singleton, 恒等 17 d, gcd=2 グループ等) を独立再計算。
  - 64 行の tower_periodicity.json と checks 11 個も全一致。
  - 注: class_orders は全 25 類から計算され 1 を含む (18 類では 1 を除く)。gcd 依存・24 型・19 型・恒等 d は 25 類でも成立。

## 限界

- 「Frobenius クラス写像 = class(g^d)」というタワーの約束に基づく (census 全 64 体で literal 一致済み)。
- gcd(d,360) 依存は 18 クラス・d≤720/1000 の有限確認 + n|360 の算術による。
- 一般的な W(E6) の全 25 クラスや他の曲面上のクラスへの拡張は未確認。


## 追記 (round 55, K3004)

- d=1..64 に未出現の 5 型 (gcd = 72, 90, 120, 180, 360) を代表 d = 72, 90, 120, 180, 360 の
  base-change census で計算 (K3004)。結果: d=72 → 2 類 (C1:32,C15:4), d=90 → 4 類,
  d=120 → 2 類, d=180 → 2 類 (C1:30,C3:6), d=360 → 1 類 (C1:36; g³⁶⁰=1)。
  **24 型すべてが実現**。


## 追記 (round 56, K3005): 24 型の細分順序 = 360 の約数束

- 24 個の分割 P_d について **P_d refines P_e ⇔ d | e** (576 ペア全数確認)。
- poset は 360 = 2³·3²·5 の約数束に同型: 階数 Ω(d), 階層サイズ 1,3,5,6,5,3,1, 被覆 46 本,
  最細 d=1 (18 ブロック), 最粗 d=360 (1 ブロック)。


## 追記 (round 57, K3006): n27 と Aut も gcd 型の関数

- n27(d) = P_d の C1 ブロックサイズ → gcd(d,360) のみに依存 (24 型で
  0,2,2,5,2,15,11,4,6,24,4,17,9,30,19,26,15,6,28,32,21,34,30,36)。
- |Aut_{F_{2^d}}(66880)| は gcd 型の偶奇: 偶数 18 型 → 25920, 奇数 6 型 → 720 (全 d≥1, K3006)。


## 追記 (round 58, K3007): 合成モノイド

- 24 写像の合成は **map_d ∘ map_e = map_{gcd(de,360)}** (576 ペア全数; 結合則 13824 三つ組)。
  24 元は 360 の約数の乗法モノイドに同型; 恒等 map_1、零 map_360、単元 map_1 のみ、
  べき等元 8 個 {1,5,8,9,40,45,72,360}、map_2,map_3,map_5 (+恒等) で生成。


## 追記 (round 60, K3009): 一般群への視点 — criterion は rationality

- `class(g^d)` が gcd(d,|g|) のみに依存 ⇔ G が rational (gcd(m,|g|)=1 ⇒ g^m ~ g)。
- 小群全数テスト: S_2..S_6, W(B_2..4), W(D_4) は rational; A_3..A_6, D_5, D_7..D_12 は非 rational。
- D_5 = W(I_2(5)) は Weyl 群でも非 rational → W(E6) の gcd 依存性は一般の Weyl 群には自動拡張されない。


## 追記 (round 66, K3015): 直線数も gcd 型のみ

- F_q 有理直線数は L_d(c) = Σ_{ℓ|d} ℓ·c_ℓ(c) で、サイクル長 ℓ|360 より gcd(d,360)
  のみに依存 (67 fields, 2412 rows で全一致)。


## 追記 (round 67, K3016): クラス関数すべてが gcd 型不変量

- target_d(c) が gcd(d,360) のみに依存するので、任意の W(E6) クラス関数 f について
  f(target_d(c)) は gcd 型のみ (trace, order, cycle_type_27, sixers_fixed, ...)。
  trace 分布表 (24 型) と 63 fields の検証は K3016。


## 追記 (round 68, K3017): 対照 — 非 rational W(H4) では gcd 型性が壊れる

- W(E6) の 24 型 = τ(360) は rational 性の帰結。W(H4) では d=1..120 で 18 型 (τ(60)=12 超)、
  d=1 と d=7 (同じ gcd 1) で signature が異なる。


## 追記 (round 75, K3022): trace t = 1 + χ_refl

- trace t (=#X の q 係数) は W(E6) のクラス関数で、character orthogonality により
  1 + 反射表現キャラクタ (既約 6 次) と同定 (Σ|C|t=|W|, Σ|C|t²=2|W|, 反射類 C16 で χ=4)。
