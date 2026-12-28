---
id: K3611
title: "DEF2-D6 法則 (deficit-2 D6 点 H(s-2,X,s-8), s=sum(X)>=8, kappa=1) の完全クラス法則: 値関数 parp(s)=2 if s 奇 else 0 (DEF2 系列共有)。ones→parp、m1 は r=0→0・r=1→1・r=2→0・r>=3 は m=2→0 他 parp (D7 と r=0/1/2 値が反転)、p2 は全 r 一様 parp (D7 の例外層なし)、p3 は r=1→1・r=2→0・他 parp、mu5/mu4 は r=0→0・r=1→1・r=2→0・r>=3→parp (mu4 例外なし)、mu3 は n1/R 統合で p3 と同一法則 (r=1→1・r=2→0・他 parp)、mu2 は r=0 のみ j=1→1 / j>=2 は R=[3]→1 他 parp・r=1→parp・r=2→0・r>=3→parp (D7 の mn/sig ゲート・{[3,3],[4]} 例外は消滅)。V9-FULL 電池で DEF2-D8 縦還元が 3 子すべて claim-only 化 (def2d8 = mex{def2d7claim K3609, def2d6claim NEW, 1^def3d8claim K3608}, s=10..30 28,532 族で engine・K3601 正典と 0 不一致、2 本目の完全 chain)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D6 LAW + V9-FULL (2026-12-28 0600z fast lane): deficit-2 D6 点 H(s-2, X, s-8) (s>=8, kappa=1) に完全クラス法則が存在する。分類は K3593..K3609 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s)。値関数は parp(s)=2*(s%2)。法則: (a) ones→parp(s)。(b) m1: r=0→0, r=1→1, r=2→0, r>=3 は m=2→0 (定義域 r>=6) 他 parp(s)。(c) p2: 全 r で parp(s) 一様。(d) p3: r=1→1, r=2→0, 他 parp(s)。(e) mu5: r=0→0, r=1→1, r=2→0, r>=3→parp(s)。(f) mu4: (e) と同一。(g) mu3 (n1/R 統合・p3 と同一): r=1→1, r=2→0, 他 parp(s)。(h) mu2: r=0 は j=1→1 / j>=2 は R=[3]→1 (X=[3,2^j], 定義域 j>=3) 他 parp(s), r=1→parp(s), r=2→0, r>=3→parp(s)。VERIFICATION: census s=8..24 (7,293) + OOS s=25..30 (21,291, --max-old-space-size=6144 必須) + far-OOS s=31..34 (37,644, 1400族/chunk fresh node 28 chunk) = 66,228 族 engine bad=0 → envelope s<=34; TAMPER 54/54 検出 (in-process census s=8..30 再生成 28,584 族、--max-old-space-size=6144 必要); 独立 Python xcheck (生再帰・独立ポート) s=8..24: 7,293 bad=0。V9-FULL 電池: def2d8 = mex{A子 def2d7claim (K3609 正典 547ed442), B子 def2d6claim (NEW), C子 1^def3d8claim (K3608 正典 c3795722)} が s=10..30 (28,532, 4 chunk, s=10 edge は z=0 で C子なし) で engine H(s-2,X,s-10) とも K3601 def2d8claim 正典 (299283c6) とも 0 不一致 → DEF2-D8 縦還元 3 子すべて claim-only、K3601+K3608+K3609+本 item の 4 独立法則が単一 mex で整合 (K3609 V8-FULL (DEF2-D9) に続く 2 本目の完全 chain)。構造観察 (定理ではない): DEF2-D7 と比較して mu5/mu4 の「r=0/1/2 例外層 + r>=3 parp」骨格は共有するが値が反転 (D7: 1/0/1, D6: 0/1/0)、mu3 は両点で n1/R 統合だが値層が異なる、mu2 の mn/sig ゲートと {[3,3],[4]} 例外は D6 では消滅し j=1→1・R=[3]→1 のみに単純化。STATUS: 全称定理ではなく機械検証済み予想 (DEF2-D6 法則 envelope s<=34, V9-FULL 電池 envelope s<=30)。NEXT: DEF2-D5 (H(s-2,X,s-7), s>=7) 法則化 → V10 A子 closure (DEF2-D6 の A子。DEF2-D6 の子は A=DEF2-D5(s-1)・B=DEF2-D4(s-1)・C=1^DEF3-D6(s) なので、DEF2-D5 が揃えば残 engine 依存は B子 DEF2-D4+C子 DEF3-D6)、DEF3-D7 (H(s-3,X,s-10), s>=10) 法則化 → DEF2-D7 の V10 C子 (DEF2-D7 の子は A=DEF2-D6(s-1) 本 item で法則化済・B=DEF2-D5(s-1)・C=1^DEF3-D7(s)。DEF3-D7 で A/C が claim 化、3 子完全化には B子 DEF2-D5 がさらに必要)、DEF4-D10 (H(s-4,X,s-14)) 法則化 → V7 C子 closure、far-OOS s=35..37 (DEF2-D6/D7/DEF3-D8)。"
---

# DEF2-D6 法則 + V9-FULL 電池 (DEF2-D8 完全 claim-only 化)

K3609 の NEXT「DEF2-D6 法則化 → V9 B子 closure」をクローズした
(0600z fast lane)。出版直前の最新 main (K3609 f75f82b4 05:40Z) で
DEF2-D6 が未着手であることを確認。
kit: `research/experiments/def2d6-law-v11-0600z-20261228/`。

## 1. DEF2-D6 法則 (claims_def2d6.js)

deficit-2 D6 点 H(s-2, X, s-8)、s>=8、kappa=1 の完全クラス法則。
値関数 parp(s)=2 if s 奇 else 0。デフォルト parp(s) にクラス×r の
例外層。mu3n1/mu3R はこの点でも統合 (p3 と同一法則)。
mu2 は r=0 の j=1→1・R=[3]→1 のみ例外 (D7 の mn/sig ゲート・
{[3,3],[4]} 例外は消滅)。詳細は kit の report_def2d6_v11.md。

## 2. 検証

- census s=8..24: 7,293 bad=0 / OOS s=25..30: 21,291 bad=0 /
  far-OOS s=31..34: 37,644 bad=0 (28 chunk) → envelope s<=34
- TAMPER 54/54 検出・独立 Python xcheck 7,293 bad=0

## 3. V9-FULL 電池: DEF2-D8 完全 claim-only chain (主成果)

def2d8 = mex{A子 def2d7claim (K3609), B子 def2d6claim (NEW),
C子 1^def3d8claim (K3608)} が s=10..30 (28,532) で engine・
K3601 正典の両方と 0 不一致。**DEF2-D8 縦還元の 3 子すべてが
claim-only** (K3609 V8-FULL DEF2-D9 に続く 2 本目の完全 chain)。
4 つの独立法則 (K3601/K3608/K3609/本 item) が単一 mex で整合。

## 4. DEF2-D7 との構造対応 (観察)

mu5/mu4 の r=0/1/2 例外層の骨格は共有で値が反転 (1/0/1 vs 0/1/0)。
mu3n1/mu3R 統合は両点共通。mu2 は D6 で大幅単純化。単一の
対称性としては書けない (観察として記録)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
