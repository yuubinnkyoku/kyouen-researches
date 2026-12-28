# DEF3-D9 法則 + V7/V8 電池 (DEF3-D10 A子・DEF2-D9 C子の claim 化) (0415z fast lane, 継続)

K3605 NEXT「DEF3-D9 (H(s-3,X,s-12)) の法則化 → DEF3-D10 自身の縦還元」を
クローズした。kit: `research/experiments/def3d9-law-v7-0500z-20261228/`、item: K3606。

## 1. DEF3-D9 法則 (claims_def3d9.js)

deficit-3 D9 点 H(s-3, X, s-12)、sum(X)=s>=12、kappa=1 の完全クラス法則。
分類は K3593..K3605 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2},
j=#2s, mn=min(R), sig=sum(R) 偶奇)。

**デフォルト値は 1** (DEF2-D9 と同じ「デフォルト 1」構造。D10 レベルの
DEF2-D10/DEF3-D10 がデフォルト par/parp なのと対照的)。例外値は
**par(s)=2 if s 偶 else 0** (deficit 偶奇交替 DEF1=par, DEF2=parp,
DEF3=par の DEF3 側。DEF2-D9 の parp と値だけ 0↔2 反転)。

法則 (s>=12 in-domain):
- **ones** → 1。
- **m1** [m]: m=2→1, m=3→0, m∈{4..8}→1, m>=9 は r∈{1,3}→0・他 1。
- **p2**: j=2→0, j∈{3,4}→1, j>=5 は r∈{1,2,3}→0・他 1。
- **p3**: r=3→0・他 1。
- **mu5**: r∈{1,3}→0・他 1。
- **mu4**: r∈{0,1} は (R 空、すなわち Y 全部 4)?0:par(s)、r=3→0、
  r∈{2,4}→1 (r>=5 は一様 tail 1)。
- **mu3n1**: r=0 は (4∈R ∧ s 偶)?2:0、r=3→0、他 1。
- **mu3R**: r=0 は R∈{[5],[4,4]} (sum(R)=3|R|+2 tight)→par(s)・他 1、
  r=3→0、他 1。
- **mu2**: r>=4→1 (例外なし一様、DEF2-D9 と同じ)。
  r∈{2,3}→par(s)。r=0 は j=1 で mn=3→1 / sig0 は mn=4→2・mn>=5→0 /
  sig1→0、j>=2→1。r=1 は sig0: j=1→1・j>=2 は R∈{[3,3],[4]}→1・他 0、
  sig1: j=1→1・j>=2→2。

## 2. 検証

| 検証 | 範囲 | 族数 | 結果 |
|---|---|---|---|
| census | s=12..24 | 7,143 | bad=0 |
| OOS | s=25..30 | 21,291 | bad=0 |
| far-OOS | s=31..34 | 37,644 | bad=0 (1500族/chunk・chunk毎 fresh node) |
| 計 | s=12..34 | 66,078 | engine bad=0 |
| TAMPER | 24 種改変 | census 内 | 24/24 検出 |
| 独立 Python xcheck | s=12..24 | 7,143 | bad=0 (生再帰・独立ポート) |

Python xcheck は JS engine census dump とも値一致 (badEngine=0、三重検証)。
→ DEF3-D9 法則 envelope **s<=34**。

## 3. V7 電池: DEF3-D10 縦還元の A 子 claim 化

def3d10 = mex{A: def3d9claim(s-1, A(X)) [NEW],
B: engine H(s-4, X∖1, s-12) [DEF3-D8 点, 未法則化],
C: 1^engine H(s-4, X, s-14) [DEF4-D10 点, 未法則化]}
が engine H(s-3,X,s-13) とも K3605 def3d10claim とも 0 不一致:

| chunk | 族数 | badEngine | badClaim |
|---|---|---|---|
| s=13..20 | 2,442 | 0 | 0 |
| s=21..25 | 6,582 | 0 | 0 |
| s=26..28 | 9,164 | 0 | 0 |
| s=29..30 | 10,169 | 0 | 0 |
| 計 s=13..30 | 28,357 | 0 | 0 |

→ DEF3-D10 の縦還元 A 子が claim-only 化。**def3d9claim と def3d10claim
(K3605) という 2 つの独立法則が単一 mex で整合**。残 engine 依存は
B (DEF3-D8) と C (DEF4-D10) のみ。s=13 は z=0 で C 手なし
(K3604/K3605 と同じ教訓、C子は s>=14 にゲート、s=13 edge 101 族は
A/B のみで一致)。

## 4. V8 電池: DEF2-D9 縦還元の C 子 claim 化

def2d9 = mex{A: def2d8claim(s-1, A(X)) [K3601],
B: engine H(s-3, X∖1, s-10) [DEF2-D7 点, 未法則化],
C: 1^def3d9claim(s, X) [NEW]}
が engine H(s-2,X,s-11) とも K3602 def2d9claim とも 0 不一致
(s=11..30 全 28,490 族 = 2,575+6,582+9,164+10,169 の 4 chunk、
s=11 edge 56 族は z=0 で C子なし)。
→ DEF2-D9 の縦還元は A/C 子 claim-only、残 engine 依存は B (DEF2-D7) のみ。

運用メモ: V7/V8 の単一プロセス実行は本環境 (~3GB) で OOM するため、
範囲分割 + fresh node プロセス + --max-old-space-size=1536 で実行
(K3600 と同じ教訓)。

## 5. DEF2-D9 との構造対応 (観察、定理ではない)

- 例外値関数は parp→par に反転 (deficit 偶奇交替と整合)。
- mu3R tight {[5],[4,4]} (sum(R)=3|R|+2) は DEF2-D9 と共有。
  D10 レベル (DEF2-D10/DEF3-D10) の mu2 tight {[5],[4,3],[3,3,3]}
  (sum(R)=2|R|+3) とは別系列。
- mu2 r=1 例外キー {[3,3],[4]} は DEF2-D9 と共有
  (DEF3-D9 では sum の制約で j=2 に出現しない)。
- mu2 r=0 は sig 反転対応 (DEF3(r=0,sig)=DEF2(r=0,1-sig))、
  mu2 r>=1 は 0↔2 値スワップ対応 (同一 sig) で、単一の対称性では
  書けない。観察として記録する。
- mu3n1 r=0 の DEF2 側除外キー [4,4] は DEF3-D9 の定義域 (s>=12) で
  出現不可能 (R=[4,4] は s=11)。
- mu4 r∈{0,1}: DEF3-D9 は R 空→0 の例外を持つ (DEF2-D9 は無条件 parp)。

## 依存ピン (sha256)

- engine.js: 865b2f71… (K3513系, K3602/K3605 kit と同一)
- claims_def2d8.js: 10ebbca3… (0415z 抽出, K3603 で K3601 と全 66,176 族 diff=0)
- claims_def2d9.js: b5bf7d51… (K3602 verbatim)
- claims_def3d10.js: 7be4893b… (K3605 verbatim)

## Status / NEXT

CLAIM (機械検証済み経験則), NOT a theorem。DEF3-D9 法則 envelope s<=34、
V7/V8 電池 envelope s<=30。NEXT: (1) DEF3-D8 (H(s-3,X,s-11)) の法則化 →
V7 の B子 closure、(2) DEF4-D10 (H(s-4,X,s-14)) の法則化 → V7 の C子
closure、(3) DEF2-D7 (H(s-2,X,s-9)) の法則化 → V8 の B子 closure、
(4) DEF3-D10 far-OOS s=35..37、(5) DEF3-D9 far-OOS s=35..37。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
