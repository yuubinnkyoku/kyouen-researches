# 2027-01-02 0945z fast lane — caps m4 exit class law + gap finiteness (2nd kit)

## コンテキスト

0945z 高速レーンの第2成果物。第1キット (gendelta-fullrev-exitcensus,
commit 3b0f9372, K8524/K8525/K8526) の隣接exit三値センサス (K8526,
k=9..60 の有限記録) を、閉形式導出に昇格させ gap 表を全 k≥9 で
完全化したもの。

## 環境障害からの復旧

本セッション途中で実行環境がリセットされ `/home/user/work/` が
一時全消滅した。t35 エンジン (verify_t35exact.py, blob
3f36104fef5db16957c966242804072d8c0546fe) とその出版出力は
GitHub main から再取得して blob SHA ピン一致を確認済み。
第2キットのスクリプトは本セッションで設計どおり再書き込みし、
第1キット (main 反映済み・afdf9941ca993ee5191e3c9ea51f8129dee3168f)
と K8521/K8526 アイテムを GitHub から取得して規約
(make_builders/build_family/row_nc/Nstar・不等号規約・族法則閉形式
t_{k−j,j} = c_j(k−j)(k−1)^{k−1}/(k^{k−j+1}D_j(k))) を照合の上
実行した。rowkminus6 キット (d1e13b44...) は本キットには不要。

## 成果物

kit `research/experiments/caps-m4row-exitclass-law-20270102/`
(4 ファイル + MANIFEST):

- **クラス法則 (手証明)**: N_{j−1}*−N_j* = ⌊δ_j⌋+1−[{A_{j−1}}>{δ_j}]。
  no-tie (K8521) で N_j*=⌈A_j⌉ となることから、隣接exitの三値
  クラスは (δ_j, {A_{j−1}}) のみで決定。証明は閉形式のある
  任意の j に一般 (j≤6 不使用)。機械エコー: j=3..6, k=9..200
  で整数センサスと完全一致、float margin ≥1e-6。
- **gap 有限性**: gap ⟺ 厳密多項式条件 Q_j(k)≥0。
  Q_j の手証明閾値 27/49/89/164、機械の最終 gap 可能 k
  26/48/88/145 → K8526 gap 表は k≥9 で完全 (以後永不)。
- **二重gap 不存在**: Q2_j 手証明閾値 5/7/9/11、唯一候補
  (j=6, k∈{9,10}) は {A_5}>{δ_6} で除外 → 三値性は
  全 k≥9 で厳密 (hand-complete)。
- **equal 表拡張 (データ)**: k=9..200 で j=3 {52,58,97,123,129,
  138,160,198}、j=4 {102,111,139,159,169,176,186}、j=5 {158}、
  j=6 {}。equal は δ<1 で有限完結しない (gap のみ有限完結)。
- P1: 族法則閉形式 (j=3..6) を blob ピン t35 エンジンに再アンカー
  (k=9..60、次数 j・サポート・基底 k+12 で t 一致)。
- G1: R_{j−1}/R_j = 1+Δ_j/(k c_j(k−j)D_{j−1}) の厳密有理恒等式
  (j=3..6, k=9..200)。

検証: 196,315 チェック ALL PASS、再実行バイト同一 (~31s)、
外部 tamper (Q_3 係数 1 桁改変) → FAIL rc=1、内部 tamper 6/6。
K8527 として knowledge へ昇格 (status: proved・族公式条件下)。

## レーン間の状況

push 前に最新 main を再取得: 1000z レーンが 83f9e59b で
row k−7 exit law + family law j=10 + dominance window j=10
(K8522/K8523) を出版済み、b1265220 で row k−8 + j=11 を
ステーク 2 として宣言済み。よって j=7,8 の隣接exitクラス法則
適用には手を付けない (本キットのクラス法則証明は一般 j に
働くため、同レーンが D_7/D_8 閉形式に対して直接適用可能と
K8527 の relations に明記)。0915z 長期レーンは n11 xcheck
(batch 12, 13) を継続中で caps m4 には触れず。キットパス・
K 番号の衝突なし (K8527 は空き)。

## not claimed

- 族法則閉形式自体の k>60・j≥10 への外挿 (j=10 は K8523 で
  検証済み、j=11 は 1000z ステーク対象)。
- equal 表の全称化 (有限完結しないため不可能)。
- 11×11 は UNKNOWN、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。
