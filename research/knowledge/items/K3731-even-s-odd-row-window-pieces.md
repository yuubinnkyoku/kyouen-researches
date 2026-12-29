---
id: K3731
title: "even-s T_s 奇数行の窓ピース 3 点 (経験法則、K3729 窓 atlas の境界条件): (1) PURE 列は m≡s+1(4) の奇数行でのみ偶数 j ∈ [(s−m+1)/2, (s+m−5)/2] ちょうどに現れ、開口列 j* は K3729 の collapse 帯境界 j₀(m)=(s+1−m)/2 と一致 (s=4..14 core + 16,18 純ホールドアウト、44 行 BAD=0、s≡0(4) では死亡指数で右端が切り詰め)。(2) s≡2(4) では奇数行 m∈[3,s+1] は j≤30 で一度も死なず大 j で FIT@f σ=(m+j)%2 に安定、f=(s−m+3)/2 (m≡1(4)) / (s−m+1)/2 (m≡3(4)) (4,656 セル BAD=0、m=s+1 は f=0)。(3) s≡0(4) では jm=⌊(s+m)/2⌋−[m≡1(4)] で死亡、死亡尾は PURE((m+j)%2) (20/20)"
kind: empirical-law
status: holdout-verified
topics: [grundy, residual-games]
aliases: [even-s odd-row PURE window, window opens at collapse boundary, odd-row FIT floor, odd-row death index s=0 mod 4]
relations:
- type: extends
  target: K3729
  note: "collapse 帯 (j < j₀) の外側の窓 (j ≥ j₀) の境界条件 3 点。PURE 窓の開口列が帯境界 j₀ と一致することは帯と窓の接続構造"
- type: related
  target: K3728
  note: "窓内の A 子 (偶数行) の値は K3728 で既知。奇数行窓の合同 R 帰納の部品"
- type: depends_on
  target: K3716
  note: "j=0 列の S_s 閉形式 (証明済み) を検証アンカーとして使用 (5,508 セル BAD=0)"
- type: depends_on
  target: K3717
  note: "m=1 行の A_{s+1} 閉形式 (証明済み) を検証アンカーとして使用 (15,048 セル BAD=0)"
- type: related
  target: K3719
  note: "(3) の死亡指数は K3719 j_max の奇数行部分の正しい一般形 (K3730 corrigendum 後の置換候補、ライン座標は T 座標の j−1)"
artifacts:
- path: research/experiments/cm7-k3719corr-0015z-20261229/check_pure_windows.py
  role: verifier
  note: PURE 窓統一公式の全行検証 (44 行 BAD=0、s=4..18、j≤30、z≤s+50)
- path: research/experiments/cm7-k3719corr-0015z-20261229/output/check_pure_windows.txt
  role: log
  note: 検証ログ
- path: research/experiments/cm7-k3719corr-0015z-20261229/check_odd_fit.py
  role: verifier
  note: 奇数行フロア FIT 形式の検証 (4,656 セル BAD=0、s=6,10,14,18、j∈{26,28,30})
- path: research/experiments/cm7-k3719corr-0015z-20261229/output/check_odd_fit.txt
  role: log
  note: 検証ログ
- path: research/experiments/cm7-k3719corr-0015z-20261229/verify_evenTs.py
  role: verifier
  note: 偶数行完全法則 (K3728 と同一、独立再現 86,348 セル BAD=0) + S/A アンカー + 奇数行構造 (フロア 24/24・PURE 窓 24/24・死亡指数 20/20)
- path: research/experiments/cm7-k3719corr-0015z-20261229/output/verify_evenTs.txt
  role: log
  note: 検証ログ (ALL PASS)
- path: research/experiments/cm7-k3719corr-0015z-20261229/probe_evenTs.py
  role: data
  note: 行マップ・行等価プローブ (s=4..10)
- path: research/experiments/cm7-k3719corr-0015z-20261229/probe2.py
  role: data
  note: 頭マップ・lastalive・PURE 分類プローブ (s=6..14)
- path: research/experiments/cm7-k3719corr-0015z-20261229/probe3.py
  role: data
  note: 列値パターンプローブ (s=14、ECHO/FIT 形式の判別に使用)
- path: research/experiments/cm7-k3719corr-0015z-20261229/NOTES.md
  role: notes
  note: §4 窓ピース詳細・§3 K3728 との同一性確認
date: 2026-12-29
---

# even-s T_s 奇数行の窓ピース (PURE 窓・フロア・死亡指数)

T_s(m,j,z) := H(m+2j+z−s, (m,1^j), z)、s 偶 ≥ 4、奇数 m ∈ [3, s+1]、
R = m+2j+z−s ≥ 1。K3729 は奇数行が j < j₀(m) = (s+1−m)/2 で証明済み
oracle 行 A_{s+1} に collapse すること (sharp) を確立した。本項はその
外側の窓 (j ≥ j₀) の境界条件 3 点を閉形式で与える。

## 法則

1. **PURE 窓 (統一、両 mod 4 クラス)**: PURE 列を持つ奇数行は
   m ≡ s+1 (mod 4) の行のみ。その PURE 列は**偶数 j ∈ [j*, J*] =
   [(s−m+1)/2, (s+m−5)/2]** (生存範囲との交差) ちょうど。
   **開口列 j* = j₀(m)** — PURE 窓は K3729 の collapse 帯境界列で
   開口する。m ≡ s−1 (mod 4) の行は生存範囲内に PURE 列を持たない。
   s≡0(4) では死亡指数 jm が右端を切り詰める。s≡2(4) では死亡なし
   (j≤30 で全行 alive)。
2. **フロア (s≡2(4))**: 奇数行 m ∈ [3, s+1] は大 j で
   **FIT@f, σ=(m+j)%2** ((1^σ)@z<f, 2@z=f, σ@z>f) に安定。
   f = (s−m+3)/2 (m≡1(4))、(s−m+1)/2 (m≡3(4))、m=s+1 では f=0
   (FIT@0: 2@z=0、σ@z>0)。m≡1(4) 行は PURE 列なしで帯からフロアへ
   降下、m≡3(4) 行は PURE 窓を挟んでからフロアへ。
3. **死亡指数 (s≡0(4))**: 奇数行は **jm = ⌊(s+m)/2⌋ − [m≡1(4)]**
   で死亡 (最後の生存列は j=jm)、死亡尾は PURE((m+j)%2)。

## 検証 (engine pin 447f639d)

- check_pure_windows.py: s=4..14 (core) + 16, 18 (純ホールドアウト)、
  奇数 m∈[3,s+1] の 44 行、PURE 列集合の完全一致、BAD=0
  (j≤30、z≤s+50、R≥1)。
- check_odd_fit.py: s=6,10,14 (core) + 18 (ホールドアウト)、
  j∈{26,28,30} の全セルで FIT 形式照合、4,656 セル BAD=0。
- verify_evenTs.py: フロア頭の安定 (24/24)、PURE 窓 (24/24)、
  死亡指数と死亡尾 (20/20)、生存貫通 (s≡2(4) 全行) を同時検証。
  併せて偶数行完全法則 (K3728 と同一) を独立導出・独立検証窓で再現
  (86,348 セル BAD=0) し、S_s / A_{s+1} 両アンカー (証明済み) を
  5,508 / 15,048 セルで照合 (BAD=0)。

## 構造的な注記

- PURE 窓の開口が帯境界 j₀ と一致するのは、K3729 の「逸脱開始点は
  m+2j = s+1 (位置サイズが s+1 に達する点)」の観測と整合する
  (j₀ = j* は m+2j = s+1 を満たす最小偶数 j 側の境界)。
- 窓内の完全な値 map (plateau 構造: 例 s=14 m=9 で頭 12 が長 3) は
  本項では扱わない。K3729 の次課題 (窓 atlas) に本項の 3 点が
  境界条件として使える。

## エピステミック定型

本項は有限グリッド上の経験法則であり未証明。検証窓は s≤18、j≤30、
z≤s+50 (FIT 形式は j∈{26,28,30})。「s≡2(4) で行が永遠に alive」は
有限窓内の観測。pinned engine model 447f639d 内。11×11 空盤への含意は
主張しない。11×11 空盤 UNKNOWN 不変。verdicts 不消費。全行
adoption-pending scratch。WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC 到達不可、scheduled task)。

## 次課題

- 窓内の完全な値形式族の法則化 (m mod 4 × j パリティ × s mod 4、
  plateau 構造を含む) — K3729 atlas の本編。
- 本項 + K3728 + K3729 が揃えば K3727 型の合同 R 帰納で even-s 全行を
  閉じられる見通し (K3729 と同じ)。
