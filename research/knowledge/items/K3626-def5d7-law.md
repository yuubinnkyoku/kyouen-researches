---
id: K3626
title: "DEF5-D7 法則 (deficit-5 D7 点 H(s-5,X,s-12), s=sum(X)>=12) の完全クラス法則: 値関数 par(s) (DEF5=par は D7 でも不変)。クラス・r 層骨格は DEF4-D7 (K3619) と完全同一で値関数のみ parp→par 反転 (K3616 の交差κパターンの κ=5 インスタンス)。ones→0 一様、m1 は m=3→1 特異点 (D7 でκ非依存・3κ目) + m=2/m>=4 は r=0/1/2→1/0/1 + r>=3→par (m=2 は D7 では非特異・DEF5-D8 と相違)、p2 は j=2→1 + j>=3 r<=2→1/r>=3→par、p3 は r=0→0/r=2→1/他 par、mu4/mu5 統一 r=0/1/2→1/0/1 + r>=3→par、mu3 (n1+R 統一・R=[4] 例外なし) は r=2→1/他 par、mu2 は r=1,2→1 + r>=3→par + r=0 は j=1: mn=3&s偶→2/他 0、j>=2: tight {[4],[3,3]}→par(s)/他 1 (tight 値が値関数追従・K3616 観察(b)の一般化)。V22 電池で K3621 V19・K3625 V19' の C子 closure・DEF4-D7 が9本目の完全 claim-only chain"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF5-D7 LAW + V22 (2026-12-28 0835z fast lane): deficit-5 D7 点 H(s-5, X, s-12) (s>=12) に完全クラス法則が存在する。DEFκ-D 点の定義 (実装 SSOT): DEFκ-D = H(s-κ, X, s-(D+κ))。分類は K3593..K3625 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖2s, j=#2s, mn=min(R))。値関数 par(s)=2*(1-(s%2)) (DEF5=par は D7/D8/D9 で不変)。法則: (a) ones→0 一様 (デフォルト層でなく D7 共通・DEF3/DEF4-D7 と同一)。(b) m1: m=3→1 (特異点・in-domain X=[3,1^r] r>=9・D7 でκ非依存が κ=3,4,5 の3点で確定)、m=2/m>=4: r=0→1, r=1→0, r=2→1, r>=3→par(s) (m=2..9 は定義域で r>=3 強制・m=2 は D7 では非特異で DEF5-D8 の m=2→1 と相違)。(c) p2: j=2→1 (in-domain r>=8), j>=3: r<=2→1, r>=3→par(s)。(d) p3: r=0→0, r=2→1, 他 par(s)。(e) mu4/mu5 統一: r=0→1, r=1→0, r=2→1, r>=3→par(s)。(f) mu3 (n1/R 統一・D7 では R=[4] 例外なし): r=2→1, 他 par(s)。(g) mu2: r=1,r=2→1, r>=3→par(s), r=0 は j=1: mn=3&s偶→2/他 0、j>=2: tight {[4],[3,3]}→par(s) (=2・s偶固定)/他 1。tight 集合は DEF4-D7 と同一で値だけ 0(=parp(s))→par(s) に反転 (tight 値の値関数追従・K3616 観察(b) の DEF2/DEF3-D7 から DEF4/DEF5-D7 への一般化)。抽出は census 7,143 族の集計 + mu2 r=0 の (j,R-shape) ドリル (965 形状) で初版候補一発 bad=0。VERIFICATION: census s=12..24 (7,143) + OOS s=25..30 (21,291, s毎 fresh node) + far-OOS s=31..34 (37,644, 27/27 chunk, 1500族/chunk・chunk毎 fresh node) = 66,078 族 engine bad=0; TAMPER 31/31 検出 (s=12..28 の 18,265 行 in-process・s<=28 は K3621/K3623/K3625 と同一規約・tight 拡張 [5]/[4,4]・j=1 mn=4 拡張・m=2→1 (DEF5-D8 型)・全局 par→parp 反転を含む); 独立 Python xcheck (生再帰・独立ポート) s=12..24: 7,143 bad=0 (三重検証)。V22 電池: def4d7 = mex{A子 def4d6claim K3621, B子 def4d5claim K3625, C子 1^def5d7claim NEW (ゲート z>=1 すなわち s>=12)} が s=11..30 (28,490) で engine H(s-4,X,s-11)・K3619 def4d7claim 正典 (git-blob c3d69114) 両方と 0 不一致 → K3621 V19 と K3625 V19' の C子を同時 closure・DEF4-D7 縦還元の3子すべて claim-only・DEF4-D7 が9本目の完全 chain (DEF2-D9/D8/D7, DEF3-D9/D8, DEF4-D8/D9 に続く)。構造観察 (定理ではない): DEF4-D7↔DEF5-D7 はクラス・r 層の完全同一骨格で値関数のみ反転 (K3616 パターンの κ=5 インスタンス)、m1 m=3 特異点の D7 κ非依存が確定、mu2 tight 集合の D7 でのκ不変性 (D9 tight のκ不変性 K3623 観察(c) と整合)、mu3 R=[4] 例外は D7 になく D8 で復帰。STATUS: 全称定理ではなく機械検証済み予想 (法則 envelope s<=34, 電池 envelope s<=30)。NEXT: DEF4-D4 (H(s-4,X,s-8), s>=8) 法則化 → def4d6 B子 closure、DEF5-D6 (H(s-5,X,s-11), s>=11) 法則化 → def4d6 C子 closure → DEF4-D6 が10本目の完全 chain、DEF5-D10 (H(s-5,X,s-15), s>=15)、far-OOS s=35..37。"
---

# DEF5-D7 法則

deficit-5 D7 点 H(s-5,X,s-12) (s>=12) の完全クラス法則。
kit: `research/experiments/def5d7-law-v22-0835z-20261228/`。

## 1. 法則

値関数 par(s)。クラス・r 層骨格は DEF4-D7 と完全同一、値関数のみ
parp→par 反転。

- ones → 0 一様
- m1: m=3→1 (特異点)、m=2/m>=4: r=0→1、r=1→0、r=2→1、r>=3→par(s)
- p2: j=2→1、j>=3: r<=2→1、r>=3→par(s)
- p3: r=0→0、r=2→1、他 par(s)
- mu4/mu5 統一: r=0→1、r=1→0、r=2→1、r>=3→par(s)
- mu3 (n1/R 統一): r=2→1、他 par(s)
- mu2: r=1,r=2→1、r>=3→par(s)、r=0 は j=1: mn=3&s偶→2/他 0、
  j>=2: tight {[4],[3,3]}→par(s)/他 1

抽出は census 7,143 族 + mu2 r=0 ドリル (965 形状) で一発 bad=0。

## 2. 検証

census 7,143 + OOS 21,291 + far-OOS 37,644 (27 chunk) = 66,078 族
engine bad=0 (envelope s<=34)。TAMPER 31/31 (s=12..28 の 18,265 行)。
Python xcheck 7,143 bad=0 (生再帰・独立ポートの三重検証)。

## 3. V22 電池

def4d7 = mex{A子 def4d6claim, B子 def4d5claim, C子 1^def5d7claim NEW}
が s=11..30 (28,490) で engine・K3619 正典と 0 不一致 →
K3621 V19 と K3625 V19' の C子を同時 closure。
**DEF4-D7 縦還元の3子すべて claim-only・9本目の完全 chain**
(DEF2-D9/D8/D7, DEF3-D9/D8, DEF4-D8/D9 に続く)。

## 4. 構造観察 (定理ではない)

- DEF4-D7↔DEF5-D7: 完全同一骨格・値関数のみ反転 (K3616 パターン)。
- m1 m=3→1 特異点は D7 でκ非依存 (κ=3,4,5)。
- mu2 r=0 tight {[4],[3,3]} は D7 でも集合κ不変・値は値関数追従
  (K3616 観察(b) の一般化)。
- mu3 R=[4] 例外は D7 になく D8 で復帰 (DEF5-D8 mu3 Q=[4])。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。CLAIM (empirical law) であり全称定理
ではない。envelope s<=34 (電池は s<=30)。
