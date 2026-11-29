---
id: K1432
title: "NC_6(q) 閉形式 (全素数冪): 円錐非包含6-cap数 = q²(q³−1)C(q+1,5)(q²−9q+21)(q²−5q+10)/[6(q²+q+1)] − [N_0C(q+1,6)+N_1C(q,6)+N_2C(q−1,6)] (q=4:48・q=5:0・q=7:263,424・q=8:2,878,848・q=9:20,030,976・新規 q=11:436,993,920・q=13:4,937,028,096・q=16:89,130,961,920)"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- 組成: K1430 Theorem 1 (#PG 6-arcs) + K1430 Lemma C (#AG 6-caps) + K1429 char-free N_0/N_1/N_2 + 新補題L1
- 補題L1 [PROVEN]: 6-capを含む円錐は非退化かつ一意 (退化2次曲線は直線対/二重直線で3点共線を強制; 相異なる既約2次曲線の交点≤4 (Bézout引用) で一意性)
- conic型6-cap = N_0C(q+1,6)+N_1C(q,6)+N_2C(q−1,6) (∞直線と0/1/2点で交わる円錐のAG部分はq+1/q/q−1点)
- NC_6(q) = #AG6(q) − conic型(q)・較正5点 (q=4,5,7,8,9) が既出版全数値と零逸脱で一致
- 新規bookkeeping: NC_6(11)=436,993,920・NC_6(13)=4,937,028,096・NC_6(16)=89,130,961,920・NC_6(25)=33,547,800,000,000 (閉形式評価・q≥11は直接全数検証でない)
- 整除性sweep: q=4..64全素数冪25個で#AG6の整数性・非負性PASS
relations:
- type: depends_on
  target: K1430
  note: Theorem 1 (#PG 6-arcs閉形式) と Lemma C (#AG 6-caps比) を組成に使用。PG(2,7) 1,094,856・AG(2,7) 460,992 を本キットのDFSで独立再導出。
- type: depends_on
  target: K1429
  note: char-free N_i (円錐の∞直線交点数別個数) を組成に使用。q=4..9 の N_i を2次形式力ず列挙で独立再計算し一致。
- type: verifies
  target: K1427
  note: NC_6(7)=263,424 を AG DFS + 円錐力ず列挙の完全独立経路で再導出。
- type: verifies
  target: K1423
  note: q=5 の全6-cap 1,000個がconic型 (NC_6(5)=0) を閉形式が再現。
- type: closes
  target: K1429
  note: K1429完了log resume (b)「NC_6(q)閉形式」を閉鎖。
artifacts:
- path: research/experiments/ag2q-nc6-closed-form-20261129/PROOF.md
  role: proof
  note: 組成証明・補題L1・較正・独立検証・偏差ゼロ・開発バグ2件の開示
- path: research/experiments/ag2q-nc6-closed-form-20261129/out/nc6_closed_form.json
  role: data
  note: 較正5点・新規4値・整除性sweep (3 checks)
- path: research/experiments/ag2q-nc6-closed-form-20261129/out/verify_nc6_independent.json
  role: data
  note: 円錐力ず全列挙 q=4..9・AG(2,7) DFS・PG(2,7) DFS・NC_6(7)再導出 (5 checks)
- path: research/experiments/ag2q-nc6-closed-form-20261129/MANIFEST.json
  role: data
  note: 9ファイルsha256ピン・fetch-back byte-exact
scope: 閉形式の全称性はK1430 Theorem 1/Lemma C の量化範囲 (全素数冪、直接機械検査は q=5/7/8/9) と K1429 N_i (char-free・直接検査 q=4..16) に従う。補題L1は全称 (Bézoutは標準定理の引用)。本キットの独立再導入は q≤9 の有限検査。q≥11の値は閉形式評価。
evidence: 主実装3 checks・独立検証器5 checks ALL PASS (別GF実装・係数ハッシング力ず円錐列挙・forbidden-mask DFS)。較正5点が全出版値と零逸脱。2回実行byte-identical。kit fetch-back 9/9 byte-exact・宣言 (609d58ea) からの偏差ゼロ。
---

# NC_6(q) 閉形式

## 主張

全素数冪 q≥4:
NC_6(q) = q²(q³−1)·C(q+1,5)·(q²−9q+21)·(q²−5q+10) / [6(q²+q+1)] − [q³(q−1)²/2·C(q+1,6) + q²(q²−1)·C(q,6) + q³(q²−1)/2·C(q−1,6)]

(q=4:48・q=5:0・q=7:263,424・q=8:2,878,848・q=9:20,030,976。)

## 証明

#AG6 = #PG6·(q²−5q+10)/(q²+q+1) (K1430 Lemma C) と #PG6閉形式 (K1430 Theorem 1)。
conic型 = Σ_i N_i·C(q+1−i,6) (K1429 N_i・円錐のAG部分は q+1−i 点)。
補題L1: 6-capを含む円錐は非退化かつ一意 → conic型は円錐ごとのC(k,6)総和として
過不足なく数えられる。NC_6 = #AG6 − conic型。∎

## 限界

- q≥11 の値は閉形式評価であり直接全数検証ではない。
- NC_t(q) (t≠6) への拡張 (t≤5は常にconic包含・t=7は各点のconic一意性が崩れる) は未着手。

## ステータス

K1429 resume (b)・K1430 completion resume (b) を閉鎖。宣言偏差ゼロ・開発バグ2件開示。
標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict不消費。
