# DEF4-D8 法則 + V11 電池 (DEF3-D8 縦還元 C子 closure) (0620z fast lane)

## 背景

DEF4 系列初の法則化。DEF4-D10 は 0536z レーンで mu2 r∈{0,1,2} が
R 依存かつ非圧縮と判明し DEF2-D7 へ pivot した前例があり、今回は
D8/D9 レベルから着手した。本出版時点で DEF4-D8 が未着手であることを
出版直前の最新 main 取得で確認 (最新 = K3612 e59ee1e5 06:16Z)。

DEFκ-D 点の定義 (実装が SSOT): DEFκ-D = H(s-κ, X, s-(D+κ))。
DEF4-D8 は H(s-4, X, s-12)、s=sum(X)>=12。

## 1. DEF4-D8 法則 (claims_def4d8.js)

分類は K3593..K3612 と同一 (r=#1s, Y=X∖1s, mu=min(Y),
R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R) 偶奇)。
値関数は parp(s)=2 if s 奇 else 0 (DEF2 系列と同一。deficit 偶奇
交替 DEF2=parp, DEF3=par (K3608) の延長で DEF4=parp が D8 レベルで
成立)。

法則 (デフォルトは parp(s)、例外はクラス×r で層別):

- **ones** (Y 空): → parp(s) (純デフォルト)。
- **m1**: r∈{0,2}→0, r∈{1,3}→1, m=2→1, 他 parp(s)。
- **p2**: r=3→1, 他 parp(s)。
- **p3**: r=2→0, r=3→1, 他 parp(s)。
- **mu5**: r∈{0,2}→0, r∈{1,3}→1, 他 parp(s)。
- **mu4**: r∈{1,3}→1, r=2→0, 他 (r=0, r>=4) parp(s)。
- **mu3n1**: r=0→1, r=2→0, r=3→1, 他 (r=1, r>=4) parp(s)。
- **mu3R** (n3>=2): r=0 は非3部品=[4]→1 (定義域 s>=12 では
  X=[4,3^n3] から n3>=3 が自動成立)・他 parp(s), r=2→0, r=3→1,
  他 (r=1, r>=4) parp(s)。
- **mu2**: r=0 は j=1 で mn=3→parp(s)・mn>=4→1、j>=2 は
  sum(R)=2|R|+3→2・他 0、r=1 は j=1→0・j>=2→parp(s)、r=2→parp(s)、
  r=3→1、r>=4→parp(s)。

構造観察 (定理ではない): デフォルト層「r∈{0,2}→0, r∈{1,3}→1,
r>=4→parp」は DEF2-D8 (K3601) と同一骨格で、値関数も同一 (parp)。
偶数 deficit (DEF2, DEF4) が parp、奇数 deficit (DEF3) が par という
deficit 偶奇交替が D8 レベルで 3 点目として確認。mu2 r=0 j>=2 の
tight 集合 {[5],[4,3],[3,3,3]} (sum(R)=2|R|+3) は DEF2-D8 (K3601)・
DEF3-D10 (K3605) と同一の集合が値 2 の例外として出現。
mu3R r=0 の非3部品=[4] 例外は DEF2-D8 (K3601)・DEF3-D8 (K3608) の
R=[4] 例外と同型。

## 2. 検証

- census s=12..24: 7,143 bad=0
- OOS s=25..30: 21,291 bad=0
- far-OOS s=31..34: 37,644 bad=0 (1500族/chunk・chunk毎 fresh node・
  27 chunk, --max-old-space-size=1536)
- 計 66,078 族 engine bad=0 → envelope s<=34
- TAMPER 28/28 検出
- 独立 Python xcheck (生再帰・独立ポート) s=12..24: 7,143
  badClaim=0 badEngineVsJS=0 (JS engine census dump とも値一致、
  三重検証)

## 3. V11 電池: DEF3-D8 縦還元の C子 closure

def3d8 = mex{A子 engine H(s-4, X', s-11) (DEF3-D7 点, family s-1,
トークン手 x→x-1), B子 engine H(s-4, X∖1, s-10) (DEF3-D6 点,
family s-1, 1除去手), C子 1^def4d8claim (NEW, DEF4-D8 点,
family s)} が s=12..30 (28,434, 4 chunk) で engine H(s-3,X,s-11) とも
K3608 def3d8claim 正典とも 0 不一致。

→ K3608 V9 電池の C子 closure。DEF3-D8 縦還元の残 engine 依存は
A子 (DEF3-D7)・B子 (DEF3-D6) のみ。C子の発火条件は親の z=s-11>=1
すなわち s>=12 (s=13 にゲートすると s=12 で 22 bad が出る。
z>=1 でのゲートが正しい)。

## 依存ピン (sha256)

- engine.js: 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (K3513系, git blob 563e361f)
- claims_def3d8.js (K3608 正典): c3795722f63e6431499732c845766adaef66b71f6489012de363a7bdd518e6c6 (git blob cabc1900)
- claims_def4d8.js (本レーン新規): (MANIFEST 参照)

## Status

CLAIM (機械検証済み予想、全称定理ではない)。DEF4-D8 法則 envelope
s<=34、V11 電池 envelope s<=30。11x11 空盤 UNKNOWN・verdicts
不消費・全 row adoption-pending scratch・WIN/LOSS adjudication は
chain owner 専権・check.py/build.py 未実行 (scheduled task, PC 到達不可)。

## NEXT

- DEF3-D7 (H(s-3,X,s-10), s>=10) 法則化 → V11 A子 closure かつ
  V12 B子 closure (両電池の残 engine 依存を同時に削る最高価値点)。
- DEF4-D9 (本日の姉妹 kit) の A子に当たる DEF4-D7 (H(s-4,X,s-11))
  法則化。
- DEF4-D10 再攻撃 (D8/D9 の構造知識を持参)。
