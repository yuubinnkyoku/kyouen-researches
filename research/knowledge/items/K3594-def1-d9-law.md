---
id: K3594
title: "DEF1-D9 法則 (deficit-1 D9 点 H(s-1,X,s-10), s=sum(X)>=11, kappa=1) の完全クラス法則: ones→1, m1/p2/p3/mu5 は小 r の 0/1 表+大 r 例外族 (m1 {3,1^r} r>=8, p2 {2,2,1^r} r>=7), mu4/mu3n1/mu3R/mu2 は r=0 で minR・特別族の par(s) 則, r=2,3 は par/par・1/0, r>=4 → 1 がほぼ全域。mu2 は k (#2s) と minR のみで D10 の (σ,j,minR) 表より単純。OFF0-D9 REDUCTION の C子が claim 化 (V3'': off0d9 = mex{off0d8claim A子, engine B子 (OFF0-D7 未整備), 1^def1d9claim C子}, s=12..30 全 28,434 族で engine・off0d9claim 両方と 0 不一致) [K3593 NEXT の前半をクローズ]"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF1-D9 LAW (2026-12-28 0200z fast lane): kappa=1 residual game H(R;X;z) の deficit-1 D9 点 (s=sum(X)>=11, 値 H(s-1,X,s-10)) に完全クラス法則が存在する。分類は K3593 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, k=#2s, minR=min(R), par(s)=2 if s 偶 else 0)。規則: (a) ones → 1。(b) m1 [m]: r∈{1,3}→0, m=3∧r>=8→0, 他 1。p2 (j 個の 2): r∈{1,2,3}→0, j=2∧r>=7→0, 他 1。p3: r=3→0 他 1。mu5 (min>=5): r∈{1,3}→0 他 1。(c) mu4 (min=4): r=0 は全部品 4→0 他 par(s), r=1 par(s), r=2 1, r=3 0, r>=4 1。mu3n1 (3 が 1 個): r=0 は 4∈Y→par(s) 他 0, r=3 0, 他 1。mu3R (3 が >=2 個): r=0 は非 3 部分が [5] または [4,4]→par(s) 他 1, r=3 0, 他 1。(d) mu2 (min=2): r=0 は k=1→(minR=3:1, minR=4:par(s), minR>=5:0), k>=2→1; r=1 は k=1→1, R=[4]→1, R=[3,3]→1, 他 par(s); r=2,3 は par(s); r>=4 1。大域則 r>=4→1 の例外は m1 {3,1^r} と p2 {2,2,1^r} の 2 族のみ。K3593 にあった mu2 の (σ,j,minR) 3-ベクトル表は D9 では k と minR の 2 変数に崩壊。VERIFICATION: census s=11..30 (28,490 族) + OOS s=31..34 (37,644 族) = 66,134 族 engine bad=0 (per-s プロセス); V3'' 電池 s=12..30 (28,434 族) で OFF0-D9 再構成 (A子 off0d8claim, C子 1^def1d9claim, B子のみ engine) が engine・既存 off0d9claim 両方と 0 不一致 → OFF0-D9 還元の C子 engine 依存を解消、残る engine 依存は B子 (OFF0-D7) のみ; TAMPER 7 摂動全検出 (1/1/5/116/2/10/320); 独立 Python xcheck (生再帰 H + 法則の独立ポート) s=11..30 (28,490) 0 bad。STATUS: 全称定理ではなく機械検証済み予想 (エンベロープ s<=34, s>=35 は OOM)。NEXT: OFF0-D7 (H(s,X,s-7)) 法則化で OFF0-D9 還元を完全 claim-only 化 (d7claim は k>=1 スライス則で k=0 は 2,635/7,337 bad の適用範囲外); DEF1-D8・DEF1-D7・DEF2-D9 法則化で DEF1-D9 自身の縦還元。"
---

# DEF1-D9 法則 + OFF0-D9 REDUCTION の C子 claim 化

K3593 の NEXT「DEF1-D9 点 (A子) の法則化」をクローズした (0200z fast lane)。

1. DEF1-D9 点 H(s-1,X,s-10) の完全クラス法則 (claims_def1d9.js)。
   census s=11..30 (28,490 族) から抽出 → OOS s=31..34 (37,644 族)
   で一般化検証、すべて bad=0。D10 (K3593) より構造が単純で、
   mu2 系は k (#2s) と minR のみで決まる。
2. V3'': OFF0-D9 値が off0d8claim (A子) + 1^def1d9claim (C子) +
   engine B子 (OFF0-D7, 法則未整備) で再構成可能 (s=12..30 全 28,434
   族, engine・off0d9claim 両方と 0 不一致)。OFF0-D9 還元の C子が
   claim 化され、engine 依存は B子のみが残った。

## キット

`research/experiments/def1-d9-law-0200z-20261228/`
(claims_def1d9.js・census/oos/verify_v3d9/tamper/xcheck・output 証拠・
MANIFEST-sha256。engine pin 865b2f71)。

11x11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・check.py/build.py
未実行・PC 到達不可 (scheduled task)。
