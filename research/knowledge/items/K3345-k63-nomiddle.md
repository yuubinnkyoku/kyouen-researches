---
id: K3345
title: "K63-NO-MIDDLE（全称・K3353 XMOD3 の系）: q0=6・M ≡ 1 (mod 3) のクラスでは、A-gap がちょうど 18 のクラス点対の間（A 座標が厳密に中間）にクラス点は存在しない。全クラス点が A ≡ a₀ (mod 18) を満たすため、中間には A-gap 6 or 12 の点が必要だが 6, 12 ≢ 0 (mod 18) で矛盾。x = (A+w0x)/6 は A について単調なので x 中間も不可能。系: close pair（生 A-gap 18）を持つ k=3 クラス（fam1 に限らない）で第3点 w3 が x-中間になる配置（w3mid）は全称で不可能。K3343（旧 K3341）の fam1 センサス観察 w3mid=0（1084/1084 @10⁹・368/368 @10⁸）は全称系に昇格"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- kernel-shape
aliases:
- K63-NO-MIDDLE (proved, universal, corollary of K3353 XMOD3): in any q0=6 class with M = 1 (mod 3), no class point lies strictly between two class points at A-gap exactly 18. Proof: all class points satisfy A = a0 (mod 18) (K3353); a middle point would need A-gap 6 or 12 from an endpoint, but 6, 12 are not 0 (mod 18). Since x = (A+w0x)/6 is strictly monotone in A, x-middle is also impossible. Corollary: in any k=3 class with a close pair (raw A-gap 18), the third point w3 is never the x-middle (config w3mid impossible), fam1 or not. Upgrades K3343's (formerly K3341) census observation w3mid=0 (1084/1084 @1e9, 368/368 @1e8) to a universal corollary. Remaining k=3 configs with a close pair: adj, far, w3w3, cc (cppair/other still open).
relations:
- type: depends_on
  target: K3353
  note: XMOD3（全クラス点 A ≡ a₀ mod 18・全称証明済み）が本系の唯一の入力
- type: related
  target: K3343
  note: fam1 k=3 センサスの w3mid=0 観察（1084/1084 @10⁹）を全称系に昇格。config⟺Dx 全単射の w3mid=0 部分が全称で正当化された（K3343 は旧 K3341・0557z セッションにより K3341 番号衝突解消で改番された fam1 cpairgood 項目）
- type: related
  target: K3339
  note: close pair（A-gap 18）の定義を継承。k=3 で close pair があれば第3点は必ず x-端点側にある
artifacts:
- path: research/experiments/famscan-0535z-20261226/README.md
  role: experiment-report
  note: w3mid=0 の有限観測データ（fam1 k=3 全クラス・両境界）の出典キット。本項目自体は新しい計算成果物なし（純粋演繹）
---

# K63-NO-MIDDLE（K3345）

## 命題（全称・K3353 の系）

q0 = 6・w0x ∈ {1, 5}・M ≡ 1 (mod 3) のクラスのクラス点で
A-gap がちょうど 18 の点対 (P, Q) を取る。このとき

**A 座標が A_P と A_Q の間（開区間）にあるクラス点は存在しない。**
x = (A + w0x)/6 は A について単調なので、**x 中間も存在しない**。

## 証明

1. K3353（XMOD3）: クラスのすべてのクラス点は A ≡ a₀ (mod 18)
   を満たす（a₀ = 18 未満の唯一の奇数で a₀² ≡ M (mod 9)・
   a₀ ≡ kx (mod 3)）。
2. 中間点 R があれば A_R − A_min(P,Q) は 0 より大きく 18 未満の
   6 の倍数（クラス点の A-gap は 6 の倍数・A ≡ a₀ (mod 18) より
   差は 18 の倍数）でなければならないが、(0, 18) に 18 の倍数は
   存在しない。矛盾。∎

## 系

- **close pair（生 A-gap 18）を持つ k=3 クラスで、第3点 w3 が
  x-中間になる配置（w3mid）は全称で不可能**（fam1 に限らない）。
- K3343（旧 K3341）の fam1 k=3 センサスで w3mid = 0（1084/1084 @10⁹・
  368/368 @10⁸）は、この全称系の有限確認となる（観察から系へ
  昇格）。
- close pair つき k=3 の残りの可能配置は adj・far・w3w3・cc の
  4 つ（cppair・other の全称不可能性は未解決）。

## 限界・次課題

- cppair（{pi, qi} = close pair）の全称不可能性は未解決
  （fam1 センサスでは 0/1084）。
- 本系は「間に点がない」ことのみを言う。Dx の値の決定
  （adj ⟺ Dx=3 等）は別問題。

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施（慣例開示）。
