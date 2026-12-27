---
id: K3490
title: "2トークン残余ゲームの一般y閉形式（偶奇ボディ交代・Yパラメトリック・均一構造則5件・y=27予言的中・proved via K3502）"
kind: conjecture
status: proved
topics: [grundy, residual-games]
aliases:
  - "general-y two-token closed-form (2026-12-26 conjectured for y>=21; PROVED 2026-12-27 for ALL y>=1 via K3502): H(R;(x,y);z) is given exactly by the parity-selected Y-parametric body (even-y body if y even: cand22/cand24/cand26 lineage; odd-y body if y odd: cand21/cand23/cand25 lineage; code files are the definitive spec). Uniform structural rules across both bodies: (1) pin classes z-odd d≡Y / z-even d≡Y+2 (mod 4); (2) diagonal d==-Y o-cap = Y if (Y+z) odd else Y-1; (3) tail R>=x+z+Y+1 -> (x+Y) mod 2; (4) merge x<=z-Y-1 -> single_token(x+Y,z,R); (5) fit chain: B-child of the y-family = the (y-1)-family body, A-child at x=y conflences likewise. Original evidence: y=21,22 proved universal (K1255/K1257); y=23 fit+preflight; y=24,25,26 fits (K3487/K3488/K3489); predictive spot-check y=27 all bad 0. Full proof: K3502 (all y>=1) via K3503 (descriptor-level induction step) + K3504/K3505 (base y=1) + K3506 (beyond rows) + K3507 (descrFam=bodyFor universal + Corollary U2 assembly)"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン全z閉形式。merge則 single_token(x+Y,z,R) の基盤
- type: extends
  target: K1255
  note: y=21全称 (奇数y系ボディの全称基盤)
- type: extends
  target: K1257
  note: y=22全称 (偶数y系ボディの全称基盤)
- type: extends
  target: K1258
  note: y=23 fit + 2026-12-26 preflight (両エンジン型 131,028点×2 bad 0)。ネイティブ14チェック電池は単一オーナー宣言済み・未実行
- type: extends
  target: K3487
  note: y=24 fit (engine 85,560点 bad 0) + tail/merge則の y=24..28/y=24..26 広域補助証拠
- type: extends
  target: K3488
  note: y=25 fit (engine 81,706点 bad 0)
- type: extends
  target: K3489
  note: y=26 fit (engine 77,812点 bad 0) + メモsizing教訓
- type: depends_on
  target: K3502
  note: 全y>=1への拡張版が全称証明完了 (2026-12-27)。K3490の主張 (y>=21量化) はその系として従う
- type: related
  target: K1249
  note: y=20全称 (y=1..20の全称完了)。y≤20の閉形式が2つのパラメトリックボディと一致するかは、K3502証明により全y>=1でボディ=真理が出たので有限照合課題に格下げ
artifacts:
- path: research/experiments/vertical-fiber-two-token-general-y-conjecture-20261226/report.md
  role: proof
  note: 予想の定式化・均一構造則の導出・y=27予言テスト・証明戦略の正本記録
- path: research/experiments/vertical-fiber-two-token-general-y-conjecture-20261226/output/audit.json
  role: data
  note: y=27予言テスト実測値 (box1 19,215点・far LCG 1,936点・すべてbad 0) と均一構造則・証拠目録
- path: research/experiments/vertical-fiber-two-token-y26-parametric-fit-20261226/cand26.js
  role: verifier
  note: 偶数y系ボディのYパラメトリック正本 (cand24/cand26は全定数がYで書かれている)
- path: research/experiments/vertical-fiber-two-token-y25-parametric-fit-20261226/cand25.js
  role: verifier
  note: 奇数y系ボディのYパラメトリック正本
- path: research/log/2026-12-26-general-y-conjecture.md
  role: log
  note: 定式化・予言テスト・出版の実行記録
- path: research/log/2026-12-27-descr-body-universal.md
  role: log
  note: 証明完成 (K3502経由) の記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,y)について、Grundy値がyの偶奇で選ばれる
  Yパラメトリック閉形式ボディで正確に与えられるという定理 (proved、全y>=1)。
  当初の量化はy>=21 (予想・open) だったが、K3502が全y>=1で全称証明したため本項目の
  主張も証明済み。均一構造則5件 (pinクラス・対角cap・tail・merge・fit鎖)。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  証明: K3502 (全y>=1 2トークン閉形式定理、2026-12-27) が本項目のy>=21量化を系として
  含む。K3502の証明構成: 基底y=1 (K3505系A2) + 帰納ステップ記述子レベル (K3503定理1..8)
  + 変換 descrFam=bodyFor 全称 (K3507定理U、手証明+196,569,239照合点 bad 0)
  + 組立 (K3507系U2、s=x+y+z強帰納+R帰納)。予想段階の証拠目録: (1) y=21,22 全称
  (K1255/K1257)。(2) y=23 fit + preflight 131,028点×2 bad 0。(3) y=24,25,26 fit:
  engine vs body 計 245,078点 bad 0。(4) tail則 y=24..28 263,655点・merge則
  y=24..26 117,360点 bad 0。(5) y=27予言テスト box1 19,215点・far LCG 1,936点
  すべて bad 0。
---

# 一般y閉形式 (proved via K3502)

## 主張

すべての整数 y≥1 について (当初の量化は y≥21)、2トークン残余ゲーム H(R;(x,y);z)
のGrundy値は y の偶奇で選ばれる Y パラメトリックボディで正確に与えられる:

- y 偶数 → 偶数y系ボディ (cand22 → cand24 → cand26 系統)
- y 奇数 → 奇数y系ボディ (cand21 → cand23 → cand25 系統)

ボディの正本は cand24.js / cand25.js / cand26.js (全定数が Y で書かれた同一コード)。

## 均一構造則 (両ボディ共通)

1. pin クラス: z奇 d≡Y / z偶 d≡Y+2 (mod 4)
2. 対角 d==-Y の o-cap: (Y+z) 奇 → Y、偶 → Y-1
3. tail: R≥x+z+Y+1 → (x+Y) mod 2
4. merge: x≤z-Y-1 → single_token(x+Y,z,R)
5. fit鎖: y族のB子 = (y-1)族ボディ、x=y のA子も (y-1)族に合流

非対称 (証明時の注意点): 偶数y系ボディの pin は d∈[-Y+4,Y] 制限つき
(cand22 でそう公開され電池通過)、奇数y系ボディは制限不要。

## 証明

2026-12-27 に全称証明完了。拡張版 [K3502](K3502-all-y-two-token-closed-form-conjecture.md)
(量化を全y>=1へ拡張) が本体で、本項目のy>=21量化はその系として従う。
証明の構成はK3502の本文 (K3503/K3504/K3505/K3506/K3507) を参照。

## 限界

量化は残余ゲーム族に限る。標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
verdicts不消費・adoption-pending。y<=20の全称機体 (K1249) とボディの記号一致は
有限照合課題に格下げ。generated/とREADME.mdの再生成・check.py/build.pyは未実行
(慣例開示)。
