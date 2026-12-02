---
id: K1554
title: "PGL(2,q) の 7 点部分集合安定化群の完全分類と軌道数閉形式（k=7）"
date: 2026-12-02
status: proved
type: theorem
verify: "B1 全数 census 14/14 + B2 witness 20/20 + A 要素列挙 40/40 + A extended 全素数幂 q<=100000 (9696体) 0 fail・cross-check 40/40"
depends: ["K1553", "K1440s系 k=5/k=6 シリーズ（w72・w73-80）"]
---

# K1554: PGL(2,q) の k=7 安定化群分類

G = PGL(2,q)、P¹(F_q)（N = q+1 点）上の自然作用、7 点部分集合 S の安定化群 Stab_G(S) と軌道数 N₇(q) の全称決定。w72（k=5）・w73-80（k=6）シリーズの k=7 版。

## 定理（全称・proved）

**型分類**: Stab(S) の同型型は T1, C2, C3（3|q−1）, C6（6|q−1∧char≠7）, S3（char 3 のみ、unipotent 型）, D5（5|q−1）, D14（7|q²−1）, F42 = AGL(1,7) 型（char 7）に限る。C4, C8, V4, A4, S4, F20, PSL(2,7), D12 は不可（補題1の位数・パターン制約: Stab の元の位数は {1,2,3,5,6,7}、S 上パターンは 2+2+2+1 / 3+3+1 / 5+2 / 6+1 / 7 のみ）。S3（char≠3）不可は split σ の fp 2点と τ の交換の構造的矛盾。char 7 では位数 7 元は unipotent のみで Sylow-7 一意性より各 F42 集合の位数 7 元はちょうど 6 個。

**軌道数閉形式**:
- N_D14 = [7|q²−1 ∧ char≠7]（常にちょうど 1 軌道; split/nonsplit 両方、q=41 nonsplit witness）
- N_D5 = [5|q−1]（1 軌道）
- N_C6 = [6|q−1] − [char 7]（char 7 では 6+1 集合が全て F42 に吸収、q=49 witness stab=42 で厳密確認）
- N_C3 = [3|q−1]·(q−4−3[6|q−1])/6
- N_S3 = [char 3]·(q−3)/6（q=9:1, 27:4, 81:13）
- N_F42 = [char 7]（1 軌道; q=7 で stab=42 厳密確認）
- N_C2 = 奇 q: 2C((q−1)/2,3)/(q−1) − ([6|q−1]−[char7])/3 − [5|q−1] − [7|q²−1,≠7] − [char3](q−3)/6 − [char7]/3; char 2: 2C(q/2,3)/q − [5|q−1] − [7|q²−1]
- N_T1 = N₇ − Σ

q=13 は N_T1 = 0（全 7-subset が非自明安定化群を持つ）。N₇ 自身は寄与共役類が位数 {2,3,5,6,7} の類に限る共役類 Burnside で計算可能（補題1と独立に整合）。

## 検証

4 レベル: (B1) q=7..32 14体の C(N,7) 全数 BFS census + Burnside ナップサック + stabilizer 全件型判定 14/14; (B2) q=37..81 各型 witness 20/20（stabilizer 全要素走査）; (A) q=7..128 40素数幂要素列挙 40/40; (A extended) 全素数幂 q≤100000（9696体）共役類公式 0 fail・A との cross-check 40/40 MATCH。三重独立実装（BFS/要素列挙/共役類公式）。

##出版物

`research/experiments/w81-k7-stabilizer-classification-20261202/`（README.md, proof.md, census.js, type.js, levelA.js, levelA2.py, witness.js, outputs/）。log: `research/log/2026-12-02-w81-k7-stabilizer-classification.md`。

## 次候補

k=8 への拡張（位数 4/8/9 候補の増加で補題1が複雑化、AGL(1,7) 的部分群の境界）、L1-L3 論法（w80）の k=7 PSL 側への再利用、N^PSL 版 k=7。

