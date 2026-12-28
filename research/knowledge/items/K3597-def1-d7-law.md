---
id: K3597
title: "DEF1-D7 法則 (deficit-1 D7 点 H(s-1,X,s-8), s=sum(X)>=11, kappa=1) の完全クラス法則: ones→0 (D8 の par(s) と違い定数), m1 は m=3→1 の例外+一般則 r∈{0,2}→1・r=1→0・r>=3→par(s), p2 は j=2→1・r<=2→1・r>=3→par(s), p3 は r=0→0・r=1→par(s)・r=2→1・r>=3→par(s), mu4/mu5 同一則 r∈{0,2}→1・r=1→0・r>=3→par(s), mu3n1/mu3R 同一則 r=2→1・他 par(s), mu2 は r=0: k=1→(minR=3:par(s), minR>=4:0)・k>=2→(R=[4] or R=[3,3]→par(s), 他1), r=1,2→1, r>=3→par(s)。DEF1-D9 縦還元の B子が claim 化 (V4'': def1d9 = mex{def1d8claim A子, def1d7claim B子 NEW, engine C子 (deficit-2 D10 点)}, s=12..30 全 28,434 族で engine・def1d9claim 両方と 0 不一致)。残る engine 依存は C子のみ"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF1-D7 LAW (2026-12-28 0200z fast lane): kappa=1 残差ゲーム H(R;X;z) の deficit-1 D7 点 (s=sum(X)>=11, 値 H(s-1,X,s-8)) に完全クラス法則が存在する。分類は K3593..K3596 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, k=#2s, minR=min(R))、値関数 par(s)=2 if s 偶 else 0。規則: (a) ones → 0 (D8 の par(s) と異なる)。(b) m1 [m]: m=3 → 1 (全 r, in-domain r>=8); 他は r∈{0,2}→1, r=1→0, r>=3→par(s)。(c) p2: j=2→1, 他 r<=2→1, r>=3→par(s)。(d) p3: r=0→0, r=1→par(s), r=2→1, r>=3→par(s)。(e) mu4/mu5 同一則: r∈{0,2}→1, r=1→0, r>=3→par(s)。(f) mu3n1/mu3R 同一則: r=2→1, 他 par(s)。(g) mu2: r=0 は k=1→(minR=3: par(s), minR>=4: 0), k>=2→(R=[4] or R=[3,3]→par(s), 他 1) — 例外族 {4,2^k} と {3,3,2^k} は s 常時偶なので par(s)=2; r=1,2→1; r>=3→par(s)。D8 に続き mu3n1/mu3R 同一・mu4/mu5 同一。VERIFICATION: census s=11..24 (7,199 族) + OOS s=25..30 (21,291 族) = 28,490 族 engine bad=0; V4'' 電池 s=12..30 (28,434 族) で DEF1-D9 縦還元 (A子 def1d8claim K3596, B子 def1d7claim NEW, C子 engine 1^H(s-2,X,s-11)=deficit-2 D10 点) が engine・既存 def1d9claim 両方と 0 不一致 → B子 engine 依存を解消、残る engine 依存は C子のみ; TAMPER 7 摂動全検出 (14/14/5/604/184/203/7); 独立 Python xcheck (生再帰 Hraw + 法則の独立ポート) s=11..30 (28,490) 0 bad。STATUS: 全称定理ではなく機械検証済み予想 (エンベロープ s<=30)。NEXT: deficit-2 D10 点 H(s-2,X,s-11) の法則化 (C子) で DEF1-D9 縦還元が完全 claim-only 化する。C子ショートカット (H(s-2,X,s-11)=def1d10claim) は K3596 で否定済み (7,125/7,199 不一致)。"
---

# DEF1-D7 法則 + DEF1-D9 縦還元の B子 claim 化

K3596 (DEF1-D8) の NEXT「DEF1-D7 点法則化 (B子)」をクローズした
(0200z fast lane)。

1. DEF1-D7 点 H(s-1,X,s-8) の完全クラス法則 (claims_def1d7.js)。
   census s=11..24 (7,199 族) から抽出 → OOS s=25..30 (21,291 族) で
   一般化検証、すべて bad=0。
2. V4'': DEF1-D9 値が def1d8claim (A子) + def1d7claim (B子) +
   engine C子で再構成可能 (s=12..30 全 28,434 族, engine・
   def1d9claim 両方と 0 不一致)。DEF1-D9 縦還元の A子・B子が
   両方 claim-only になった。残る engine 依存は C子
   (deficit-2 D10 点) のみ。
3. 独立 Python xcheck s=11..30 28,490 族 0 bad、TAMPER 7/7 検出。

## キット

`research/experiments/def1-d7-law-0200z-20261228/`
(claims_def1d7.js・census/oos/verify_v4dprime_d9/tamper/xcheck・
output 証拠・MANIFEST-sha256。engine pin 865b2f71)。

11x11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS 判定は chain owner 専権。
