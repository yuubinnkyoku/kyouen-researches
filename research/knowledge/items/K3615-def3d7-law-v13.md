---
id: K3615
title: "DEF3-D7 法則 (deficit-3 D7 点 H(s-3,X,s-10), s=sum(X)>=10, kappa=1) の完全クラス法則: ones→0 一様 (DEF2 系と違い非デフォルト)、m1 は m=2→par(s)・m=3→1 (固有特異点)・m>=4 は r=0→1/r=1→0/r=2→1/r>=3→par(s)、p2 は j=2→1 (定義域 r>=6)・j>=3 は r<=2→1 他→par(s)、p3 は r=0→0・r=2→1・他→par(s)、mu4/mu5 同一法則 (r=0→1・r=1→0・r=2→1・r>=3→par(s))、mu3 (n1・R) 同一法則 (r=2→1・他→par(s))、mu2 は r∈{1,2}→1・r>=3→par(s)・r=0 は j=#2s 分岐 (j=1: mn=3∧s偶→2 他→0、j>=2: R=[3,3] or [4]→2 他→1)。V11-FULL 電池で DEF2-D7 が 3 本目の完全 claim-only chain (def2d7 = mex{def2d6claim K3611, def2d5claim K3612, 1^def3d7claim NEW}, s=9..30 28,562 族で engine・K3609 正典と 0 不一致)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF3-D7 LAW + V11-FULL (2026-12-28 0630z fast lane): deficit-3 D7 点 H(s-3, X, s-10) (s>=10, kappa=1) に完全クラス法則が存在する。分類記法は K3593..K3612 と同一 (X 降順、r=#1s, Y=X∖1s, mu=min(Y), R=Y∖2s, j=#2s, mn=min(R))。値関数は DEF3 系偶奇反転 par(s)=2 if s 偶 else 0。法則: (a) ones→0 一様 (DEF2-D5/D6/D8 と違いデフォルト層でない)。(b) m1: m=2→par(s) (定義域 r>=8)、m=3→1 (定義域 r>=7、DEF3-D7 固有特異点)、m>=4 は r=0→1・r=1→0・r=2→1・r>=3→par(s)。(c) p2 (j>=2): j=2→1 (定義域 r>=6)、j>=3 は r<=2→1・r>=3→par(s) (r=3 は s 奇のみ出現で 0=par と区別不能、par 実装)。(d) p3: r=0→0・r=2→1・他→par(s)。(e) mu4/mu5 同一: r=0→1・r=1→0・r=2→1・r>=3→par(s)。(f) mu3n1/mu3R 同一: r=2→1・他→par(s)。(g) mu2 (mixed): r∈{1,2}→1・r>=3→par(s)・r=0 は j 分岐: j=1 は mn=3∧s偶→2 他→0 (mn>=4 は s 偶でも 0)、j>=2 は R=[3,3] または R=[4]→2 他→1 (census s=10..24 の (j,R-shape) 全ダンプで例外はこの 2 形状のみと確定)。VERIFICATION: census s=10..24 (7,241) + OOS s=25..30 (21,291, --max-old-space-size=6144 必須) + far-OOS s=31..34 (37,644, 1400族/chunk fresh node 28 chunk) = 66,176 族 engine bad=0 → envelope s<=34; TAMPER 41/41 検出 (in-process census s=10..30 28,532 行、mu2 r=0 の j 分岐・R=[3,3]/R=[4] 例外も単独ミューテーションで検出); 独立 Python xcheck (生再帰・独立ポート) s=10..24: 7,241 bad=0。V11-FULL 電池: def2d7 = mex{A子 def2d6claim (K3611 正典 cc24e2a5), B子 def2d5claim (K3612 正典 359d4d11), C子 1^def3d7claim (NEW)} が s=9..30 (28,562, 4 chunk, s=9 edge は z=0 で C子なし) で engine H(s-2,X,s-9) とも K3609 def2d7claim 正典 (547ed442) とも 0 不一致 → K3609+K3611+K3612+NEW の 4 独立法則が単一 mex で整合、DEF2-D7 が DEF2-D8 (V9-FULL) に次ぐ 3 本目の完全 claim-only chain。子構造は K3605 corrigendum パターンを再確認 (A子=同 deficit D-1 family s-1 z 不変・B子=同 deficit D-2 family s-1 z+1・C子=deficit+1 同 D family s z-1 1^付き)。構造観察 (定理ではない): DEF3 系は par(s)=偶で 2 (DEF2 系 parp と偶奇反転)、D8→D7 と d を下げると mu2 r=0 に j 分岐・R-shape 例外が出現し複雑化 (DEF2 系 D5→D6→D7 単調性と同傾向)。STATUS: 全称定理ではなく機械検証済み予想 (DEF3-D7 法則 envelope s<=34, V11-FULL 電池 envelope s<=30)。NEXT: DEF2-D4 (H(s-2,X,s-6), s>=6) 法則化 → V10 B子 closure、DEF3-D6 (H(s-3,X,s-9), s>=9) 法則化 → V10 C子 closure → DEF2-D6 が 4 本目の完全 claim-only chain、DEF3-D7 far-OOS s=35..37、K3613/K3614 (DEF4-D8/D9) との縦方向整合照合 (def4d8/def4d9 の子に def3d7 が現れるか)。"
---

# DEF3-D7 法則 + V11-FULL 電池 (DEF2-D7 完全 claim-only chain 化)

K3612 の NEXT「DEF3-D7 法則化 → DEF2-D7 の C子 closure」を
クローズした (0630z fast lane)。出版直前の最新 main で DEF3-D7 が
未着手であることを確認 (K3613/K3614 は 0620z lane の DEF4-D8/D9 が
使用済みのため K3615 として出版)。
kit: `research/experiments/def3d7-law-v13-0630z-20261228/`。

## 1. DEF3-D7 法則 (claims_def3d7.js)

deficit-3 D7 点 H(s-3, X, s-10)、s>=10、kappa=1 の完全クラス法則。
値関数は DEF3 系の偶奇反転 par(s)。mu2 r=0 が最後の未確定部分で、
(j, R-shape) 全ダンプで j=1「mn=3∧s偶」・j>=2「R=[3,3] or [4]」
に確定。m1 の m=3→1 は DEF3-D7 固有の特異点。
詳細は kit の report_def3d7_v13.md。

## 2. 検証

- census s=10..24: 7,241 bad=0 / OOS s=25..30: 21,291 bad=0 /
  far-OOS s=31..34: 37,644 bad=0 (28 chunk) → envelope s<=34
  (合計 66,176 族)
- TAMPER 41/41 検出・独立 Python xcheck 7,241 bad=0

## 3. V11-FULL 電池: DEF2-D7 が 3 本目の完全 claim-only chain

def2d7 = mex{A子 def2d6claim, B子 def2d5claim, C子 1^def3d7claim}
が s=9..30 (28,562) で engine・K3609 正典の両方と 0 不一致。
K3609+K3611+K3612+本 NEW の 4 独立法則が単一 mex で整合。
完全 claim-only chain は DEF2-D8 (V9-FULL) に次ぎ 3 本目。

## 4. 観察

DEF3 系は par(s) 偶奇反転。D8→D7 で mu2 r=0 が j 分岐・
R-shape 例外を獲得し複雑化 (DEF2 系と同傾向)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
