---
id: K3006
title: "gcd(d,360) 型ごとの不変量表と Aut の全 d への拡張: **27 直線軌道数 n27(d) = C1 ブロックのサイズ** は gcd 型のみに依存し (24 型で 0,2,2,5,2,15,11,4,6,24,4,17,9,30,19,26,15,6,28,32,21,34,30,36); **|Aut_{F_{2^d}}(66880)| = 25920 (d 偶数) / 720 (d 奇数) が全 d≥1 で成立** (K3000 の証明は d の大きさに依らない)。よって Aut も gcd 型の偶奇で決まり、24 型のうち **18 型 (gcd 偶数) → 25920, 6 型 (gcd = 1,3,5,9,15,45) → 720**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "gcd(d,360) type invariant table: n_blocks, C1 block size (n27), |Aut_F(66880)|"
- "n27(d) depends only on gcd(d,360); n27 = size of the C1 block"
- "|Aut_F(66880)| = 25920 for even d, 720 for odd d, for all d>=1 (18 even-gcd and 6 odd-gcd types)"
relations:
- type: extends
  target: K3000
  note: "Aut 伝播の証明 (F4 ⊆ F_{2^d} ⇒ 25920; 奇数 d は F4-rationality ⇒ 720) は d≤64 に依らない → 全 d≥1 に拡張し gcd 型の偶奇で分類"
- type: extends
  target: K3003
  note: "n27(d) = C1 ブロックサイズ も gcd(d,360) のみに依存 (partition の関数)"
- type: related
  target: K3005
  note: "24 型の block 数と細分束の上に、n27 と Aut の不変量を追加"
- type: related
  target: K3004
  note: "d=72,90,120,180,360 の n27 (32,21,34,30,36) は表の gcd 型と一致; この 5 体は d 偶数なので |Aut|=25920"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gcd_invariants_table.py
  role: solver
  note: "24 gcd 型ごとに n_blocks, n27 (C1 ブロックサイズ), aut (25920/720) を計算; tower/refinement/missing との整合チェック: output/gcd_invariants_table.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_invariants_table.json
  role: data
  note: "rows 24 (gcd_type, n_blocks, n27_C1_block_size, aut_66880, even), checks 9 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_invariants_table.log
  role: log
  note: "実行ログ: 24 型の (g, blocks, n27, aut), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GCDINV/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_gcd_invariants_table.json
  role: verifier
  note: "subagent verifyinvariants3 の独立検証: 36 チェック全通過, verdict agree (整合性検証; W(E6) 再列挙は既存 verify_tower_periodicity の raw 表と照合)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_gcd_invariants_table.py
  role: verifier
  note: "subagent の独立検証スクリプト (class map の再構成, 24 行・n27・aut・Aut 証明前提の整合)"
---

## 設定

K3003: Frobenius 分割 P_d (36 の F2 軌道を行き先 W(E6) クラスで分割) は gcd(d,360) のみに依存。
K3005: 24 型の細分順序は 360 の約数束。

ここでは更に、**n27(d)** (27 直線がすべて F_{2^d} 有理な F2 軌道の数) と
**|Aut_{F_{2^d}}(66880)|** を 24 型ごとに整理する。

- n27(d) = P_d の **C1 ブロックのサイズ** → gcd 型のみに依存。
- Aut: K3000 の証明は d の大きさに依らない:
  - d 偶数: F4 ⊆ F_{2^d} → Aut_F4 ⊆ Aut_F ⊆ Aut_geom → **25920**。
  - d 奇数: Aut_geom の全元は F4 係数, F4 ∩ F_{2^d} = F2 → Aut_F = Aut_geom ∩ PGL4(F2) = Aut_F2 → **720**。
  - 2 | gcd(d,360) ⇔ 2 | d なので、Aut は gcd 型の偶奇で決まる。

## 結果 (gcd_invariants_table.py)

24 型 (gcd g) ごとの [n_blocks, n27, aut]:

| g | blocks | n27 | aut | | g | blocks | n27 | aut |
|---|---|---|---|---|---|---|---|---|
| 1 | 18 | 0 | 720 | | 24 | 3 | 30 | 25920 |
| 2 | 10 | 2 | 25920 | | 30 | 5 | 19 | 25920 |
| 3 | 12 | 2 | 720 | | 36 | 3 | 26 | 25920 |
| 4 | 7 | 5 | 25920 | | 40 | 5 | 15 | 25920 |
| 5 | 17 | 2 | 720 | | 45 | 9 | 6 | 720 |
| 6 | 6 | 15 | 25920 | | 60 | 3 | 28 | 25920 |
| 8 | 6 | 11 | 25920 | | 72 | 2 | 32 | 25920 |
| 9 | 11 | 4 | 720 | | 90 | 4 | 21 | 25920 |
| 10 | 9 | 6 | 25920 | | 120 | 2 | 34 | 25920 |
| 12 | 4 | 24 | 25920 | | 180 | 2 | 30 | 25920 |
| 15 | 10 | 4 | 720 | | 360 | 1 | 36 | 25920 |
| 18 | 5 | 17 | 25920 | | 20 | 6 | 9 | 25920 |

- **18 型 (gcd 偶数) → |Aut|=25920**; **6 型 (gcd = 1,3,5,9,15,45) → 720**。
- n27 列: 0,2,2,5,2,15,11,4,6,24,4,17,9,30,19,26,15,6,28,32,21,34,30,36。
- 整合: n27 は 64 体タワーの `n_27_line_orbits` 全 64 行と一致; K3004 の 5 体
  (32,21,34,30,36) とも一致; Aut は実測アンカー d=1..6 (720,25920,720,25920,720,25920)
  および tower_summary の aut 欄と一致; d と gcd(d,360) の偶奇は d=1..1000 で一致。
- 系: **d=72,90,120,180,360 (K3004, すべて d 偶数) の 66880 の |Aut| も 25920**。

## 検証

- ゲート `GCDINV/*` 2 個、テスト GcdInvariantsTests 2 個; checks 9 個 all True。
- 独立検証: 1 回目 verifyinvariants は PI_AI_ERROR で失敗、2 回目 verifyinvariants2 は出力なしで停止、
  3 回目 verifyinvariants3 (軽量な整合性検証) が **36 チェック全通過, verdict agree**。
  内容: 24 型の n_blocks 再構成一致, n27 が 64 行 + 5 missing と一致, aut の偶奇分類・
  odd list [1,3,5,9,15,45]・anchors d=1..6・tower aut 欄一致, parity 一致, および
  Aut 証明の前提 (|Aut_geom|=25920, Aut_geom ⊆ PGL4(F4), F2 有理元 720, 奇数 d で F4∩F_{2^d}=F2) を確認。
  注: この検証は W(E6) 再列挙ではなく既存 raw-power 表との突合 (K3003 の verifier が再列挙済み)。

## 限界

- Aut は F2 類 66880 のみ (他 35 類は未計算)。
- n27 はタワーの Frobenius 分割の C1 ブロックサイズとしての定義 (27 直線がすべて F_q 有理)。
- 全 d≥1 の Aut 主張は K3000 の証明の d 非依存性による (追加の計算なし)。


## 追記 (round 66, K3015): 直線数も gcd 型不変量

- F_q 有理直線数 L_d(c) = Σ_{ℓ|d} ℓ·c_ℓ(c) = c₁(target_d(c)) も gcd(d,360) のみに依存
  (ℓ|360 だから ℓ|d ⇔ ℓ|gcd(d,360))。
- 67 fields・2412 rows で全一致 (不一致 0)。24 型の直線数ヒストグラムは K3015。
  ヒストグラムの「27」の数は本項目の n27 と全 24 型で一致。
