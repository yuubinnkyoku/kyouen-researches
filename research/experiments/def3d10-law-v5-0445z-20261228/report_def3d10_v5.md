# DEF3-D10 法則 + V5 電池 (DEF2-D10 縦還元の完全 claim-only 化) (0415z fast lane, 継続)

K3604 (0330z lane) の NEXT「DEF3-D10 (H(s-3,X,s-13)) の法則化 →
DEF2-D10 の完全 claim-only 化」をクローズした。kit:
`research/experiments/def3d10-law-v5-0445z-20261228/`、item: K3605。

## 1. DEF3-D10 法則 (claims_def3d10.js)

deficit-3 D10 点 H(s-3, X, s-13)、sum(X)=s>=13、kappa=1 の完全クラス法則。
分類は K3593..K3602 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2},
j=#2s, mn=min(R), sig=sum(R) 偶奇)。

**値関数は par(s)=2 if s 偶 else 0**。deficit 偶奇で交替:
DEF1=par, DEF2=parp (=2 if s 奇), **DEF3=par**。デフォルト値は par(s)
(DEF2-D10 と同じ構造、DEF2-D9 の「デフォルト 1」とは逆)。

法則 (s>=13 in-domain):
- **ones** → par(s)。
- **m1** [m]: m=2→0, m=4→1 (定数例外), r∈{0,2,4}→0, r∈{1,3}→1,
  r>=5→par(s)。
- **p2**: j=2→par(s), j=3→1, r=1→1 (in-domain j>=6), r=4→0
  (in-domain j>=5), 他 par(s)。
- **p3**: r=0→0, r=3→1, r=4→0, 他 par(s)。
- **mu5**: r=1→1, r=2→0, r=3→1, r=4→0, r=0 は mn=5→par(s)・mn>=6→0,
  r>=5→par(s)。
- **mu4**: r=2→0, r=3→1, r=4→0, r=0 は n4=1→1・R=[5]→1・他 par(s),
  r∈{1,5+}→par(s)。
- **mu3n1**: r=0 は 4∈R?par(s):1, r=1→0, r=3→1, r=4→0, r∈{2,5+}→par(s)。
- **mu3R**: r=0 は R∈{[6],[5,4],[4,4,4]} (sum(R)=3|R|+3 の tight 3キー)
  →par(s)・他 0; r=1 は R=[4]→0・他 par(s); r=3→1, r=4→0,
  r∈{2,5+}→par(s)。
- **mu2**: r=0 は j=1 で mn=3→0 / mn=4 は sig0→2・sig1→0 / mn>=5→1、
  j=2→0、j=3 は sig0→2・sig1→0、j>=4 は sig0→2 (R∈{[3,3],[4]}→0)・sig1→0。
  r=1 は j=1 で sig0→0・sig1 は mn=3→2・他 0、j>=2 は sig0→1・
  sig1 は R∈{[5],[4,3],[3,3,3]} (sum(R)=2|R|+3 tight)→2・他 1。
  r=2 は j=1→1・sig0→2・(j>=4∧R=[3])→1・他 0。r=3→par(s), r=4→0,
  r>=8 は [3,2,1^r] (j=1,R=[3])→1・他 par(s), r∈{5,6,7}→par(s)。

## 2. 検証

| 検証 | 範囲 | 族数 | 結果 |
|---|---|---|---|
| census | s=13..24 | 7,066 | bad=0 |
| OOS | s=25..30 | 21,291 | bad=0 |
| far-OOS | s=31..34 | 37,644 | bad=0 (1500族/chunk・chunk毎 fresh node) |
| 計 | s=13..34 | 66,001 | engine bad=0 |
| TAMPER | 24 種改変 | 44,710 | 24/24 検出 |
| 独立 Python xcheck | s=13..24 | 7,066 | bad=0 (生再帰・独立ポート) |

→ DEF3-D10 法則 envelope **s<=34**。

## 3. V5 電池: DEF2-D10 縦還元の完全 claim-only 化

def2d10 = mex{A: def2d9claim(s-1, A(X)) [K3602],
B: def2d8claim(s-1, X∖1) [K3601; kit 内 claims_def2d8.js は K3603
で同値検証済みの 0415z 抽出],
C: 1^def3d10claim(s, X) [NEW]} が engine H(s-2,X,s-12) とも
K3599 def2d10claim とも 0 不一致:

| 範囲 | 族数 | badEngine | badClaim |
|---|---|---|---|
| s=13..30 (4 chunk) | 28,357 | 0 | 0 |
| s=12 edge (z=0, C子なし) | 77 | 0 | 0 |
| 計 | 28,434 | 0 | 0 |

→ **DEF2-D10 の縦還元から engine 依存が完全に消えた**
(K3604 V6 は C子が生 engine だった; V5 は C子も claim)。
4 法則 (K3599 DEF2-D10 + K3601/K3603 DEF2-D8 + K3602 DEF2-D9 +
K3605 DEF3-D10) が単一 mex で整合。s=12 では z=0 で C 手が存在しない
(K3604 と同じ教訓、C子は s>=13 にゲート)。

## 依存ピン (sha256)

- engine.js: 865b2f71… (K3513系, K3602 kit と同一)
- claims_def2d8_k3601.js: git blob sha1 299c385f (K3601 byte-exact bridge)
- claims_def2d8.js: 0415z 抽出 (K3603 で K3601 と s=10..34 全 66,176 族 diff=0)
- claims_def2d9.js: K3602 verbatim
- claims_def2d10.js: K3599 verbatim

## 並走について

K3604 (0330z lane, 04:40Z) の NEXT が DEF3-D10 を宣言していたが、
本レーンは K3602 出版時点 (04:27Z) から既に抽出・検証を実施済みだった
ため、完成結果を即時出版した。0330z lane が並行して抽出を完了した場合は
K3603 パターン (両レーン独立抽出の同値検証) として扱うことを推奨。

## Status / NEXT

CLAIM (機械検証済み経験則), NOT a theorem。DEF3-D10 法則 envelope s<=34、
V5 電池 envelope s<=30。NEXT: DEF3-D9 (H(s-3,X,s-12)) の法則化 →
DEF3-D10 自身の縦還元 (修正: A子=DEF3-D9 点 H(s-3,X,s-12)・
B子=DEF3-D8 点 H(s-3,X,s-11)・C子=DEF4-D10 点 H(s-4,X,s-14)、
いずれも未法則化。初出時に A子=DEF2-D9/B子=DEF2-D8/C子=DEF1-D10 と
誤記していたのを訂正。子構造は DEF1-D9 V4'''・DEF2-D10 V5 と同じ
パターン: A子=同 deficit・D-1、B子=同 deficit・D-2、C子=deficit+1・同D)、
DEF3-D10 far-OOS s=35..37。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
