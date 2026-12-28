---
id: K3604
title: "DEF2-D8 法則 (K3601) の far-OOS 拡張 s=31..37 (92,141 族, 50/50 chunks, engine bad=0 → envelope s<=30 から s<=37 へ、K3603 の s<=34 を延長) + V6 電池: DEF2-D10 = mex{A: def2d9claim(s-1,A(X)) (K3602), B: def2d8claim(s-1,X∖1) (K3601), C: 1^engine H(s-3,X,s-13)} が s=12..30 全 28,434 族で engine H(s-2,X,s-12) とも K3599 def2d10claim とも 0 不一致 → DEF2-D10 縦還元の A子・B子が claim-only 化し、3 法則 (K3599+K3601+K3602) が単一 mex で整合。残る engine 依存は C子 DEF3-D10 (deficit-3, 未法則化) のみ"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D8 far-OOS + V6 battery (2026-12-28 0330z fast lane): (1) K3601 の DEF2-D8 法則 (H(s-2,X,s-10), s>=10) を K3600 と同じチャンク基盤 (2,000 族/chunk, 独立プロセス, --max-old-space-size=1024) で s=31..37 まで検証: 92,141 族 50/50 chunks bad=0 → envelope s<=30 から s<=37 へ (s=31..34 は K3603 と一致の独立再実行、s=35..37 が新規分)。(2) V6 電池: DEF2-D10 = mex{A: def2d9claim(s-1,A(X)) [K3602], B: def2d8claim(s-1,X∖1) [K3601], C: 1^engine H(s-3,X,s-13)} が s=12..30 全 28,434 族で engine H(s-2,X,s-12) とも K3599 def2d10claim とも 0 不一致 (badEngine=0 badClaim=0) → DEF2-D10 縦還元の A子・B子 claim-only 化、3 法則が単一 mex で整合、残る engine 依存は C子 DEF3-D10 (H(s-3,X,s-13), deficit-3, 未法則化) のみ。設計教訓: s=12 では z=s-12=0 で C 手が存在せず、C子を無条件に足すと 38 bad (s=12 全族) — C子は s>=13 でのみ追加すべき。依存ピン: engine 865b2f71, claims_def2d8 299283c6 (K3601, K3603 ブリッジ byte-exact), claims_def2d9 b5bf7d51 (K3602 verbatim), claims_def2d10 58e289cc (K3599 verbatim)。CLAIM, not a theorem; DEF2-D8 envelope s<=37, V6 envelope s<=30。kit: research/experiments/def2-d8-faroos-v6-0330z-20261228/。NEXT: DEF3-D10 の法則化 → DEF2-D10 完全 claim-only 化、V6 far-OOS、DEF2-D9 far-OOS s=35..37。"
---

# DEF2-D8 far-OOS s=31..37 + V6 電池 (DEF2-D10 A/B 子 claim 化)

K3601 の far-OOS 拡張と、K3601+K3602 を組み合わせた V6 電池
(0330z fast lane)。kit: `research/experiments/def2-d8-faroos-v6-0330z-20261228/`。

## 結果

1. DEF2-D8 far-OOS s=31..37: 92,141 族 (50/50 chunks) bad=0
   → envelope s<=37 (K3603 の s<=34 を延長、31..34 は独立再実行で一致)。
2. V6 電池: def2d10 = mex{A: def2d9claim (K3602), B: def2d8claim (K3601),
   C: 1^engine} が s=12..30 全 28,434 族で engine とも K3599 def2d10claim
   とも 0 不一致 → DEF2-D10 縦還元の A/B 子が claim-only。
   3 法則 (K3599+K3601+K3602) が単一 mex で整合。
   残る engine 依存は C子 DEF3-D10 (deficit-3, 未法則化) のみ。

## 設計教訓

s=12 では z=0 で C 手が存在しない。C子を無条件に mex に入れると
s=12 全族で 38 bad。C子は s>=13 でのみ追加 (修正後 0 bad)。

## Status / NEXT

CLAIM, NOT a theorem。DEF2-D8 envelope s<=37、V6 envelope s<=30。
NEXT: DEF3-D10 (H(s-3,X,s-13)) の法則化 → DEF2-D10 完全 claim-only 化、
V6 far-OOS s=31..34、DEF2-D9 far-OOS s=35..37。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
