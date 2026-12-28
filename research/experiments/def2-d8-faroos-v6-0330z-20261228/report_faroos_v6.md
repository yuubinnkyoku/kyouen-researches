# DEF2-D8 far-OOS s=31..37 + V6 電池 (DEF2-D10 縦還元 A/B 子 claim 化) (0330z fast lane)

K3601 (DEF2-D8 法則) の far-OOS 拡張と、K3601+K3602 を組み合わせた
V6 電池。kit: `research/experiments/def2-d8-faroos-v6-0330z-20261228/`、
item: K3604。

## 1. DEF2-D8 far-OOS s=31..37

K3600 と同じチャンク基盤 (2,000 族/chunk、chunk 毎に独立 node プロセス、
--max-old-space-size=1024) を DEF2-D8 に転用。

| 範囲 | 族数 | 結果 |
|---|---|---|
| s=31..34 | 37,644 | bad=0 (K3603 と一致、独立再実行) |
| s=35..37 | 54,497 | bad=0 (本キットの新規分) |
| 計 s=31..37 | 92,141 | 50/50 chunks, bad=0 |

→ K3601 法則の envelope s<=30 → **s<=37** (K3603 の s<=34 を延長)。

## 2. V6 電池: DEF2-D10 縦還元の A/B 子 claim 化

def2d10 = mex{A: def2d9claim(s-1, A(X)) [K3602],
B: def2d8claim(s-1, X∖1) [K3601],
C: 1^engine H(s-3,X,s-13)} が s=12..30 全 28,434 族で
engine H(s-2,X,s-12) とも K3599 def2d10claim とも 0 不一致
(badEngine=0 badClaim=0)。

→ DEF2-D10 の縦還元で A子・B子が claim-only 化。3 法則
(K3599 DEF2-D10 + K3601 DEF2-D8 + K3602 DEF2-D9) が単一 mex で整合。
残る engine 依存は C子 (DEF3-D10, deficit-3, 未法則化) のみ。
s=12 では z=0 で C 手が存在しない点に注意 (初回実行で 38 bad、
C子を s>=13 に制限して 0 bad — 電池設計の教訓)。

## 依存ピン (sha256)

- engine.js: 865b2f71… (K3513系)
- claims_def2d8.js: 299283c6… (K3601、K3603 ブリッジと byte-exact)
- claims_def2d9.js: b5bf7d51… (K3602 verbatim)
- claims_def2d10.js: 58e289cc… (K3599 verbatim)

## 検証

- DEF2-D8 far-OOS s=31..37: 92,141 bad=0 (50/50 chunks)
- V6 電池 s=12..30: 28,434 badEngine=0 badClaim=0
  (s=12..24: 7,143 / s=25..30: 21,291)

## Status / NEXT

CLAIM (機械検証済み経験則のエンベロープ拡張と還元電池), NOT a theorem。
DEF2-D8 法則 envelope s<=37、V6 電池 envelope s<=30。
NEXT: DEF3-D10 (H(s-3,X,s-13)) の法則化 → DEF2-D10 の完全 claim-only 化、
V6 の far-OOS s=31..34、DEF2-D9 far-OOS s=35..37 (K3602 envelope s<=34 の延長)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
