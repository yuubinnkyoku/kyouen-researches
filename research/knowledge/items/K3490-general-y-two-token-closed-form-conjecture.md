---
id: K3490
title: "2トークン残余ゲームの一般y閉形式予想（偶奇ボディ交代・Yパラメトリック・y≥21・均一構造則5件・y=27予言的中・open）"
kind: conjecture
status: open
topics: [grundy, residual-games]
aliases:
  - "general-y two-token closed-form conjecture (2026-12-26): for every integer y>=21, H(R;(x,y);z) is given exactly by the parity-selected Y-parametric body (even-y body if y even: cand22/cand24/cand26 lineage; odd-y body if y odd: cand21/cand23/cand25 lineage; code files are the definitive spec). Uniform structural rules across both bodies: (1) pin classes z-odd d≡Y / z-even d≡Y+2 (mod 4); (2) diagonal d==-Y o-cap = Y if (Y+z) odd else Y-1; (3) tail R>=x+z+Y+1 -> (x+Y) mod 2; (4) merge x<=z-Y-1 -> single_token(x+Y,z,R); (5) fit chain: B-child of the y-family = the (y-1)-family body, A-child at x=y conflences likewise. Base: y=21,22 proved universal (K1255/K1257); y=23 fit+preflight bad 0; y=24,25,26 fits (K3487/K3488/K3489, engine total 245,078 pts bad 0); prediction spot-check y=27 (box1 19,215 + far LCG 1,936 pts, all bad 0, tested BEFORE any y=27-specific exploration)"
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
- type: related
  target: K1249
  note: y=20全称 (y=1..20の全称完了)。y≤20の閉形式が2つのパラメトリックボディと一致するかは別の未解決副問い (type machine streak y=5..20・clip 2y+2 は小yからのパラメトリック構造を示唆)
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
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,y)について、すべての整数y>=21に対し
  Grundy値がyの偶奇で選ばれるYパラメトリック閉形式ボディで正確に与えられるという予想
  (open・未証明)。y=21,22は全称証明済み、y=23はfit+preflight、y=24,25,26はfit、
  y=27は予言スポットチェック的中。均一構造則5件 (pinクラス・対角cap・tail・merge・fit鎖)。
  y<=20との関係は副問い。標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  予想の証拠目録: (1) y=21,22 全称 (K1255/K1257・ネイティブ単一オーナー検証器)。
  (2) y=23 fit (K1258) + 2026-12-26 preflight: 生エンジン両型 (Hc/Ho) と
  131,028点×2 bad 0 (合計約122万4千照合点の全チェック bad 0)。ネイティブ14チェック
  電池は単一オーナー宣言済み・未実行。(3) y=24,25,26 fit (K3487/K3488/K3489):
  engine vs body 計 245,078点 bad 0・恒等式 65,145点 bad 0・merge 23,237点 bad 0・
  tail 30,434点 bad 0。(4) tail則 R>=x+z+y+1→(x+y) mod 2 が y=24..28 で 263,655点、
  merge則 x<=z-y-1→single_token(x+y,z,R) が y=24..26 で 117,360点、すべて bad 0
  (K3487 audit.json 記録の補助証拠)。(5) pin クラスの周期4列が y=21..27 で途切れず、
  かつ両ボディで同一式 d≡Y (z奇) / d≡Y+2 (z偶) (mod 4) に統一される。
  (6) y=27 予言テスト: 予想を先に立て、y=27固有の探索をせずに奇数y系ボディ Y=27
  (B子=cand26) をテストし、box1 (z=0..14, x=27..40, R<=x+z+50) 19,215点・恒等式
  19,215点・tail 4,830点、far LCG (seed 20261236) 1,936点・tail 742点、すべて bad 0。
  環境: lightweight (Python不可)・TSサンドボックス。反例: 任意の (z,x,R,y>=21) で
  生エンジンとボディが異なれば偽。証明戦略: R帰納 + fit鎖によるy帰納。恒等式
  mex(opts_y)==body_y の記号的場合分析 (ケース構造はYについて一様で有限)。
---

# 一般y閉形式予想 (open)

## 主張

すべての整数 y≥21 について、2トークン残余ゲーム H(R;(x,y);z) のGrundy値は
y の偶奇で選ばれる Y パラメトリックボディで正確に与えられる:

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

## 証拠と予言テスト

証拠目録は frontmatter の evidence (y=21..27、engine 計 245,078+19,215+1,936 点 bad 0、
恒等式・merge・tail すべて bad 0)。y=27 は予想を先に立ててテストした予言スポット
チェックで的中 (全電池は今後課題)。

## 限界

予想 (open)。定理ではない。y≤20 との関係は副問い。11×11 root は UNKNOWN のまま。
