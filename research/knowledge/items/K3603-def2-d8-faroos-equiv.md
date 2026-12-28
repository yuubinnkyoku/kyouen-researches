---
id: K3603
title: "DEF2-D8 法則 (K3601, 0330z lane) の far-OOS 拡張 s=31..34 (37,644 族, engine bad=0 → K3601 envelope s<=30 → s<=34) + 0415z lane による独立再導出法則との完全同値検証 (s=10..34 全 66,176 族 diff=0、両レーンが異なる表現で同じ関数を抽出) + DEF2-D10 (K3599/K3600) far-OOS s=31..34 の独立チャッカーによる再検証 (37,644 bad=0, K3600 の s<=37 envelope と整合)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D8 far-OOS + two-lane equivalence (2026-12-28 0415z fast lane): K3601 (0330z lane, commit 8fd7da93b3) の DEF2-D8 法則 claims_def2d8.js (git blob sha1 299c385fa61a39abd4bcca123fc54374db39f0ff, byte-exact copy を kit に bridge) を far-OOS s=31..34 (37,644 族, 1500族/chunk・chunk毎 fresh node プロセス) で engine 直接照合 bad=0 → K3601 envelope s<=30 から s<=34 へ拡張。同時に 0415z lane が census s=10..24 から独立に抽出した DEF2-D8 法則 (表現が異なる: m1 の r∈{0,2}→0 vs K3601 の (m奇∧r∈{0,2})→0・他 parp、p3 r=2 の扱い、mu2 r=0 の j=1 mn=3 (sig 条件 vs parp 直書き)、mu2 r=1 の (sig,j) 表 vs j 表) が s=10..34 全 66,176 族で diff=0 → 2つの独立した抽出・表現が同じ関数に収束したことを機械検証 (同値性は hand-proof でも確認: m偶 r∈{0,2} は s 偶より parp(s)=0、mu2 r=0 j=1 mn=3 は sig≡s mod 2、mu2 r=1 は sig と j の偶奇で parp に帰着、tight 例外 {[5],[4,3],[3,3,3]} は全て sig1)。さらに K3599 DEF2-D10 法則の far-OOS s=31..34 を独立実装チャッカーで 37,644 bad=0 (K3600 の s=31..37 92,141 族と整合する独立クロスチェック)。VERIFICATION: equivalence s=10..34 66,176 diff=0; K3601-law engine far-OOS s=31..34 37,644 bad=0; 0415z 独立法則は census 7,241 + OOS 58,935 = 66,176 bad=0 + TAMPER 24/24 + 独立 Python xcheck (生再帰) 66,176 bad=0。STATUS: 全称定理ではなく機械検証済み予想 (K3601 法則 envelope s<=34)。kit: research/experiments/def2-d9-d8-law-0415z-20261228/ (K3602 と同一キット)。"
---

# DEF2-D8 far-OOS s<=34 + 両レーン独立抽出の同値確認

K3601 (0330z lane) の NEXT「far-OOS 拡張」を実施し、あわせて両レーンの
独立抽出法則の同値性を機械検証した (0415z fast lane)。
kit: `research/experiments/def2-d9-d8-law-0415z-20261228/` (K3602 と同一)。

## 1. K3601 法則の far-OOS 拡張

K3601 の claims_def2d8.js (commit 8fd7da93b3, git blob sha1 299c385f,
byte-exact copy を `claims_def2d8_k3601.js` として kit に bridge、
git hash-object で byte 精度確認) を far-OOS s=31..34 で engine 直接照合:
37,644 族 bad=0 → **K3601 envelope s<=30 → s<=34**。

## 2. 両レーン独立抽出の同値性

0415z lane は K3601 の出版を知らずに census s=10..24 から独立に
DEF2-D8 法則を抽出していた (表現が異なる):
- m1: 0415z「r∈{0,2}→0 無条件」vs K3601「(m奇∧r∈{0,2})→0, 他 parp」
  (m偶 r∈{0,2} は s=m+r 偶 → parp(s)=0 で同値)
- p3 r=2: 0415z「→0」vs K3601「s奇→0, s偶→parp(s)=0」(同値)
- mu2 r=0 j=1 mn=3: 0415z「sig0→0/sig1→2」vs K3601「parp(s)」
  (s=sum(R)+2 ≡ sum(R) mod 2 で sig≡s偶奇 → 同値)
- mu2 r=1: 0415z「(sig,j) 表」vs K3601「j 表」(sig と j の偶奇で parp に帰着)
- mu2 r=0 j>=2: 0415z「sig0→0, sig1∧tight→2」vs
  K3601「tight→2 他 0」(tight {[5],[4,3],[3,3,3]} は全て sig1 → 同値)

機械検証: s=10..34 全 66,176 族 (census 7,241 + OOS 58,935) で diff=0。
→ 2つの独立した抽出経路が同じ関数に収束。0415z 独立法則側は
TAMPER 24/24・独立 Python xcheck (生再帰) 66,176 bad=0 も実施済み。

## 3. DEF2-D10 far-OOS の独立クロスチェック

K3599 DEF2-D10 法則の far-OOS s=31..34 を独立実装のチャッカー
(oos_chunk_def2d10.js, 1500族/chunk) で 37,644 bad=0。
K3600 (s=31..37, 92,141 族, 2000族/chunk) と整合。

## Status / NEXT

CLAIM (機械検証済み経験則のエンベロープ拡張・同値性検証), NOT a theorem。
K3601 法則 envelope s<=34。NEXT: DEF3-D10 点 H(s-3,X,s-13) の法則化 →
V5 電池 def2d10 = mex{def2d9claim A (K3602), def2d8claim B (K3601),
1^def3d10claim C} で DEF2-D10 自身の縦還元の完全 claim-only 化
(K3601 lane は B子 DEF1-D6 の法則化を宣言済み → 接触に注意)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
