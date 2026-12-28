---
id: K3596
title: "DEF1-D8 法則 (deficit-1 D8 点 H(s-1,X,s-9), s=sum(X)>=11, kappa=1) の完全クラス法則: ones→par(s), m1 は m=2→1 の例外+一般則 r∈{0,2}→0・r∈{1,3}→1・r>=4→par(s), p2 は r=0,1→0・r=2→2・r=3→1, p3 は r=0,1→par(s)・r=2→0・r=3→1, r>=4 は全域 par(s) 一様テール, mu5 は r%2, mu4 は r=0→par(s) 他 r%2, mu3n1 は r=0→1・r=1→par(s), mu3R は r=0 で非3部分=[4]→1 (唯一の例外族 [4,3^j] j>=3), mu2 は r=0: k=1→(minR=3:par(s), minR>=4:1)・k>=2→0, r=1: k=1→0・R=[3]→0・他 par(s), r=2→par(s), r=3→1。DEF1-D9 縦還元の A子が claim 化 (V4': def1d9 = mex{def1d8claim A子 NEW, engine B子 (DEF1-D7 点 of X∖1), engine C子 (deficit-2 D10 点)}, s=12..30 全 28,434 族で engine・def1d9claim 両方と 0 不一致)。C子ショートカット (H(s-2,X,s-11) ≟ def1d10claim) は否定済み (7,125/7,199 不一致, R 安定性なし)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF1-D8 LAW (2026-12-28 0200z fast lane): kappa=1 残差ゲーム H(R;X;z) の deficit-1 D8 点 (s=sum(X)>=11, 値 H(s-1,X,s-9)) に完全クラス法則が存在する。分類は K3593/K3594 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, k=#2s, minR=min(R))、値関数 par(s)=2 if s 偶 else 0。規則: (a) ones → par(s)。(b) m1 [m]: m=2 → 1 (全 r); 他は r∈{0,2}→0, r∈{1,3}→1, r>=4→par(s)。(c) p2: r=0,1→0; r=2→2; r=3→1; r>=4→par(s)。(d) p3: r=0,1→par(s); r=2→0; r=3→1; r>=4→par(s)。(e) r>=4 は他の全クラスでも par(s) (一様テール)。(f) mu5: r∈{0,2}→0, r∈{1,3}→1。mu4: r=0→par(s), r∈{1,3}→1, r=2→0。mu3n1: r=0→1, r=1→par(s), r=2→0, r=3→1。mu3R: r=0 は非3部分=[4]→1 (例外族 [4,3^j] j>=3 のみ) 他 par(s), r=1→par(s), r=2→0, r=3→1。(g) mu2: r=0 は k=1→(minR=3: par(s), minR>=4: 1), k>=2→0; r=1 は k=1→0, R=[3]→0, 他 par(s); r=2→par(s); r=3→1。D9/D10/OFF0-D7 より著しく単純 (mu2 r=0 が k と minR のみ、mu3R 例外が 1 族)。VERIFICATION: census s=11..24 (7,199 族) + OOS s=25..30 (21,291 族) = 28,490 族 engine bad=0; V4' 電池 s=12..30 (28,434 族) で DEF1-D9 縦還元 (A子 def1d8claim NEW, B子 engine H(s-2,X∖1,s-9)=DEF1-D7 点 of X∖1, C子 engine 1^H(s-2,X,s-11)=deficit-2 D10 点) が engine・既存 def1d9claim 両方と 0 不一致 → A子 engine 依存を解消; C子ショートカット H(s-2,X,s-11)=def1d10claim(s,X) は否定 (7,125/7,199 不一致, R を 1 減ると値が変わる); TAMPER 7 摂動全検出 (14/14/5/260/4/364/7); 独立 Python xcheck (生再帰 Hraw + 法則の独立ポート) s=11..30 (28,490) 0 bad。STATUS: 全称定理ではなく機械検証済み予想 (エンベロープ s<=30)。NEXT: DEF1-D7 点 H(s-1,X,s-8) の法則化 (B子の claim 化) と deficit-2 D10 点 H(s-2,X,s-11) の法則化 (C子) で DEF1-D9 縦還元が完全 claim-only 化する。"
---

# DEF1-D8 法則 + DEF1-D9 縦還元の A子 claim 化

K3595 の NEXT「DEF1-D8 法則化」をクローズした (0200z fast lane)。

1. DEF1-D8 点 H(s-1,X,s-9) の完全クラス法則 (claims_def1d8.js)。
   census s=11..24 (7,199 族) から抽出 → OOS s=25..30 (21,291 族) で
   一般化検証、すべて bad=0。D9/D10/OFF0-D7 のどれより単純な構造。
2. V4': DEF1-D9 値が def1d8claim (A子) + engine B子 + engine C子で
   再構成可能 (s=12..30 全 28,434 族, engine・def1d9claim 両方と
   0 不一致)。DEF1-D9 縦還元の A子が claim 化。
3. C子ショートカットの否定: H(s-2,X,s-11) ≠ def1d10claim(s,X)
   (7,125/7,199)。deficit-2 点は独立法則化が必要。
4. 独立 Python xcheck s=11..30 28,490 族 0 bad、TAMPER 7/7 検出。

## キット

`research/experiments/def1-d8-law-0200z-20261228/`
(claims_def1d8.js・census/oos/verify_v4prime_d9/tamper/xcheck・output 証拠・
MANIFEST-sha256。engine pin 865b2f71)。

11x11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS 判定は chain owner 専権。
