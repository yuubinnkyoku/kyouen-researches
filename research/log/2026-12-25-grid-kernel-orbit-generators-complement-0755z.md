# 2026-12-25 grid-kernel-orbit-generators-complement (0755z fastlane)

## セッション概要

- 経路: 0753Z時点の最新main（tip 5ffe9b97・07:47Z）を確認し、K3244まで
  出版済み・K3245が次の空き番号であることを確認。K3244のopenと
  K3239の残openを突き合わせた結果、**K3239残open 3件（τ軌道構造・
  生成元・τ不変補空間）を1つの定理パッケージ（ORB/GEN/SPL）として
  完全解決する**方針を最優先に選択（情報価値・1セッション完結性）。
- 成果物:
  - `research/experiments/grid-kernel-orbit-generators-complement-0755z-20261225/`
    （検証キット: scripts/grid_kernel_orbit_generators_complement_verify.py・
    outputs/grid_kernel_orbit_generators_complement_verify.json+.log・
    README.md（完全証明書）・MANIFEST-sha256・MANIFEST-dependencies.txt）
  - `research/knowledge/items/K3245-grid-kernel-orbit-generators-complement.md`
  - `research/claims/claim-2026-12-25-0755z-grid-kernel-orbit-generators-complement.md`
- 検証結果: core 3728（K3243/K3244と同一ケース空間・完全一致）+
  EXT 2072 + FULL 3649でALL PASS・fail 0・決定的（byte-identical再実行
  2回+キット内1回・elapsed_sec以外完全一致）・stdlibのみ・exit 0。
  最強チェックは dim K ≤ 8 の2151ケースでの全要素ann直接列挙。

## 技術メモ（再発防止・次セッション向け）

- **ann-exact センサスの正しい導出**: F₂[x]/(φ^c) 内では ann(y) = (φ^{c−v(y)})
  であって (φ^{min(c,v(y))}) ではない（v(0) = ∞・ann(0) = (1)）。
  T_φ(a) = #{ann-exp ≤ a} = 2^{degφ·Σmin(a,c_i)} の階差が N_φ。
  compactionサマリー経由で公式を再受領するときは E3×E3
  （K ≅ F₂[x]/(x²+x+1)・センサス {1:1, 3:1}）で必ず数値確認する。
- **GEN の t は unit ではない**: t = u_r·φ^{v*−v}·u_{r*}^{-1} mod φ^{v*} の
  v_φ(t) = v*−v が本質（ann(k_{φ,r}) = (φ^{v_r}) が出るのはこの因子の
  おかげ）。unit と読み替えると r* 成分の ann が (φ^{v*}) に化けて矛盾。
- **F₂ での EH+1 は EH^1（XOR）**: 冪等元の「1 を足す」は XOR。
- **ann 計算は φ-冪等元射影が必須**: φ は他 primary 部上 unit なので
  生の多項式割り算で ann を求めようとすると無限ループする。
- **A = 1 の ord は 1 と明示ハンドル**（x^t+1 を 1 が割るのは自明）。
- **τ=id 境界は pmod(3, H) == 0（H | x+1）で判定**（H=1 も τ=id）。
- worked example の E3×E3 は g=(3,3)（E3 = even code・g = x+1）で
  g=(1,1) ではない。
- 2×4 g=1 の SPL: N=8・L = x⁴+1・u = (x⁸+1)/(x⁴+1) = x⁴+1
  （u_deg=4 は u の次数・degL=4 と足して 2·deg XN1 ではない）。

## 次の候補（K3246以降・優先度順）

- K3244 open「TIGHT witness 喪失の g 側特徴づけ」と GEN の mg ≥ 2 条件の
  統一（g が (x+1)-冪を消費するほど素数2の witness と mg の両方が動く）。
- K3244 open「C4 逆写像」: 不変因子からペアワイズgcd多重集合を復元する
  構成的算法（あれば GEN/SPL の対象が組合せ的に読める）。
- SPL 分裂の標準性・全 x 同変分裂の分類。
- q点版・固定幅への ORB/GEN/SPL 移植。

## エピステミック状態

- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。
- 並走セッション（n11長期レーン 0720z/0600z/0658z/1523z/1522z・
  5〜10分間隔push）を出版直前の最新main再取得で回避確認済み。
