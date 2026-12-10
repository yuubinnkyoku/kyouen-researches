# e14: 修正原始判定機械 — form-principal ⟺ 原始 hit の全称確認と e13 SKIP 6類の解決

date: 2026-12-10
lane: 高速レーン (s11)
status: 完了 (2 回実行・byte-identical, E11_TOTAL_BAD=0, E14_TOTAL_BAD=0)

## 概要

e13 (K2037) の直接の後続。出発点は e13 が残した「SKIP 6 類
(firstPrimHit=-1, cap 400000 超過)」の正体確定。その過程で
**e13CF の遠方原始判定にイベント行列アライメントバグを発見・修正**し、
修正機械で 57 分岐 36,920 クラスを再判定した。3 つの成果:

1. **never-primitive 仮説の反証と全称確認**: hit（原始性不問）⟹ 原始 hit
   が in-scope 全クラス（hits>0 計 1,729 類）で成立 — never-primitive は
   **0 類**。machine-principal = form-principal が corpus 全体で成り立ち、
   e12/e13 のセンサス (principal-live 1,060 / census 301/301/46/412 /
   unrealized-live 11,912) と neither-orbit 上界 20,432 は
   **変更不要どころか form-principal 裏付けを得た**。
2. **e13 SKIP 6 類の解決**: 出版時「cap 400000 超過」とされた 6 類は
   実は firstPrimHit = 3,057〜5,415 に原始 hit を持ち、**全 56 目標類が
   構成的ゲーム点を持つ**ことが確定 (6/6 全点検証: 方程式・gcd・合同・
   (E)・gcd(X,r)=g・z 契約・点 cls=census)。
3. **遠方 firstPrimHit 35 類の完全検証**: walk 範囲外に最初の原始 hit を
   持つ form-principal-live 類は 35 類 (idx 205〜281,659)。全 35 類を
   転送行列を使わない直接 modular walk で独立検証 (以前の発火はすべて
   非原始・当該発火は原始 = 最小性の直接証明)、うち 6 類は BigInt 構成
   による全点検証つき。

## e13CF バグの正体 (S14pre/S14d)

e13CF の遠方原始判定は周期代数 v_{p+kλ} = W_p·T^k·v_r (mod ℓ) を使うが、
**evW[0] = I（位置 r の W）を無条件に push**していた。evP[0] = r は
Q_r = ±1 のときしか起こらないため、Q_r ≠ ±1 のクラスでは evW が evP
から 1 つずれ、イベント p の遠方原始性が (I·T^k·v_r)_A = q_{r+kλ−1}
（誤った位置の q）で判定されていた。

決定的な反例 (ground truth): neg(377,197) g=1 z=3257762105 は
e13CF で firstPrimHit = −1（原始 hit なし、出版 SKIP）だが、
convergent 4,081 で BigInt 構成すると α²−Δ′γ²=N を満たし
**gcd(α,γ) = 1**（原始解が存在）。誤った W_p = I と mod-2 不動点
v_r = [0,1] の積が常に 0 を与えるため「全発火で q 偶数」という偽の
2-障害が生じていた。probe1/probe2 で提唱された never-primitive 23 類
（センサス修正 1,037 等）はこのアーティファクトであり、**すべて撤回**。

影響範囲は完全に同定された (S14d): 出版 e13 の 50 構成点は全て最小値
のまま (非最小 0 件)、sweep 構成数 570/434 も不変。**正誤表は SKIP 6
類の分類のみ**（「cap 超過」→「cap 内に存在」、構成点は本キットで補完）。
principal 判定 (hit あり) 自体は W_p を使わないため e12/e13 の全統計は
最初から正しい。

## 検証構成 (S14a–S14e)

- **S14a**: e14Exact（修正機械）で全 in-scope クラスを再判定。
  machine 列 (hit あり = e12/e13 semantics) は pinned e12.log と
  57/57 分岐全列照合 ALL MATCH (principal-live 1,060、census
  301/301/46/412、DEAD-principal 580、nolock 89、j2t 0、unresolved 0)。
- **S14b**: never-primitive 仮説テスト（結果: 空集合）。機械はセーフティ
  ネットとして残存: never 類が出現した場合は (i) T^π v_r = v_r と u 列
  周期性、(ii) 転送行列を使わない直接 modular walk、(iii) 最初の発火
  地点での BigInt 構成 (gcd>1 確認) で正否を裁定する。
- **S14c**: 遠方 35 類の構成的検証。最小 6 類は全点検証 (EQ+GCD+CONG+
  E+GCDX+ZC+CLS)、全 35 類は独立 mod-walk で firstPrimHit の最小性と
  原始性を直接確認。
- **S14d**: 正誤表。pinned e13CF (S8 と同一条件 cycles=130 wantFarPrim)
  と修正機械を 6 目標分岐 56 principal-live 類で比較: 不変 50・非最小 0・
  SKIP 6 (すべて解決、構成点 6/6)。
- **S14e**: センサス確定。never 0 により form-principal-live =
  machine principal-live = 1,060、hardness 154/288/412、K2012 系の
  violations 0、neither-orbit 上界 412 + 20,020 = 20,432 (不変)。

## 実装ノート

- 生成は make_e14.py: sha256 ピン検証済みの e11_corelock.js
  (41291ee2…) + e13_block.js (118281a6…) を行 381 でスプライス
  (境界は内容 assert: 381 行目 = e13PointCls の閉じ括弧、383 行目 =
  S7a コメント) し e14_block.js を連結。e13 の S7a–S10 は S14 が
  置き換え。e11 S0–S6 は verbatim 再実行 (8 入力ピン) + e12.log ピン。
- e14Exact の machine semantics (hit 検出順序・イベント規約・far 発火
  k0=(p===r?2:1)・戻り状態の walk 計上) は e13CF と完全に同一。
  変更は evW アライメント修正のみ。T^π = I は v_r が cyclic vector の
  ときしか成り立たないため、検証基準は軌道周期 T^π v_r = v_r に改めた
  (probe3 で 189 件の偽 BAD を出した誤検証基準の修正)。
- e14ModWalk は state 0 から O(idx) の直接歩行で q_i mod ℓ を再計算
  (行列代数不使用)。S14b/S14c の独立検証の中核。
- 決定論的: 乱数不使用・固定順・Date.now は stderr 診断のみ
  (stdout ログは 2 走 byte-identical)。

## 限界

- never-primitive 0 は in-scope (4Δ′ < 2^53) 57 分岐 36,920 クラスの
  有限完全判定であり、全 Δ′ への全称主張ではない。
- 類レベルの実現は K1975 系T5 (軌道↔類対応) の引用により軌道レベルと
  読める。それ以上の全称主張はしない。
- check.py/build.py は repo checkout なしのため未実行 (慣例開示)。
- K2038 は仮番号 (統合時に再掃番可)。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner
  のみ。
