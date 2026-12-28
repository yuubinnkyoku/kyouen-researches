# DEF4-D9 法則 + V12 電池 (DEF3-D9 縦還元 C子 closure) (0620z fast lane)

## 背景

DEF4-D8 (姉妹 kit) に続く DEF4 系列 2 点目。本出版時点で DEF4-D9 が
未着手であることを出版直前の最新 main 取得で確認
(最新 = K3612 e59ee1e5 06:16Z)。

DEFκ-D 点の定義 (実装が SSOT): DEFκ-D = H(s-κ, X, s-(D+κ))。
DEF4-D9 は H(s-4, X, s-13)、s=sum(X)>=13。

## 1. DEF4-D9 法則 (claims_def4d9.js)

分類は K3593..K3612 と同一。デフォルト値は 1 (DEF2-D9 (K3602)・
DEF3-D9 (K3606) と同じ「デフォルト 1」構造)、例外値は parp(s)=2 if
s 奇 else 0 (偶数 deficit 側。DEF3-D9 は例外値 par(s) で 0<->2 反転)。

法則 (デフォルトは 1、例外はクラス×r で層別):

- **ones** (Y 空): → 1 (純デフォルト)。
- **m1**: r∈{1,3} または m=3 → 0, 他 1。
- **p2**: r=2 または j=2→0, r∈{1,3}→parp(s), 他 1。
- **p3**: r=3→0, 他 1。
- **mu5**: r∈{1,3}→0, 他 1。
- **mu4**: r∈{0,1}→parp(s), r=3→0, 他 (r=2, r>=4) 1。
- **mu3n1**: r=0 は 4∈R→parp(s)・他 0, r=3→0, 他 (r∈{1,2},
  r>=4) 1。
- **mu3R** (n3>=2): r=0 は R∈{[5],[4,4]}→parp(s)・他 1 (tight 集合は
  DEF3-D9 (K3606) と同一、値関数は par→parp 反転), r=3→0,
  他 (r∈{1,2}, r>=4) 1。
- **mu2**: r=0 は j=1 で mn=3→1・mn=4→parp(s)・mn>=5→0、j>=2→1、
  r=1 は j=1→1・j>=2 は sig=1→0・sig=0 は R∈{[4],[3,3]}→1・他
  parp(s) (tight 集合は DEF3-D9 (K3606) と同一)、r∈{2,3}→parp(s)、
  r>=4→1。

構造観察 (定理ではない): D9 レベルでは DEF2-D9/DEF3-D9 型の
「デフォルト 1」構造に戻り、DEF4-D8 の「r<=3 0/1 例外層 +
r>=4 parp」骨格とは形が変わる。tight 集合の保存: mu3R r=0 の
{[5],[4,4]} (sum(R)=3|R|+2) と mu2 r=1 の {[4],[3,3]} が
DEF3-D9↔DEF4-D9 で同一集合のまま保存 (値関数だけ par→parp 反転)。
DEF4-D10 で観測された mu2 r∈{0,1,2} の R 依存・非圧縮性は
D8/D9 レベルには現れず、D10 レベル固有の現象。

## 2. 検証

- census s=13..24: 7,066 bad=0
- OOS s=25..30: 21,291 bad=0
- far-OOS s=31..34: 37,644 bad=0 (1500族/chunk・chunk毎 fresh node・
  27 chunk, --max-old-space-size=1536)
- 計 66,001 族 engine bad=0 → envelope s<=34
- TAMPER 30/30 検出
- 独立 Python xcheck (生再帰・独立ポート) s=13..24: 7,066
  badClaim=0 badEngineVsJS=0 (三重検証)

## 3. V12 電池: DEF3-D9 縦還元の C子 closure

def3d9 = mex{A子 def3d8claim (K3608 正典, DEF3-D8 点, family s-1,
トークン手 x→x-1), B子 engine H(s-4, X∖1, s-11) (DEF3-D7 点,
family s-1, 1除去手), C子 1^def4d9claim (NEW, DEF4-D9 点,
family s)} が s=12..30 (28,434, 4 chunk) で engine H(s-3,X,s-12) とも
K3606 def3d9claim 正典とも 0 不一致。

→ K3606 V7 電池の C子 closure。DEF3-D9 縦還元の残 engine 依存は
B子 (DEF3-D7) のみ (A子は K3608, C子は本 kit)。C子は s>=13 で
発火 (s=12 は z=s-12=0 で C手が存在しない)。

## 依存ピン (sha256)

- engine.js: 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (K3513系, git blob 563e361f)
- claims_def3d8.js (K3608 正典): c3795722f63e6431499732c845766adaef66b71f6489012de363a7bdd518e6c6 (git blob cabc1900)
- claims_def3d9.js (K3606 正典): c45897b6e7d6edbedce0dbbec306b39985abcfaa4a18439ab4ef9dfca9879a17 (git blob c1c8981e)
- claims_def4d9.js (本レーン新規): (MANIFEST 参照)

## Status

CLAIM (機械検証済み予想、全称定理ではない)。DEF4-D9 法則 envelope
s<=34、V12 電池 envelope s<=30。11x11 空盤 UNKNOWN・verdicts
不消費・全 row adoption-pending scratch・WIN/LOSS adjudication は
chain owner 専権・check.py/build.py 未実行 (scheduled task, PC 到達不可)。

## NEXT

- DEF3-D7 (H(s-3,X,s-10), s>=10) 法則化 → V12 B子 closure かつ
  V11 A子 closure (両電池の残 engine 依存を同時に削る最高価値点)。
- DEF4-D7 (H(s-4,X,s-11)) 法則化 → DEF4-D8 の A子。
- DEF4-D10 再攻撃 (D8/D9 の構造知識を持参)。
