# DEF2-D8 法則 + V5 電池 (0330z fast lane)

DEF2-D8 点 H(s-2,X,s-10) (s=sum(X)>=10, kappa=1) の完全クラス法則と、
DEF1-D8 縦還元のC子 claim 化 (V5 電池)。
kit: `research/experiments/def2-d8-law-0330z-20261228/`、item: K3601。

## 1. DEF2-D8 法則 (claims_def2d8.js)

値関数は parp(s)=2*(s%2) (K3599 DEF2-D10 と同一。DEF1 系 par(s) の反転)。
分類は K3593..K3599 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s,
mn=min(R))。規則:

- **ones**: parp(s)。
- **m1** [|Y|=1, m]: m=2→1 (s 非依存定数)。r∈{1,3}→1。
  (m 奇 ∧ r∈{0,2})→0。他 parp(s)。
- **p2** [全 2s]: r=3→1。他 parp(s)。
- **p3** [全 3s]: r=3→1。(r=2 ∧ s 奇)→0。他 parp(s)。
- **mu5** [mu>=5]: r=0→0, r∈{1,3}→1, r=2→0, r>=4→parp(s)。
- **mu4**: r∈{1,3}→1, r=2→0, r=0 と r>=4→parp(s)。
- **mu3** (n1 と R を統合): r=0→ (n3=1 または R=[4]) ? 1 : parp(s)。
  r=2→0, r=3→1, r=1 と r>=4→parp(s)。
- **mu2**: r=3→1 (全 sig/j/mn で一様)。r=0: j=1 は mn>=4→1・mn=3→parp(s)、
  j>=2 は R がタイト分割 {[5],[4,3],[3,3,3]} (sum(R)=2|R|+3, 部品>=3) なら
  2、他 0。r=1: j=1→0, j>=2→parp(s)。r=2 と r>=4→parp(s)。

### K3599 (DEF2-D10) との構造比較

- 値関数は同一 parp(s)。
- m1: D10 は r∈{0,2,4}→0 / r∈{1,3}→1 / r>=5→parp で m=2→0・m=4→1。
  D8 は m=2→1 に反転し、r>=4 で早くも parp テール、m 奇の r∈{0,2} 例外。
- D10 の r>=5 一様テールは D8 では r>=4 から (mu2 の r>=4 も parp)。
- D10 の mu2 (sig,j,mn) 3-ベクトル表は D8 でははるかに単純化
  (r=3→1 の一様規則 + r∈{0,1} の j 依存のみ)。
- タイト分割例外は D10 mu3R r=0 の {sum=3|R|+3, 部品>=4} に対し
  D8 では mu2 r=0 の {sum=2|R|+3, 部品>=3} に現れる (|R|<=3 で全列挙)。

## 2. V5 電池: DEF1-D8 のC子 claim 化

def1d8 = mex{engine A子 (x→x-1), engine B子 (remove 1, z+1),
1^def2d8claim(s,X) C子 CLAIM} が s=11..30 全 28,490 族で
engine H(s-1,X,s-9) とも K3596 def1d8claim とも 0 不一致
(badEngine=0 badClaim=0)。

→ DEF2-D8 法則が DEF1-D8 (K3596) のC子として正確に接続し、
K3596 法則の独立再構成とも整合。DEF1-D8 の残る engine 依存は
A子 (DEF1-D7, K3597 法則化済み) と B子 (DEF1-D6, 未法則化)。

## 検証 (5 電池、すべて PASS)

1. census s=10..24: 7,241 bad=0
2. OOS s=25..30: 21,291 bad=0
3. TAMPER 22/22 検出
4. 独立 Python xcheck (生再帰 Hraw + 法則の独立ポート) s=10..30:
   28,532 bad=0
5. V5 電池 s=11..30: 28,490 badEngine=0 badClaim=0

抽出経路: census s=10..24 (7,241 族) のクラス×r タブレーション →
drill → v1 bad=1,598 → v2 bad=162 → v3 bad=0 (3 反復で収束)。

## Status / NEXT

CLAIM (機械検証済み経験則), NOT a theorem。法則 envelope s<=30、
V5 電池 envelope s<=30。NEXT: far-OOS s=31..37 (K3600 と同じチャンク基盤)、
DEF2-D9 (H(s-2,X,s-11), 並走レーン宣言済み NEXT なので着手前に要確認)、
B子 DEF1-D6 の法則化。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
