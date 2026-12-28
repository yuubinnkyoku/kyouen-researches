# DEF2-D6 法則 + V9-FULL 電池 (DEF2-D8 完全 claim-only 化) (0600z fast lane)

## 背景

K3609 の NEXT「DEF2-D6 (H(s-2,X,s-8), s>=8) 法則化 → V9 B子 closure」
に着手。本出版時点で DEF2-D6 が未着手であることを出版直前の最新 main
取得で確認 (最新 = K3609 f75f82b4 05:40Z)。

## 1. DEF2-D6 法則 (claims_def2d6.js)

deficit-2 D6 点 H(s-2, X, s-8)、s>=8、kappa=1 の完全クラス法則。
分類は K3593..K3609 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2},
j=#2s)。値関数は parp(s)=2 if s 奇 else 0 (DEF2 系列共通)。

法則 (デフォルトは parp(s)、例外はクラス×r で層別):

- **ones** (Y 空): → parp(s) (D7 の「→0」と違い parp のまま)。
- **m1**: r=0→0, r=1→1, r=2→0, r>=3 は m=2→0 (定義域 r>=6)・
  他 (m>=3) parp(s)。D7 とは r=0/1/2 の値が反転 (0/1/0)。
- **p2**: 全 r で parp(s) 一様 (D7 にあった j=2→1・r<=2→1 例外なし)。
- **p3**: r=1→1, r=2→0, 他 parp(s) (D7 の r=0→0・r=2→1 と違い
  r=1/r=2 の 1/0 層)。
- **mu5**: r=0→0, r=1→1, r=2→0, r>=3→parp(s)。
- **mu4**: mu5 と同一 (all-4s 例外なし)。
- **mu3** (n1/R 統合・p3 と同一法則): r=1→1, r=2→0, 他 parp(s)。
- **mu2**: r=0 は j=1→1 / j>=2 は R=[3]→1 (X=[3,2^j], 定義域
  j>=3)・他 parp(s)、r=1→parp(s), r=2→0, r>=3→parp(s)。

構造観察 (定理ではない): DEF2-D7 (K3609) と比較すると、mu5/mu4 の
「r=0/1/2 例外層 + r>=3 parp」骨格は共有するが値が反転
(D7: 1/0/1, D6: 0/1/0)。mu3 は D7・D6 とも n1/R 統合だが値層が
異なる (D7: r=2→1 他 parp, D6: r=1→1 r=2→0 他 parp)。
mu2 は D6 では j=1→1 と R=[3]→1 のみ例外で sig/mn ゲートなし
(D7 の j=1「mn=3∧sig奇」ゲート・j>=2 例外 {[3,3],[4]} は D6 では
消滅し形が変わる)。

## 2. 検証

- census s=8..24: 7,293 bad=0 (一発)
- OOS s=25..30: 21,291 bad=0 (node --max-old-space-size=6144 必須)
- far-OOS s=31..34: 37,644 bad=0 (1400族/chunk・chunk毎 fresh node・28 chunk)
- 計 66,228 族 engine bad=0 → envelope s<=34
- TAMPER 54/54 検出 (census s=8..30 in-process 再生成 28,584 族、
  node --max-old-space-size=6144 必要)
- 独立 Python xcheck (生再帰・独立ポート) s=8..24: 7,293 bad=0

## 3. V9-FULL 電池: DEF2-D8 縦還元の完全 claim-only 化 (本 kit の主成果)

def2d8 = mex{A子 def2d7claim (K3609 正典 547ed442), B子 def2d6claim
(NEW), C子 1^def3d8claim (K3608 正典 c3795722)} が s=10..30
(28,532, 4 chunk, s=10 edge は z=0 で C子なし) で engine
H(s-2,X,s-10) とも K3601 def2d8claim 正典 (299283c6) とも 0 不一致。

→ **DEF2-D8 縦還元の 3 子すべてが claim-only** (K3609 V8-FULL に
続く 2 本目の完全 chain)。K3601 (DEF2-D8)、K3608 (DEF3-D8)、
K3609 (DEF2-D7)、本 kit (DEF2-D6) の 4 独立法則が単一 mex で整合。
トップ点の engine は照合専用で、子計算に engine 依存ゼロ。

## 依存ピン (sha256)

- engine.js: 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (K3513系)
- claims_def2d6.js (本レーン新規): (MANIFEST 参照)
- claims_def2d7.js (K3609 正典): 547ed442ff6c75ce1d30ed8b6a91107202e39effe3870b7a5db52149a0038aee
- claims_def2d8.js (K3601 正典): 299283c62be93eac3ebdb66d801d9da30e353b3c4e1310da9d0f54d4576b5eae
- claims_def3d8.js (K3608 正典): c3795722f63e6431499732c845766adaef66b71f6489012de363a7bdd518e6c6

## Status

CLAIM (機械検証済み予想、全称定理ではない)。DEF2-D6 法則 envelope
s<=34、V9-FULL 電池 envelope s<=30。11x11 空盤 UNKNOWN・verdicts
不消費・全 row adoption-pending scratch・WIN/LOSS adjudication は
chain owner 専権・check.py/build.py 未実行 (scheduled task, PC 到達不可)。
