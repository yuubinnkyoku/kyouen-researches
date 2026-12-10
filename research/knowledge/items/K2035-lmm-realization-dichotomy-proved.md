---
id: K2035
title: "実現二分法 (Theorem B): z-class (g,z) が実現される ⟺ live ∧ principal — gap 不等式と D₂ の mod-4 証明を含む"
kind: proposition
status: proved
topics: [geometry, number-theory]
aliases: [lmm-realization-dichotomy, theorem-b]
relations:
  - {type: supports, target: K2030, note: live (非DEAD ∧ j2≠t ∧ ロック適合) の定義を組み込み、実現判定を完全決定}
  - {type: supports, target: K2028, note: D2 (j2=t ⟹ 非実現) を mod-4 議論で独立に再証明}
  - {type: related, target: K1975, note: 類レベル判定から軌道レベル実現への読み替えは系T5 の軌道↔類対応による}
  - {type: related, target: K2012, note: trichotomy (系I) の実現側の根拠}
  - {type: related, target: K2022, note: census 類型 (系L/M/N) が実現類のカテゴリと一致することの理論的背景}
artifacts:
  - {path: research/experiments/e12-lmm-realization-20261210/scripts/e12_lmm_realization.js, role: verifier, note: Theorem B 機械 (S7a 較正・S7b/S7c 全分岐判定)。2 実行 byte-identical, E12_TOTAL_BAD=0}
  - {path: research/experiments/e12-lmm-realization-20261210/README.md, role: proof-note, note: 証明スキーム・gap 場合分析・簡約停止性}
date: 2026-12-10
---

# 実現二分法 (Theorem B)

## 設定

分岐 (sign,p,q)、C=p∓q、P=pq、aL、cL、N′=aL·cL、Δ′=aL·pq (非平方)。
クラス (g,z): g²|N′、M=|N′|/g²、N=N′/g² (符号付)、z²≡Δ′ (mod M)。
実現点は (E): aL·w²−pq·r²=cL を満たす整数点、X=aL·w、g=gcd(X,r)、
z≡X₁r₁⁻¹ (mod M) (X₁=X/g, r₁=r/g)。

**live** (K2030): 非 DEAD ∧ j₂≠t ∧ heavy コアロック適合。
**principal**: G_z=[N,−2z,(z²−Δ′)/N] (disc 4Δ′) が [1,0,−Δ′] に
SL₂(ℤ) で proper 同値 (⟺ G_z の簡約形が disc 4Δ′ の principal cycle 上にある)。

## 定理 (Theorem B)

**クラス (g,z) が整数点で実現される ⟺ live ∧ principal。**

### 証明 (⟸): principal ∧ live ⟹ 実現

1. principal ⟺ α²−Δ′γ²=N を満たす原始解 (α,γ) で αγ⁻¹≡z (mod M) のものが
   存在する (disc 4Δ′ の形式の proper 同値類と N の原始表現の古典対応。
   z が表現の「向き」の根を記録する。機械は W=V_j·X の第 1 列から
   (α,γ) を構成し、方程式・gcd・合同を検証)。
2. 点 (w,r)=(gα/aL, gγ) を取る。g²N/aL=cL より (E) を満たし、
   gcd(X,r)=g・z-class も (g,z) に一致する。残る条件は積分性 aL|gα。
3. 原始解は α≡zγ (mod M) を満たすので v_p(α)≥min(v_p(z),v_p(M)) (∀p|M)。
   よって **gap 不等式** v_p(aL) ≤ v_p(g)+min(v_p(z),v_p(M)) (∀p|aL) が
   aL|gα の十分条件。live ⟹ gap は素数ごとの場合分析 (u3 j≥1: 2≤j+1、
   core lock: z≡0 (mod p^A) で A≤A、core2 light: A=1 は両 j 合格、
   u2/uo は v_p(aL)=0) で証明され、機械は 12,972 live クラス全件で違反 0。∎

### 証明 (⟹): 実現 ⟹ live ∧ principal

live 側は e11 の DEAD/DEAD2/コアロック補題 (K2030)。
principal 側: 実現点から (α,γ)=(X/g,r/g) は原始解で αγ⁻¹≡z (mod M)、
古典対応により G_z ~ principal。機械は合成 6,480 ペアで
brute 実現 z 1,889/1,889 が全て principal (偽陰性 0) を確認。∎

## 系と補題

**系 (D₂ の mod-4 新証明)**: j₂=t クラスは N≡2 (mod 4) かつ Δ′≡1 (mod 4)。
α²−Δ′γ²≡2 (mod 4) は α,γ の偶奇如何でも解を持たないので原始解なし、
ゆえに ¬principal (⟹ 非実現、K2028 と同値)。機械: 57 分岐の全 j₂=t クラスで
principal 判定 0。

**補題 (gap の位置づけ)**: gap 不等式は aL|gα の必要条件を与えるので
¬gap ⟹ 非実現 (死亡証明書として一部の DEAD3 クラスで機能) が、
逆は成り立たない: ¬lockOK ∧ gapOK ∧ ¬principal のクラスが
pos(554,109) に 63 個存在する。したがって DEAD/DEAD3 の根拠は
ロック補題 (K2030) にあり gap ではない。

**系 (Pell 可解だがゲーム障害)**: DEAD-principal 580 類・
nolock-principal 89 類 (57 分岐計) は principal (=Pell 方程式可解) だが
live でないため非実現。逆に unrealized-live 11,912 類は live だが
Pell 不可解。実現には live ∧ principal の両方が必要で、どちらか
片方だけでは不十分。

## エピステミック状態

- 定理の両方向の証明は上記のとおり (古典対応は Gauss/Zagier/Buell の
  標準的な形式類理論に基づく)。機械は較正 (S7a 両方向) と
  全 57 分岐 36,920 クラスの判定・536 件の構成検証・317 点の点検証で支持。
- 11×11 空盤の勝敗は本項では消費されない (UNKNOWN 維持)。
