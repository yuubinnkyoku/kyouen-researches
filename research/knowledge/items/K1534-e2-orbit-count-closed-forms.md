---
id: K1534
title: "E2 三点集合（外部2点+H内1点）の G0 軌道数の全称決定: 総数は奇標数 q(q+2)・標数2 (3q²+8q−6)/2、類別 n_P（各ペア軌道上の三点軌道数）は L1→3・L0 c=0→q+2（奇）/ (3q+2)/2（標数2）・L0 c≠0→2q+1（奇）/ (3q+2)/2（標数2）。証明は Stab_unord(ペア類代表) の明示族（S=SL(2,q)・U≅(F_q,+)・flip の具体行列）と H=P(W′⊕⟨p0⟩) 上の軌道計算（s=h/β 不変量・flip は s↦−s−1、標数2では s+1）による。総閉形式は類別則の形式的帰結。3独立手法（全三点 BFS・G0 全行列列挙・明示族再構成）で q≤13 全素数冪が照合"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w61, w62, w62b, e2-triple-orbit-counts, e2-closed-forms]
relations:
  - {type: extends, target: K1532, note: "定理P（ペア類⟺(tp,c±類)・各類1軌道・|Stab_unord| 表）と定理T/S（輸送・S≅SL(2,q)）を全面利用。n_P = Stab_unord(代表) の H 上軌道数という帰属（補題0）で予想の類別則を全称証明。"}
  - {type: extends, target: K1533, note: "三点集合の G0 軌道分類シリーズ（nExt=0: K1531・1: K1532・3: K1533）の残る E2 の軌道数を全称決定。E2 の完全分類（各軌道の明示不変量）は依然 open。"}
  - {type: extends, target: K1530, note: "K1530 三点センサスの E2 残族の計数を閉じた。"}
  - {type: extended_by, target: K1535, note: "残課題だった E2 の完全分類（セクター完全不変量と軌道サイズの全一覧・L1 セクターの内在的記述）を K1535 が閉じた。"}
artifacts:
  - {path: research/experiments/w62b-e2-np-universal-proof-20261202/w62b-PROOF.md, role: proof, note: "全称証明: 補題0（帰属の標準全単射）・補題1–3（Stab_unord の明示族 S/U/flip と位数）・補題4–5（H 上軌道計算、s=h/β 不変量、flip は s↦−s−1〔標数2では s+1〕、β=0 セクターの固定点解析）・定理（総数 q(q+2)/(3q²+8q−6)/2）"}
  - {path: research/experiments/w62b-e2-np-universal-proof-20261202/verify64.js, role: verifier, note: "証明の明示族のみで Stab を再構成し、全生成元の交代性+p0 固定+ペア集合固定・生成群位数=K1532 出版 |Stab_unord|・H 軌道数=閉形式を全類（奇 (q−1)/2・標数2 全 c）・q∈{2,3,4,5,7,8,9,11,13} で照合・全 ALL PASS"}
  - {path: research/experiments/w62b-e2-np-universal-proof-20261202/diag63.js, role: verifier, note: "独立手法: G0 全要素を 4×4 行列で列挙し set-stabilizer を直接抽出・H 軌道を計算。|Stab|・swap 有無・n_P・flip の s 作用（s↦−s−1 実測）を確認"}
  - {path: research/experiments/w62b-e2-np-universal-proof-20261202/outputs/verify64_q13.txt, role: output, note: "最大検証: q=13・全13類（L1 6類・L0 c=0・L0 c≠0 6類）で nP=3/15/27 全 PASS"}
  - {path: research/experiments/w62b-e2-np-universal-proof-20261202/outputs/diag63_q8.txt, role: output, note: "G0 258,048 要素全列挙・標数2の flip s↦s+1（=−s−1）実測・L0 の nP=13=(3q+2)/2 直接確認"}
  - {path: research/experiments/w62-e2-census-q11-q13-20261202/w62.js, role: verifier, note: "全 E2 三点 BFS（q≤13・最大 441,451,998 三点）: 総軌道数・類別 nP・Σn_P 恒等式・|G0| 整除性が本定理と一致（有限側の照合）"}
  - {path: research/experiments/w61-e2-triples-census-20261202/w61.js, role: verifier, note: "先行センサス q∈{2,3,4,5,7,8,9}（総数 11,15,37,35,63,125,99）と構造キーの G0 不変量性"}
---

## 命題・範囲

K1531/K1532/K1533 と同一設定（V=F_q⁴、交代形式 B、p0=e3、H=p0^⊥、
G0=Sp(4,q)_{p0}、|G0|=q⁴(q²−1)、外部点 q³ 個は正規化リフト）。
E2 三点集合 = 外部2点 + H内1点（p0 を含む）の無秩序3点集合。全標数・全素数冪 q。

**定理（E2 軌道数）**: E2 三点集合の G0 軌道の総数は

- 奇標数: **N(q) = q(q+2)**
- 標数2: **N(q) = (3q²+8q−6)/2**

かつ外部ペア類 (tp, c±類)（K1532 定理P・各類恰好1ペア軌道）ごとの
三点軌道数 n_P は:

| ペア類 | 奇標数 | 標数2 |
|---|---|---|
| L1 (tp=1, c≠0) | 3 | 3 |
| L0, c=0 | q+2 | (3q+2)/2 |
| L0, c≠0 各類 | 2q+1 | (3q+2)/2 |

総数は類別則の形式的帰結（奇: (q−1)/2·3 + (q−1)/2·(2q+1) + (q+2) = q(q+2)、
標数2: (q−1)·3 + q·(3q+2)/2 = (3q²+8q−6)/2）。

## 証明の骨子（詳細は w62b-PROOF.md）

1. **補題0**: 三点軌道のペア軌道への帰属は標準全単射で
   n_P = #Stab_unord(P)\H。
2. **Stab_unord の明示族**: L1 は S=SL(2,q)（奇）/ S⋊⟨τ_c⟩（標数2、
   τ_c の H 作用は恒等）。L0 は U={s_t}≅(F_q,+)（奇 c≠0 はこれのみ）に
   flip を加えた位数 2q 群。flip の具体行列:
   L0 c=0（全標数）: e0↦−e0, e1↦e1+e0, e2↦−e0−e2+p0。
   標数2 c≠0: e0↦e0, e1↦e1+e0+cp0, e2↦e0+e2+p0。
   L1 標数2: e0↦e0, e1↦e1+cp0, e2↦e2。いずれも交代的（基底6ペアの B 照合）。
3. **H 上軌道計算**: 座標 [α:β:h]、s=h/β（β≠0）。
   S: [M(α,β):h] → 3 軌道（p0 / h=0 の q+1 方向 / 一般 q²−1 点）。
   U: [α+βt:β:h] → q 個の O_s と β=0 の q+1 固定点。
   flip: s↦−s−1（標数2では s+1 と同値）・β=0 は奇標数で
   [1:0:0], p0 の 2 固定点 + (q−1)/2 互換、標数2で全固定。
   これらから n_P の閉形式が従う。

## 根拠と限界

- 証明: w62b-PROOF.md（全称・全標数）。
- 機械検証（3独立手法、いずれも本定理と一致）:
  (1) verify64.js: 証明の明示族のみで Stab を再構成、全類×全 q（≤13 の全素数冪）
  で位数・H 軌道数・生成元の交代性を照合（ALL PASS）。
  (2) diag63.js: G0 全要素行列列挙による set-stabilizer 直接抽出（q≤9）。
  (3) w61/w62.js: 全三点 BFS（q≤13・最大 4.4 億点）。
- 限界: 本項は E2 の**軌道数**を決定する。各軌道のサイズ一覧・完全不変量
  （E2 の完全分類）は K1535（セクター不変量）に引き継いだ。
  有限照合は q≤13（q=16 はメモリ制約で未走、ただし本項は証明あり）。
- w62 の精製（確定）: 標数2 の L0 c=0 は (3q+2)/2 であって q+2 ではない。

## 次段階

1. E2 の完全分類（各軌道の明示不変量とサイズの全一覧）。
   n_P 則により各ペア類内の Stab_unord(P)\H の代表系を決めればよい。
   → **K1535 が完結**。
2. 三点シリーズの総括: nExt∈{0,1,2,3} の軌道数はすべて全称定理化
   （K1531・K1532・K1533・本項）。四点 (n=4) への拡張が次の自然な問い。