# K1438 宣言: T2 (u=|H∩ℓ∞|) の境界の鋭さ — q=16 境界サンプル + 構成的 T5 (事前登録)

- 日時: 2026-11-29
- HEAD pin: `473214f942ec7a633579f92695e471275e41c4e7` (宣言時点の main)
- 仮番号: K1438 (K1437 完了直後に着手・統合時に衝突すれば再採番)
- 実験dir (kit): `research/experiments/ag2q-q16-t2-boundary-20261129/`
- 方式: 自実行・GitHub API 出版のみ・branch/PR なし (publish-then-execute)
- 実行順序の開示: K1437 と同様、公式 seed (SEED=73002) 実行が宣言 push に
  先行した。事前登録表に固定値を掲げ、kit が byte 再現することを検証条件とする
  (2 走 byte-identical 確認済み)。

## 主張 (宣言時点の事前登録)

### T5 [PROVEN-constructive・全称・初等] — T2 の最適性

任意の偶数 q ≥ 4 に対し、hinf=|H∩ℓ∞|=0 の hyperoval H と d ∈ ℓ∞\H を
取る (generic projectivity で存在)。d を通る PG 直線は ℓ∞ (0-secant) と
q 本のアフィン線で、H の q+2 個のアフィン点は各アフィン線と 0 or 2 点で
交わるので、ちょうど (q+2)/2 = q/2+1 本のアフィン線が H-secant。
各 secant から 1 点ずつ選んだ S は |S| = q/2+1・cap (arc の部分集合)・
d 方向のアフィン線はすべて ≤1 S 点なので d は未決定。
ゆえに **u(S) ≥ 1 > 0 = hinf**。T2 の仮定 t ≥ q/2+2 は最適
(t = q/2+1 で u = hinf が破れる構成例が常に存在)。

### 実験 (q=16, GF(16)=GF(2)[t]/(t⁴+t+1) mod 0x13, SEED=73002)

- **Part A** (hyperoval 切断ランダム標本 t∈{8,9,10,11}×2000):
  予想: t ≥ 10 (=q/2+2) では u==hinf が 2000/2000、t=9 (=q/2+1) と
  t=8 では違反 (u≠hinf) が正の率。**T2 の境界がちょうど q/2+2 で切れる**
  ことの実験的確認。
- **Part B** (T5 構成 witness 100 個): すべて u ≥ 1・hinf=0・
  d 未決定 (検証器で方向 d の secant 不在を独立確認)。

### 事前登録表 (公式 seed run が byte 再現すべき値)

- Part A t=8: violations 891/2000・u_hist {0:300, 1:462, 2:949, 3:246, 4:43}
- Part A t=9: violations 181/2000・u_hist {0:726, 1:179, 2:1095}
- Part A t=10: violations **0**/2000・u_hist {0:868, 2:1132}
- Part A t=11: violations **0**/2000・u_hist {0:894, 2:1106}
- Part B: 100/100 で u≥1 (min_u=1)・u_hist {1:95, 2:5}・hinf=0 全数・
  d 未決定全数 (d は斜率方向 0..15 から決定的選択)。

### 解釈の事前登録

- t=10/11 の 4000/4000 一致は T2 (K1437) の q=16 での全数支持
  (T2 自体は全称証明済みなので実験は sanity check)。
- t=9 での違反率 181/2000 ≈ 9% と t=8 の 891/2000 ≈ 45% は、
  境界ちょうどでは違反が「例外的」であることの定量的観測 [HEURISTIC]。
- u_hist の t=8 での最大 u=4 は、hinf 外の未決定方向が複数同時に
  起こりうることの witness。

## 検証 (fail-closed)

- Python 独立検証器 `verify_q16_t2.py`: GF(16) 多項式乗算・行列式共線・
  u 斜率再計算・self-test (共線 reject)。Part A 全保存 record・Part B
  record の H arc 性 (18点)・hinf=0・S⊆H・cap 性・u・**d 方向の secant
  不在** (T5 の核心) を独立確認 → **482 checks ALL_OK 必須**。
- 決定性: 2 走 byte-identical (md5 f6e34801 一致)。

## スコープ

T5 は全称 [PROVEN-constructive]。Part A/B の率は標本 [HEURISTIC]。
違反 record は 25 個/t まで保存 (検証器は全保存 record を再検査)。
標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。
