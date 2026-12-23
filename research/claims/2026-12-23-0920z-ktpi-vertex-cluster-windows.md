# Claim: 頂点クラスタ窓の5-coset位置格子・辞書ピン止め・厳密勝者形式 — 0920z 2026-12-23

Status: CLOSED (complete; proof note, verifiers, outputs and docs published)

高速レーン 0952z並走セッションとの衝突確認済み: K3044（fold値ベース）
と本主張（位置格子ベース）は族単位で厳密に一致。本claimは
K3044を消費せず、独立導出の相互検証+追加価値
（位置格子定式化・辞書ピン止め・厳密閉形式465レイ検証・交点ブラケット）
を出版する。
K item: K3045（push直前にsearch_code+直接パス照会+list_commitsで空番確認）。

## 主張

1. **[PROVED] 5-coset位置格子（クリーンドメイン）**: 辞書rungの
   折り返し位置 p(r)=dist(r,ρℤ) は全て Λ=ℤ+{0,±s*,±2s*} に乗る
   （m∈{0,1,2}、バンド非依存、頂点は位置0、対角候補c_m族はΛ外）。
   gap列はs*レジーム別に確定（5レジームの表はK3045）。
2. **[PROVED] 片側窓マスター公式**:
   W=2N^k sin(σφ)max(|cos 2cφ|,|sin 2cφ|)。全候補点が半径N^kの円上
   （xa_r=N^k|sin 2rφ|）による和積公式のみの導出。
3. **[PROVED] 辞書ピン止め**: coset実現キャップが同一窓タイプの
   勝者を最大移動wにピン止め、8族 F/E/G/J/H/H'/I/Em を単一移動に
   確定。rung集合・閉形式・存在条件（E/F/G/J/H/H'/Em: n≤6、I: n≤5、
   Emフォールバックはn=6限定）を決定。D_nはs*>1/4で楔状に破られる。
4. **[PROVED] NOFAIL系**: s*∈(1/4,1)・band n∈[0,6]・クリーンドメイン
   （t≥18 かつ ρ/4−3>2n+2.5）で verdict=NOFAIL が厳密に成立
   （K3044 §10 と独立な証明経路）。
5. **[PROVED-1] 勝者写像**: diag|F|E|diag|G|J|diag|H|H'|diag|I。
   8交点定数（c_1=1−√2/2, c_2=√2/4, c_3=(4−√2)/6, c_4=(2+√2)/6,
   c_5=1−√2/4, c_6=√2/2, c_7=1−√2/8）はK3044 §9と完全一致
   （独立導出の相互検証）。
6. **[COMPUTED] 検証**: 465新規レイ+既刊37レコードで勝者判定が
   厳密閉形式により全一致（fam勝利: rung同一性+閉形式、
   diag勝利: tp包絡同点）。P0閉形式相互検証525チェック
   （max rel dev 1.409e-13）。交点ブラケット:
   c_1∈(0.29216,0.29541)、1/3∈(0.33195,0.33537)、
   c_2+O(φ)シフト∈(0.35360,0.35372)（K3044の観測 c_2+5e-5@t=1012
   と整合）、c_3∈(0.42932,0.43255)。

## エビデンス

- 証明: research/experiments/ktpi-vertex-cluster-windows-0920z-20261223/
  notes/vertex-cluster-windows-proof.md（§1-10、K3044との族単位対応表
  を含む、英語）。
- 検証器: scripts/vertex_windows_verify.py（P0-P5）。出力は
  outputs/vertex-windows-verification.txt。tscan slim 7ファイル
  （467レイ、新規）を同梱。依存データは0421z/0520zキット既刊slim
  （再出版なし）。ray_sweep_gen.py/tscan_rays.py は0421z出版版の
  実コピー（0652z/0853z慣行）。
- MANIFEST-sha256.txt（キット全15ファイル）で固定。

## エピステミック注記

- 格子・マスター公式・ピン止め・族恒等式・NOFAIL系は明示的
  クリーンドメインで[PROVED]。勝者写像は一階で[PROVED-1]
  （有限φでO(φ)シフト）。検証・ブラケットは[COMPUTED]。
  検証の勝者判定自体は各レコードで閉形式により厳密。
- band−1ミラー8件（σ<1/4）は理論範囲外として明示
  （minTTはK3042 Part F・verdictはK3044 §8/§10で被覆）。
- K3039/K3041/K3042/K3043/K3044の[PROVED]群・[COMPUTED]結果は
  不変・不消費。b_n=√2/8全称は引き続き[CONJECTURE]（本主張は触れず）。
- 11×11接続はper-ray O(1)窓予測の記録のみ（3窓構造変更なし。
  11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch不変）。
