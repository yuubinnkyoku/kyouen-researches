---
id: K2038
title: "e14 機械検証: e13CF 遠方原始判定のイベント行列アライメントバグ発見・修正 — never-primitive 0類 (machine-principal = form-principal)、e13 SKIP 6類の解決 (全56目標類に構成点)"
kind: computation
status: computed
topics: [geometry, verification]
aliases: [e14-primitive-criterion]
relations:
  - {type: corrects, target: K2037, note: e13CF pass-2 の evW[0]=I 無条件 push により Q_r!=±1 クラスで遠方原始判定が (I·T^k·v_r)_A (誤位置の q) を見ていた。出版 50 構成点はすべて最小値のまま・sweep 570/434 不変、正誤表は SKIP 6類のみ (「cap 400000 超過」→firstPrimHit 3,057..5,415 に存在、構成点 6/6 補完で全56目標類に明示点)}
  - {type: verifies, target: K2036, note: 修正機械 e14Exact で 57分岐 36,920 クラスの machine 列 (hit あり) を pinned e12.log と全列照合 ALL MATCH — さらに never-primitive 0 類により machine-principal = form-principal が in-scope corpus 全体で成立、センサス 1,060/301/301/46/412・上界 20,432 は form-principal 裏付けつきで確認}
  - {type: supports, target: K2035, note: Theorem B の (⟸) が全 realized 類で原始表現を明示的に持つことを確認 — 遠方 firstPrimHit 35 類 (idx 205..281,659) を転送行列不使用の直接 modular walk で最小性・原始性を独立検証、最小 6 類は BigInt 構成による全点検証}
artifacts:
  - {path: research/experiments/e14-primitive-criterion-20261210/scripts/e14_primitive_criterion.js, role: verifier, note: 生成は make_e14.py (e11 pin 41291ee2… + e13_block pin 118281a6… を行 381 でスプライス・境界 assert)。2 実行 byte-identical, E11_TOTAL_BAD=0, E14_TOTAL_BAD=0}
  - {path: research/experiments/e14-primitive-criterion-20261210/output/run1/e14.log, role: data, note: 完全ログ (正誤表・SKIP 解決・35 類検証を含む)}
  - {path: research/experiments/e14-primitive-criterion-20261210/output/run2/e14.log, role: data, note: 再実行 (byte-identical)}
  - {path: research/experiments/e14-primitive-criterion-20261210/MANIFEST-sha256.txt, role: manifest, note: 成果物・入力の sha256}
date: 2026-12-10
---

# e14 機械検証 (2026-12-10)

e13 (K2037) の残務「SKIP 6 類の正体」から出発。probe で提唱された
never-primitive 仮説 (23 類・センサス修正 1,037・上界 20,423) は
**kit の独立検証セクションで反証・撤回**され、代わりに e13CF の実装バグ
が発見・修正され、機械検証が完了した。入力 9 ファイルは e13 と同一
(e11 8 ファイル + e12.log) sha256 ピン照合。決定論的・2 実行
byte-identical。

## e13CF バグ (S14pre)

遠方原始判定の周期代数 v_{p+kλ}=W_p·T^k·v_r (mod ℓ) において、
**evW[0]=I (位置 r の W) が無条件 push**され、evP[0]=r は Q_r=±1 のとき
しか起こらないため、Q_r≠±1 のクラスでは evW が evP から 1 つずれて
イベント p の原始性が (I·T^k·v_r)_A = q_{r+kλ−1} (誤位置の q) で判定
されていた。ground truth 反例: neg(377,197) g=1 z=3257762105 は
e13CF で firstPrimHit=−1 だが convergent 4,081 に gcd(α,γ)=1 の原始解。
mod-2 不動点 v_r=[0,1] × 偽 W_p=I が「全発火で q 偶数」の偽障害を生成。

## 成果 (S14a–S14e)

1. **never-primitive 0 類**: hits>0 全 1,729 類が原始 hit を持つ
   (machine-principal = form-principal、in-scope 57 分岐 36,920 クラス
   の有限完全判定)。センサス 1,060 = 301/301/46/412、unrealized 11,912、
   hardness 154/288/412、neither-orbit 上界 412+20,020=20,432 は
   **すべて不変** (form-principal 裏付けつき)。
2. **SKIP 6 類の解決** (S14d): pinned e13CF (S8 条件) との全 56 目標
   principal-live 類の照合で、不変 50・非最小 0・SKIP 6。SKIP は
   firstPrimHit = 4,081 / 3,739 / 3,057 / 4,729 / 5,415 / 5,065 に解決
   (neg(377,197) の 6 類)、全点検証つき構成点を補完。**全 56 目標類が
   明示整数点を持つ。**
3. **遠方 35 類の完全検証** (S14c): walk 外の firstPrimHit を持つ
   form-principal-live 類は 35 類 (idx 205〜281,659)。全 35 類を
   e14ModWalk (state 0 からの直接歩行・行列代数不使用) で独立検証:
   firstPrimHit 以前の全発火は非原始、当該発火は原始 (最小性の直接証明)。
   最小 6 類は構成点全検証 (EQ+GCD+CONG+E+GCDX+ZC+CLS)。

## 検証設計の教訓

- 行列経路 (e13CF・e14Exact) は構造を共有していたため相互照合は無意味
  (shared-bug)。裁定したのは行列を使わない実装 (直接歩行 + BigInt 構成)。
- T^π=I は v_r が cyclic vector のときしか成り立たない。検証基準は
  軌道周期 T^π v_r = v_r (誤基準で 189 件の偽 BAD を検出したのが
  バグ発見の引き金)。

## 限界

- never-primitive 0 は in-scope (4Δ′<2^53) の有限完全判定であり、
  全 Δ′ への全称主張ではない。
- 類レベルの実現は K1975 系T5 (軌道↔類対応) の引用により軌道レベルと
  読める。それ以上の全称主張はしない。
- check.py/build.py は repo checkout なしのため未実行 (慣例開示)。
- K2038 は仮番号 (統合時に再掃番可)。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner
  のみ。
