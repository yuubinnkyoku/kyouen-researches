---
id: K3593
title: "DEF1-D10 法則 (deficit-1 D10 点 H(s-1,X,s-11), s=sum(X)>=11, kappa=1) の完全クラス法則: r>=5→par(s) (例外 m1 m=2/m=4, p2 j=3, mu2a [3,2] r>=6→1), r=1..4 は par/0/1/0 型, r=0 はクラス構造則 (mu4: n4=1∨R=[5]∨(R=[]∧n4=3)→1 他 par; mu3n1: min(R)>=5∨R∈{[4,4],[5,4]}→1 他 par; mu3R: R∈{[5,4],[4,4,4],[6]}→par, R=[5]∧n3=2→1, 他 0; mu5: s偶∧5∈Y→2; mu2 系は (σ,j,minR) 表+特別R)。OFF0-D10 REDUCTION が3 claim のみで閉じる (V3': off0d10 = mex{off0d9claim A子, off0d8claim B子, 1^def1d10claim C子}, s=11..30 全 28,490 族で engine・off0d10claim 両方と 0 不一致) [K3592 未解決1 = K3590 未解決3 をクローズ]"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF1-D10 LAW (2026-12-28 0200z fast lane): kappa=1 residual game H(R;X;z) の deficit-1 D10 点 (s=sum(X)>=11, 値 H(s-1,X,s-11)) に完全クラス法則が存在する。分類は OFF0-D10 (K3590/K3592) と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖最小値クラス, j=最小値の重複数)。規則: (a) r>=5 → par(s)、例外 m1 の m=2→0/m=4→1、p2 の j=3→1、mu2a Y=[3,2] (r>=6 で定義域) →1。(b) r=1..4: ones/mu2ab/mu2R3/mu3R/mu4 は par,0,1,0; mu3n1 は 0,par,1,0; m1/mu5 は r<5 で r mod 2; p2/p3 は j 依存の短い表。(c) r=0: mu4 は n4=1→1, R=[5]→1, R=[]∧n4=3→1, 他 par(s); mu3n1 (Y=[R,3]) は min(R)>=5→1, R∈{[4,4],[5,4]}→1, 他 par(s); mu3R (Y=[R,3^n3], n3>=2) は R∈{[5,4],[4,4,4],[6]}→par(s) (tight-R 3族形は n3 パリティが s パリティと 1:1 同期するため K3592 tight-R 定式化と整合), R=[5]∧n3=2→1, 他 0; mu5 は (s 偶 ∧ 5∈Y)→2 他 0; mu2 系は (σ=sum(R) の偶奇, j, min(R)) による 3-ベクトル表 (r=0,1,2 index) + 特別 R ([3]:011, [4]:012, [5]:020 (mu2a, 全 j), [3,3]:012 (全 j), [4,3]:020 (j>=2), [5,4]:101 (j=1), [3,3,3]:020 (j>=2))。(d) mu3R r=1 の R=[4]→0 例外は OOS s=32 (n3=9, par(s)=2 と分離) で adjudicate 済み。VERIFICATION: census s=11..30 (28,490 族) + OOS s=31..34 (37,644 族) = 66,134 族 engine bad=0 (per-s プロセス; r=0 行は各 R に1つの s しかないため OOS は全て新規 R への一般化検証); V3' 電池 s=11..30 (28,490) で off0d10 再構成が engine・既存 off0d10claim 両方と 0 不一致 → OFF0-D10 還元の engine 依存 (C子) 解消、K3592 V3 の完全 claim-only 化; TAMPER 7 摂動全検出 (213/254/304/317/20/5/4); 独立 Python xcheck (生再帰 H + 法則の独立ポート) s=11..30 (28,490) 0 bad。STATUS: 全称定理ではなく機械検証済み予想 (エンベロープ s<=34, s>=35 は OOM)。NEXT: DEF1-D9 点 (A子)・DEF2-D10 点 (C子) の法則化で本法則に再帰的ショートカットを開く; D10-SLICE (k>=2) 法則 (K3592 未解決2)。"
---

# DEF1-D10 法則 + OFF0-D10 REDUCTION 完全 claim-only 化

K3592 の未解決1 (= K3590 未解決3)「C子 deficit-1 D10 点の法則化」を
クローズした (0200z fast lane)。

1. DEF1-D10 点 H(s-1,X,s-11) の完全クラス法則 (claims_def1.js)。
   A子は DEF1-D9 点・C子は DEF2-D10 点で既存 claim 不被覆のため、
   census s=11..30 (28,490 族) からの経験的抽出 → OOS s=31..34
   (37,644 族) で一般化検証、すべて bad=0。
2. V3': OFF0-D10 値が off0d9claim + off0d8claim + 1^def1d10claim
   のみで再構成可能 (s=11..30 全 28,490 族, engine・off0d10claim
   両方と 0 不一致)。OFF0-D10 還元は完全 claim-only になった。

## キット

`research/experiments/def1-d10-law-0200z-20261228/`
(claims_def1.js・census/oos/tamper/xcheck・output 証拠・
MANIFEST-sha256。engine pin 865b2f71)。

11x11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・check.py/build.py
未実行・PC 到達不可 (scheduled task)。
