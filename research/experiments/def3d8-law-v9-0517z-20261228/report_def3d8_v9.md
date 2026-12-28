# DEF3-D8 法則 + V9 電池 (DEF3-D10 縦還元 B子の claim 化) (0517z fast lane)

K3606 NEXT「DEF3-D8 (H(s-3,X,s-11)) の法則化 → V7 の B子 closure」を
クローズした。kit: `research/experiments/def3d8-law-v9-0517z-20261228/`、item: K3608。

## 1. DEF3-D8 法則 (claims_def3d8.js)

deficit-3 D8 点 H(s-3, X, s-11)、sum(X)=s>=11、kappa=1 の完全クラス法則。
分類は K3593..K3606 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2},
j=#2s, mn=min(R), sig=sum(R) 偶奇)。

**デフォルト: r∈{0,2}→0, r∈{1,3}→1, r>=4→par(s)** (par(s)=2 if s 偶
else 0)。r<4 のデフォルトは r mod 2、r>=4 は par(s)。これは DEF2-D8
(K3601) の「r<4 デフォルト + r>=4→parp」と同じ構造で、値関数だけ
parp→par に反転 (deficit 偶奇交替 DEF2=parp, DEF3=par の D8 レベルでも
成立)。ones・mu5 は純デフォルト (例外なし)。

法則 (s>=11 in-domain):
- **ones** → デフォルト (in-domain r>=11 なので常に par(s))。
- **m1** [m]: m=2→1、m>=3 はデフォルト (m∈{3..7} は in-domain r>=4 で
  純 par(s)、m∈{8,9} の r∈{0..3} も m>=10 と同じ 0/1/0/1 に一致し、
  統一則 m>=3→デフォルト で全 in-domain セルを被覆)。
- **p2** (Y 全部 2, j 個): j∈{2,3}→par(s)、j>=4 は r∈{1,2}→par(s)・
  r=0→0・r=3→1・r>=4→par(s)。
- **p3** (Y 全部 3): r∈{2,3}→デフォルト (0/1)、他 par(s)。
- **mu5** (min(Y)>=5): 純デフォルト。
- **mu4** (min(Y)=4): r=0→par(s)、他デフォルト。
- **mu3n1** (min=3, 3が1個): r=0→1 (全143族)、r=1→par(s)、
  r∈{2,3}→デフォルト、r>=4→par(s)。
- **mu3R** (min=3, 3が>=2個): r=0 は R=[4]→1 (n3>=3 の4族
  s=13,16,19,22、DEF2-D8 mu3 の R=[4]→1 と同型)・他 par(s)、
  r=1→par(s)、r∈{2,3}→デフォルト、r>=4→par(s)。
- **mu2** (min=2, 3以上混在): r=0 は j=1 で mn=3→par(s)・mn>=4→1・
  j>=2→0、r=1 は j=1→0・j>=2 は R=[3]→0・他 par(s)、r=2→par(s)、
  r=3→1、r>=4→par(s)。r=1 の例外 R=[3] (X=[3,2^j,1], j>=4) は
  sig=1 で par(s)=2 のところ 0 (7族)。

## 2. 検証

| 検証 | 範囲 | 族数 | 結果 |
|---|---|---|---|
| census | s=11..24 | 7,199 | bad=0 |
| OOS | s=25..30 | 21,291 | bad=0 |
| far-OOS | s=31..34 | 37,644 | bad=0 (27/27 chunk・1500族/chunk・chunk毎 fresh node) |
| 計 | s=11..34 | 66,078 | engine bad=0 |
| TAMPER | 24 種改変 | census 内 | 24/24 検出 |
| 独立 Python xcheck | s=11..24 | 7,199 | bad=0 (生再帰・独立ポート) |

Python xcheck は JS engine census dump とも値一致 (badEngine=0、三重検証)。
→ DEF3-D8 法則 envelope **s<=34**。

## 3. V9 電池: DEF3-D10 縦還元の B子 claim 化

def3d10 = mex{A: def3d9claim(s-1, A(X)) [K3606],
B: def3d8claim(s-1, X∖1) [NEW、点 H(s-4,X∖1,s-12)],
C: 1^engine H(s-4, X, s-14) [DEF4-D10 点, 未法則化]}
が engine H(s-3,X,s-13) とも K3605 def3d10claim とも 0 不一致:

| chunk | 族数 | badEngine | badClaim |
|---|---|---|---|
| s=13..20 | 2,442 | 0 | 0 |
| s=21..24 | 4,624 | 0 | 0 |
| s=25..27 | 7,404 | 0 | 0 |
| s=28..28 | 3,718 | 0 | 0 |
| s=29..29 | 4,565 | 0 | 0 |
| s=30..30 | 5,604 | 0 | 0 |
| 計 s=13..30 | 28,357 | 0 | 0 |

→ V7 (K3606) の B子 closure。DEF3-D10 縦還元の残 engine 依存は
C子 (DEF4-D10 点 H(s-4,X,s-14)) のみ。V7 と V9 で A子・B子の claim
互換性が独立に確認された。

## 4. DEF2-D8 (K3601) との構造比較

DEF3-D8 は DEF2-D8 (H(s-2,X,s-10)) と「r<4 デフォルト 0/1/0/1 +
r>=4→値関数」の同一骨格を持ち、値関数が parp→par に反転するだけ
(deficit 2→3)。クラス例外も高く保存:
- mu3n1 r=0→1 (DEF2-D8 mu3 の n3=1→1 と同型)
- mu3R r=0 R=[4]→1 (両者で同型)
- mu2 r=0 j=1 mn>=4→1 (両者で同型)
- mu2 r=3→1 (両者で同型)
差分は p2/p3/mu2 r∈{0,1,2} の par(s) 系例外の細部と
mu2 r=1 の tight 集合 (DEF2-D8: R∈{[3,3],[4]}→1、DEF3-D8: R=[3]→0)。
deficit+1 で骨格保存・値関数反転という D8→D9 (DEF2: parp→parp? → 要確認)
に続く系統的パターンの追加データ点。

## 5. エピステミック慣例 (全アイテム共通)

11×11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(PC 到達不可)。本成果は CLAIM (empirical law) であり全称定理ではない。
envelope s<=34 (far-OOS) / V9 s<=30。

## 6. NEXT

1. **DEF4-D10 法則化** (H(s-4,X,s-14), s>=14): V7/V9 の C子 closure。
   deficit-4 初の法則。値関数は DEF4=parp 予想 (deficit 偶奇交替
   DEF1=par, DEF2=parp, DEF3=par, DEF4=parp?) の検証点。
2. **DEF2-D7 法則化** (H(s-2,X,s-9), s>=9): V8 の B子 closure。
3. mu2 r=1 tight 集合の deficit 系統比較 (D7/D8/D9 でどう動くか)。
