---
id: K1556
title: "N₅^PSL(q) の全称閉形式と k=5 分裂トリコトミー（定理W: q≡1 mod 8 で全軌道分裂・q≡5 mod 8 で非分裂ちょうど 1（C4/F20 型）・q≡3 mod 4 で非分裂 (q−3)/4（C2/S3/D5 型全体））"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, k5-subsets, finite-geometry]
aliases: [w83, k5-psl-trichotomy, n5-psl-closed-form]
relations:
  - type: extends
    target: K1545
    note: "k=5 安定化群 6 型分類・型別分裂則（定理B）・型別軌道数閉形式（定理E）の集計を完結させ、G_split(5,q) を q mod 8 だけのトリコトミーに簡約した。K1545 の型表が PSL 側計数までそのまま使えることの確定。"
  - type: depends_on
    target: K1543
    note: "定理1（PGL 軌道は Stab ⊆ PSL のときちょうど 2 個の PSL 軌道に分裂）が分裂数と軌道数を結ぶ根拠"
  - type: related
    target: K1542
    note: "N₅^PSL の Burnside divisor-sum 閉形式と本項の q mod 8 だけの簡約形との独立全称恒等性。levelA で全素数冪 9700 体（q ≤ 100000・奇 9684 体）を BigInt で機械照合（不一致 0）"
  - type: related
    target: K1555
    note: "k=7 版との構造対照。「全安定化群が PSL に入る」剰余条件は k=5 では q ≡ 1 mod 8、k=7 では q ≡ 1 mod 4。差は k=5 に位数 4 元（C4/F20）が現れることで、閾値 = 2·(出現する最大偶数位数) の機構。奇数 k の一般則は k=9（位数 8 元）で未確定"
artifacts:
  - path: research/experiments/w83-k5-psl-trichotomy-20261203/proof.md
    role: proof
    note: "定理W・系1（N₅^PSL = 2N₅^PGL − [q≡5 mod 8] − [q≡3 mod 4](q−3)/4）・系2（q≡1 mod 8 ⟺ 全 Stab ⊆ PSL）の全称証明。K1543 定理1 + K1545 定理A/B/E のみから導出し有限計算に依存しない"
  - path: research/experiments/w83-k5-psl-trichotomy-20261203/README.md
    role: summary
  - path: research/experiments/w83-k5-psl-trichotomy-20261203/w83.js
    role: verifier
    note: "levelA（全称恒等式 BigInt）/ census（全数軌道センサス・直接 PSL-BFS）/ witness（構成的型付き検査）/ debug の 4 モード。GF(p^n) 実装・PSL 生成元 ⟨x↦x+1, x↦g²x, x↦−1/x⟩ 修正済み"
  - path: research/experiments/w83-k5-psl-trichotomy-20261203/outputs/w83_levelA.txt
    role: data
    note: "9700 体 PASS + 値表"
  - path: research/experiments/w83-k5-psl-trichotomy-20261203/outputs/w83_census.json
    role: data
    note: "17 体の全軌道・型・分裂記録"
  - path: research/experiments/w83-k5-psl-trichotomy-20261203/outputs/w83_witness.log
    role: data
    note: "19 体 68 検査ログ"
  - path: research/log/2026-12-03-w83-k5-psl-trichotomy.md
    role: log
scope: "全素数冪 q（q 偶は PSL = PGL、q 奇は 5 ≤ q−2 を含む全範囲）。PSL(2,q) の P¹(F_q) 上の 5 点部分集合への作用の軌道数と PGL 軌道の分裂"
evidence: "全称証明（proof.md）+ levelA 恒等式 9700 体（q ≤ 100000・奇 9684 体・BigInt・不一致 0）+ census 17 体全数（C(q+1,5) 全 subset の PGL/PSL 直接 BFS・逐軌道 stab スキャン・三方式一致 17/17）+ witness 68 検査（53 ≤ q ≤ 128・68/68）"
---

# N₅^PSL(q) と k=5 分裂トリコトミー（定理W）

## 命題（proved、全素数冪 q）

G = PGL(2,q)、H = PSL(2,q) の P¹(F_q) への作用に対し、G_split(5,q)
（PGL 軌道のうち H で 2 分裂するものの数）は:

- **char 2**: G_split = 0（H = G）。
- **q ≡ 1 (mod 8)**: G_split = N₅^PGL(q)。**全 PGL 軌道が分裂**。
- **q ≡ 5 (mod 8)**: G_split = N₅^PGL(q) − 1。非分裂軌道は**ちょうど 1 本**で、
  char q ≠ 5 なら C4 型、char q = 5 なら F20 型
  （4|q−1 ゆえ C4/F20 のいずれかが必ず出現し、char 5 では 4+1 pentad
  {0}∪x·μ₄ が F₅ 加法直線として F20 軌道に吸収される）。
- **q ≡ 3 (mod 4)**: G_split = N₅^PGL(q) − (q−3)/4。
  非分裂軌道は C2/S3/D5 型の全体（ちょうど (q−3)/4 本）で T1 は全て分裂。

**系1（N₅^PSL の簡約閉形式）**: q 奇に対し
N₅^PSL(q) = 2·N₅^PGL(q) − [q≡5 mod 8] − [q≡3 mod 4]·(q−3)/4。
K1542 の Burnside divisor-sum と同じ値を q mod 8 だけの式で与える。

**系2（構造則）**: q ≡ 1 (mod 8) ⟺ 任意の 5 点部分集合 S に対して
Stab_PGL(S) ⊆ PSL(2,q)。

## 証明の骨子

K1543 定理1（分裂 ⟺ Stab ⊆ PSL）と K1545 定理A/B（6 型・T1 常分裂・
C2/S3/D5 ⟺ q≡1 mod 4・C4/F20 ⟺ q≡1 mod 8）より

  G_split = T1 + e₄(C2+S3+D5) + e₈(C4+F20),  e₄ = [q≡1 mod 4], e₈ = [q≡1 mod 8]

K1545 定理E の C2 に S3+D5 を足すと S3/D5 の項が打ち消し
C2+S3+D5 = (q−3)/4 − [char5]/2 − C4/2。これと
C4+F20 = [4|q−1]（char≠5 の C4 と char5 の F20 が排他に 4|q−1 を埋める）
だけで 3 分岐が閉じる（proof.md に全称証明・有限計算に依存しない）。

## 数値（抜粋、census・levelA と一致）

N₅^PGL → N₅^PSL: 5: 1→1, 7: 1→1, 9: 2→4, 11: 2→2, 13: 3→5
（w69 出版値と一致）, 17: 4→8, 19: 5→6, 23: 6→7, 25: 8→16, 27: 8→10,
29: 10→19, 31: 11→15, 37: 15→29, 41: 18→36, 49: 25→50, 53: 28→55,
73: 51→102, 81: 62→124, 121: 133→266, 125: 141→281, 127: 145→259,
625: 3308→6616。q ≡ 1 mod 8 では常に倍。

## 検証（3 レベル・全 PASS）

- **levelA**: q ≤ 100000 全素数冪 9700 体（奇 9684 体）で
  G_burnside（K1541/K1542 閉形式差）=== G_trichotomy（定理W）===
  G_typesum（K1545 定理E 集計）。積分性・非負性・型総和 = N₅^PGL・
  補対称性 N₅ = N_{q−4} も同時検査。不一致 0・481ms。
- **census**: 奇素数冪 5 ≤ q ≤ 49 の 17 体、C(q+1,5) 全 subset の
  PGL 軌道 BFS + 逐軌道全要素 stab スキャン + **PSL 軌道の直接 BFS による
  分裂判定**（stab⊆PSL 判定と sizePSL = |PSL|/|stab∩PSL| の双方）+
  定理B per-orbit 則 + 型別数 vs 定理E。17/17。w72 の 119 軌道表
  （q ≤ 31）と完全一致し、q ≥ 37 でも直接 PSL-BFS 検証を追加した点が強化。
- **witness**: 53 ≤ q ≤ 128 の 19 体 68 検査。T1/C2/C4
  （q=125 で F20 吸収を stab=20 として直接確認）/S3/D5split/
  D5nonsplit（fp0 位数 5 元の自由軌道・stab=D5 ちょうど 10）/F20。
  68/68。

## 限界・今後

- 全称性は構造論証明による。9700 体の levelA は有限検証。
- 奇数 k の一般則（閾値 = 2·(k 点集合に現れる最大偶数位数)）は
  k=9 で位数 8 元（8+1 パターン）の有無が未確定のため未証明。
- k=6 型別^PSL（w76-80 の型表への L1–L3 適用）が次候補。
