# 2027-01-02 0945z fast lane — caps m4 general exit-gap polynomial (3rd kit)

## コンテキスト

0945z 高速レーンの第3成果物。第2キット (exitclass-law, commit
0f4a1fcf, K8527) で j=3..6 に確立した gap 多項式 Q_j・閾値を
全 j≥3 に一般化し、隣接exit gap 表の「有限完結」を全 j で従属
させたもの。K8524 (一般 Δ_j 恒等式) と同じ立ち位置の無条件代数。

## 成果物

kit `research/experiments/caps-m4row-exitgap-general-20270102/`
(4 ファイル + MANIFEST):

- **一般 Q_j 閉形式 (手証明)**: Q_j = (k−1)c_{j−1}(k−j+1)D_j −
  c_j·k²(k−j)D_{j−1} = −k^j + [j(j−1)(j+1)/2]k^{j−1} +
  (j−1)(j+2)(k^{j−1}+…+k³) + j(j+2)k² − (j+1)k + (j²−1)。
  (k−1)(k−j+1)−k(k−j) = j−1 の崩壊と K8524 の S 展開で導出。
  j=3..6 は K8527 凍結形と厳密一致。
- **一様負値閾値 (手証明)**: Q_j(k) < 0 for k ≥ C(j) =
  (3j³−7j+10)/2。中間項の k^{j−1} 天井評価による一行証明。
- **Q2 還元 (手証明)**: Q2_j = (k−1)Q_j − k²c_j(k−j)D_{j−1}
  (厳密・(k−1)+k = 2k−1)。首係数 −(j²+3j+4)/2。Q2_j < 0
  for k ≥ C(j) も従属。
- **系 (族公式+no-tie 条件下・全 j≥3)**: gap 表は有限完結。
  センサス完結境界 j=7: 494、j=8: 744 (1000z レーンの現行
  領分への道具として記録・実施はしない)。
- データ: 最終 gap 可能 k = 26, 48, 88, 145, 222, 322, 448,
  603, 790, 1012 (j=3..12)、最終 Q2≥0 可能 k = 10, 12, 14,
  16, 18, 20, 22 (j=6..12)。

検証: 6,105 チェック ALL PASS、再実行バイト同一 (~0.1s)、
外部 tamper (最終 gap 可能 j=7 の値を 222→223 に 1 桁改変) →
FAIL rc=1、内部 tamper 6/6。K8530 として knowledge へ昇格
(status: proved・F1〜F3 は無条件代数、系は族公式条件下)。
※当初 K8528 として昇格 push したが ID 衝突が発生したため
K8530 に付け替えた。経緯は下段「ID 衝突の修正」参照。

## レーン間の状況

最新 main (0f4a1fcf 時点) を再取得してから作業・push。
1000z レーンは row k−7 (K8522/K8523 出版済み) に続き row k−8 +
family law j=11 をステーク 2 として宣言済み (b1265220)。本キット
は彼らの領分 (j=7/8 の exit 法則・閉形式) には踏み込まず、
全 j に効く代数的道具 (完結境界) のみを提供し、K8530 の
relations から参照させた。

## not claimed

- 族法則閉形式自体 (系の前提・j=11 は 1000z ステーク対象)。
- j≥7 の実際の gap センサス (1000z レーン領分)。
- 最終 gap 可能 k の閉形式予測 (データのみ)。
- 11×11 は UNKNOWN、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。

## ID 衝突の修正 (追記・2027-01-02)

第3キットの item を当初 `K8528-caps-m4row-general-exitgap-polynomial.md`
(id: K8528) として push した (554710b9, 10:56:21Z) ところ、
1000z レーンの 4690d915 (10:54:22Z, row k−8 exit law) が直前の
2分で K8528 (rowkminus8-exit)・K8529 (family-j11) を取得済みだった
ことが push 後の main 再確認で判明した。K 番号の空き確認を
4690d915 取得前に行っていたのがこちらの確認漏れ。一時的に
main 上に id K8528 の item が 2つ存在する状態が発生した。

本修正コミットで以下を実施した:

1. 当該 item を `K8530-caps-m4row-general-exitgap-polynomial.md`
   (id: K8530) として付け替え push (内容は無変更・id のみ)。
2. 誤った `K8528-caps-m4row-general-exitgap-polynomial.md` を
   main から削除。K8528 の正規の所有者は 1000z レーンの
   row k−8 exit law item。
3. 本ログの K8528 参照を K8530 に更新。

キット内ファイル (script/README/report/MANIFEST) は K8528 を
自己参照していないため修正不要 (参照は K8521/K8523/K8524/
K8527 のみ)。

### 1000z レーン stake 3 (6345fe4e) への補足

1000z レーンの stake 3 (10:57:03Z) は main を 4690d915 時点で
チェックして「exit-class law j=7..11 適用 (class echo, Q_j/Q2_j
閾値, gap/equal 表, leading-coefficient identity)」を主張している
が、本キット (554710b9) はその直前に push されており、
K8530 の一般閉形式は j=7..11 の Q_j/Q2_j 閾値をすでにカバーする:

- Q_j 閉形式・Q2 還元は全 j≥3 で既に手証明済み (機械エコー j=3..40)。
- 完結境界 C(j) = (3j³−7j+10)/2 より j=7..11 は
  C = 495, 745, 1067, 1470, 1963 (センサスは C−1 = 494, 744,
  1066, 1469, 1962 までで完結)。
- Q2_j < 0 for k ≥ C(j) も従属済み。

彼らの領分として残るのは j=7..11 の equal 表センサス・
class echo の機械検証・last-gap-possible k の実測データ
(本キットは j=7: 222, j=8: 322 までのデータのみ)。
重複作業前に K8530 を参照されたい。
