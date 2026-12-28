# DEF2-D5 法則 + V10 電池 (DEF2-D6 A子 claim 化) (0615z fast lane)

## 背景

K3611 の NEXT「DEF2-D5 (H(s-2,X,s-7), s>=7) 法則化 → V10 A子 closure」
に着手。本出版時点で DEF2-D5 が未着手であることを出版直前の最新 main
取得で確認。

## 1. DEF2-D5 法則 (claims_def2d5.js)

deficit-2 D5 点 H(s-2, X, s-7)、s>=7、kappa=1 の完全クラス法則。
DEF2-D6/D7 と同じ分類記法 (r=#1s, Y=X∖1s, mu=min(Y), j=#2s) で
書けるが、**D6/D7 に比べて法則が劇的に単純化**する:

- デフォルト層: r=1 → 0、他 (r=0, r>=2) → 1。
- ones → 1 (デフォルト層と同一、r=s>=7 なので例外不要)。
- m1: m=3 → parp(s) (定義域 r>=4)、他はデフォルト層。
- p2 (all-2s, j>=2): j=2 → parp(s) (定義域 r>=3)、j>=3 は
  r∈{0,1} → parp(s)、r>=2 → 1。
- mu2 (mixed, min=2): r∈{0,1} → parp(s)、r>=2 → 1。
- **p3 / mu5 / mu4 / mu3 (n1・R) はすべてデフォルト層に統合**
  (D6/D7 にあった mu3n1/mu3R の分離・mu4/mu5 の r 例外層が消滅)。

parp(s)=2 if s 奇 else 0 は m1(m=3)・p2・mu2 の「小パーツ例外層」に
のみ残る。mu2 の sig/mn ゲート (D7) や R=[3] 例外 (D6) も消滅し、
r∈{0,1} の parp(s) 一層のみ。

構造観察 (定理ではない): D5→D6→D7 と d を上げると法則は
単調に複雑化 (D5: クラス統合、D6: mu3n1/R 統合+mu2 R=[3] 例外、
D7: mu3n1/R 統合+mu2 mn/sig ゲート+{[3,3],[4]} 例外)。
デフォルト値も 1/0 二値 (D5) → parp(s) (D6/D7) へ変化。

## 2. 検証

- census s=7..24: 7,308 bad=0 (一発)
- OOS s=25..30: 21,291 bad=0 (node --max-old-space-size=6144 必須)
- far-OOS s=31..34: 37,644 bad=0 (1400族/chunk・chunk毎 fresh node・28 chunk)
- 計 66,243 族 engine bad=0 → envelope s<=34
- TAMPER 25/25 検出 (census s=7..30 in-process 再生成 28,599 族、
  node --max-old-space-size=6144 必要)
- 独立 Python xcheck (生再帰・独立ポート) s=7..24: 7,308 bad=0

## 3. V10 電池: DEF2-D6 縦還元の A 子 claim 化

def2d6 = mex{A子 def2d5claim (NEW), B子 engine (DEF2-D4, 未法則化),
C子 1^engine (DEF3-D6, 未法則化)} が s=8..30 (28,584, 4 chunk,
s=8 edge は z=0 で C子なし) で engine H(s-2,X,s-8) とも K3611
def2d6claim 正典 (cc24e2a5) とも 0 不一致。
→ DEF2-D6 の A子 claim-only (残 engine 依存: B子 DEF2-D4(s-1)・
C子 DEF3-D6(s))。子構造は K3605 corrigendum パターン
「A子=同 deficit D-1・B子=同 deficit D-2・C子=deficit+1 同 D」。

## 依存ピン (sha256)

- engine.js: 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (K3513系)
- claims_def2d5.js (本レーン新規): (MANIFEST 参照)
- claims_def2d6.js (K3611 正典): cc24e2a55f34b9655b9b75e0a4bed5b2abc6cb89cd33d5434af425b46e56abb4

## Status

CLAIM (機械検証済み予想、全称定理ではない)。DEF2-D5 法則 envelope
s<=34、V10 電池 envelope s<=30。11x11 空盤 UNKNOWN・verdicts
不消費・全 row adoption-pending scratch・WIN/LOSS adjudication は
chain owner 専権・check.py/build.py 未実行 (scheduled task, PC 到達不可)。
