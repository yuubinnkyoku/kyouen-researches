---
id: K3595
title: "OFF0-D7 法則 (surplus-0 D7 点 H(s,X,s-7), s=sum(X)>=1, kappa=1) の完全クラス法則: ones は s∈{1,3}→1, r>=3 は一様テール ({2,1^3}, {3,1^r}, {2,2,1^r} → 1, 他 cP(s)=2 if s 奇), m1 は m=2 (r<=3→r%2)・m=4 (r<=1→r%2)・m=6 (r=0→0) の小例外+一般則 r∈{0,2}→1・r=1→0, p2 は r=0 で j∈{2,3}→0, p3 は r=0→0・r=1 で j=2→0 他 cP(s), mu4 と mu5 が同一則 (r∈{0,2}→1, r=1→0), mu3n1 と mu3R が同一則 (r=2→1, r∈{0,1}→cP(s)), mu2 は r=0 で mu2a/mu2ab/mu2R3 の 3 形 (m=4→0, k=1∧minR>=4→0, R=[3,3]→0 など), r=1 で {3,2,1},{4,2,1}→cP(s) 他 1, r=2→1。OFF0-D9 REDUCTION が完全 claim-only 化 (V3''': off0d9 = mex{off0d8claim A子, off0d7claim B子 NEW, 1^def1d9claim C子}, s=12..30 全 28,434 族で engine・off0d9claim 両方と 0 不一致) [K3594 NEXT をクローズ、OFF0-D9 縦還元の engine 依存ゼロ]"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "OFF0-D7 LAW (2026-12-28 0200z fast lane): kappa=1 残差ゲーム H(R;X;z) の surplus-0 D7 点 (s=sum(X)>=1, 値 H(s,X,s-7)) に完全クラス法則が存在する。分類は K3593/K3594 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, k=#2s, minR=min(R)) が、値関数は cP(s)=2 if s 奇 else 0 (D9/D10 の par(s) と逆符号)。規則: (a) ones: s∈{1,3}→1 他 0。(b) r>=3 一様テール: {2,1^3}・Y=[3] (m1 m=3)・Y=[2,2] (p2 j=2) → 1, 他全クラス cP(s) (r 偶奇分岐なし。m=2 は r=3 のみ例外で r>=4 から cP(s))。(c) m1 [m]: m=2: r<=3→r%2; m=4: r<=1→r%2; m=6: r=0→0; 一般 r∈{0,2}→1, r=1→0。(d) p2: r=0 は j∈{2,3}→0 他 1, r∈{1,2}→1。(e) p3: r=0→0, r=1 は j=2→0 他 cP(s), r=2→1。(f) mu4 と mu5 が同一則 (r∈{0,2}→1, r=1→0)、mu3n1 と mu3R が同一則 (r=2→1, r∈{0,1}→cP(s)) で、D9/D10 にあった mu3n1/mu3R・mu4/mu5 の分裂がここでは融合。(g) mu2: r=2→1; r=1 は {3,2,1},{4,2,1}→cP(s) 他 1; r=0 は mu2a [m,k]: m=4→0 (全 k), k=1∧m>=5→0, m=3∧k=2→0, 他 1 / mu2ab [a,b,k]: R=[3,3]→0 (全 k), k=1: b=3→cP(s) b>=4→0, k>=2→1 / mu2R3: k=1: minR=3→cP(s) minR>=4→0, k>=2→1。VERIFICATION: census s=1..24 (7,337 族) + OOS s=25..30 (21,291 族) = 28,628 族 engine bad=0 (per-s プロセス); V3''' 電池 s=12..30 (28,434 族) で OFF0-D9 完全 claim-only 再構成 (A子 off0d8claim envelope s<=30, B子 off0d7claim NEW, C子 1^def1d9claim) が engine・既存 off0d9claim 両方と 0 不一致 → OFF0-D9 縦還元から engine 依存が完全消滅 (B子呼び出しは s-1<=29 で法則 envelope 内); TAMPER 7 摂動全検出 (24/1/19/11/94/715/10); 独立 Python xcheck (生再帰 Hraw + 法則の独立ポート) s=1..30 (28,628) 0 bad。STATUS: 全称定理ではなく機械検証済み予想 (エンベロープ s<=30)。d7-slice-1937z キットの d7claim は k>=1 スライス則 (k=0 は 2,635/7,337 bad で適用範囲外) で、本法則は surplus-0 (kappa=1) 全域を初めて法則化。NEXT: OFF0-D8 自身の縦還元の B子を off0d7claim で置換する独立確認, DEF1-D8・DEF1-D7 法則化で DEF1-D9 の縦還元。"
---

# OFF0-D7 法則 + OFF0-D9 REDUCTION 完全 claim-only 化

K3594 の NEXT「OFF0-D7 (H(s,X,s-7)) 法則化で OFF0-D9 還元を完全
claim-only 化」をクローズした (0200z fast lane)。

1. OFF0-D7 点 H(s,X,s-7) の完全クラス法則 (claims_off0d7.js)。
   census s=1..24 (7,337 族) から抽出 → OOS s=25..30 (21,291 族) で
   一般化検証、すべて bad=0。mu4/mu5・mu3n1/mu3R が融合し、r>=3 は
   例外 3 族を除き一様に cP(s)。
2. V3''': OFF0-D9 値が off0d8claim (A子) + off0d7claim (B子 NEW) +
   1^def1d9claim (C子) の完全 claim-only mex で再構成可能
   (s=12..30 全 28,434 族, engine・off0d9claim 両方と 0 不一致)。
   OFF0-D9 縦還元の engine 依存がゼロになった。
3. 独立 Python xcheck (生再帰 + 法則の独立ポート) s=1..30
   28,628 族 0 bad、TAMPER 7/7 検出。

## キット

`research/experiments/off0-d7-law-0200z-20261228/`
(claims_off0d7.js・census/oos/verify_v3d9full/tamper/xcheck・output 証拠・
MANIFEST-sha256。engine pin 865b2f71)。

11x11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS 判定は chain owner 専権。
