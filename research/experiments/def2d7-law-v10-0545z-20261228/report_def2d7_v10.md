# DEF2-D7 法則 + V8-FULL/V9 電池 (DEF2-D9 完全 claim-only 化) (0545z fast lane)

## 背景

K3606/K3607 の NEXT「DEF2-D7 (H(s-2,X,s-9), s>=9) 法則化 → V8 B子
closure」に着手 (K3608 は 0415z lane が DEF3-D8 を出版済みで、DEF2-D7
は本出版時点で未着手であったことを出版直前の最新 main 取得で確認)。

## 1. DEF2-D7 法則 (claims_def2d7.js)

deficit-2 D7 点 H(s-2, X, s-9)、s>=9、kappa=1 の完全クラス法則。
分類は K3593..K3608 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2},
j=#2s, mn=min(R), sig=sum(R))。値関数は parp(s)=2 if s 奇 else 0
(DEF2 系列。DEF2-D8/DEF2-D9/DEF2-D10 と同じ偶奇関数)。

法則 (デフォルトは parp(s)、例外はクラス×r で層別):

- **ones** (Y 空): → 0 (一定。parp ではない)。
- **m1**: r=0→1, r=1→0, r=2→1, r>=3 は m=3→1・他 parp(s)。
- **p2**: j=2→1 (定義域で r>=5), j>=3 は r∈{0,1,2}→1・他 parp(s)。
- **p3**: r=0→0, r=2→1, 他 parp(s)。
- **mu5**: r=0→1, r=1→0, r=2→1, r>=3→parp(s)。
- **mu4**: mu5 と同一 (r=0→1, r=1→0, r=2→1, r>=3→parp(s))。
  DEF3-D9 にあった「R 空→0」例外なし (all-4s も 1/0/1/parp)。
- **mu3** (n1 と R が本点では同一法則に統合): r=2→1, 他 parp(s)。
- **mu2**: r∈{1,2}→1, r>=3→parp(s) (例外なしの一様), r=0 は
  j=1: (mn=3 ∧ sig 奇)→2, 他 0 / j>=2: R∈{[3,3],[4]}→0, 他 1。

構造観察 (定理ではない): DEF2-D9 (K3602) と比較すると、mu2 の
r>=3 一様 parp・r∈{1,2}→1・r=0 の j=1「mn=3∧sig」ゲートは共有、
DEF2-D9 の mu2 r=0 j>=2 例外 {[3,3],[4]} も共有。DEF2-D7 は
D7 レベル (z が小さい) でも DEF2-D9 と同じ parp 例外構造が
r シフトして現れる (mu3n1/mu3R の統合は D9 では分離していた
ものが D7 では合流)。

## 2. 検証

- census s=9..24: 7,271 bad=0 (一発)
- OOS s=25..30: 21,291 bad=0
- far-OOS s=31..34: 37,644 bad=0 (1400族/chunk・chunk毎 fresh node・28 chunk)
- 計 66,206 族 engine bad=0 → envelope s<=34
- TAMPER 34/34 検出 (census s=9..30 in-process 再生成、
  node --max-old-space-size=6144 必要: 28,562 族の単発生成は
  デフォルトヒープで OOM → far-OOS と同じ教訓)
- 独立 Python xcheck (生再帰・独立ポート) s=9..24: 7,271 bad=0

## 3. V8-FULL 電池: DEF2-D9 縦還元の完全 claim-only 化 (本 kit の主成果)

def2d9 = mex{A子 def2d8claim (K3601 正典 299283c6), B子 def2d7claim
(NEW), C子 1^def3d9claim (K3606 正典 c45897b6)} が s=11..30
(28,490, 4 chunk, s=11 edge は z=0 で C子なし) で engine
H(s-2,X,s-11) とも K3602 def2d9claim 正典 (b5bf7d51) とも 0 不一致。

→ **DEF2-D9 縦還元の 3 子すべてが claim-only**。K3601 (DEF2-D8)、
K3602 (DEF2-D9)、K3606 (DEF3-D9)、本 kit (DEF2-D7) の 4 独立法則が
単一 mex で整合する最初の完全 chain (D レベル縦方向で engine 依存ゼロ)。

## 4. V9 電池: DEF2-D8 縦還元の A 子 claim 化

def2d8 = mex{A子 def2d7claim (NEW), B子 engine (DEF2-D6, 未法則化),
C子 1^engine (DEF3-D8, K3608 で法則化済みだが本電池では生 engine)}
が s=10..30 (28,532, 4 chunk) で engine H(s-2,X,s-10) とも K3601
def2d8claim 正典とも 0 不一致。→ DEF2-D8 の A子 claim-only
(B子 DEF2-D6・C子 DEF3-D8 (K3608) が揃えば DEF2-D8 も完全化可能)。

## 依存ピン (sha256)

- engine.js: 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (K3513系)
- claims_def2d7.js (本レーン新規): 547ed442ff6c75ce1d30ed8b6a91107202e39effe3870b7a5db52149a0038aee
- claims_def2d8.js (K3601 正典のコピー): 299283c62be93eac3ebdb66d801d9da30e353b3c4e1310da9d0f54d4576b5eae
- claims_def2d9.js (K3602 正典のコピー): b5bf7d51cb8ef2e82b7aa5e6f612fcc317f2a5247947b0c9161fcb59262dbab9
- claims_def3d9_k3606.js (K3606 正典のコピー): c45897b6e7d6edbedce0dbbec306b39985abcfaa4a18439ab4ef9dfca9879a17

## Status

CLAIM (機械検証済み予想、全称定理ではない)。DEF2-D7 法則 envelope
s<=34、V8-FULL/V9 電池 envelope s<=30。11x11 空盤 UNKNOWN・verdicts
不消費・全 row adoption-pending scratch・WIN/LOSS adjudication は
chain owner 専権・check.py/build.py 未実行 (scheduled task, PC 到達不可)。
