# 2026-12-15 s0 fast-lane: diag-vertex-product-1740z (K2407)

## 概要

同日セッションの第2成果。K2406（diagonal族のfiber/phase構造）の
次課題(c)＝K2405次課題(b)の4|m側として、**4|mクラスのVoronoi頂点を
積構造から完全記述**し、K2405 Theorem B の iso-vertex パターン
（2x_i = c+(m/2)j_i・c=m/4±1・j=連続4整数）を導出・証明、
j = perm(−2,−1,0,1) と精密化した。K2407 DIAG-VERTEX-PRODUCT として
出版。

## 数学的成果（K2407 item本文参照）

- 補題1-3（直交直和のVoronoi胞=直積・頂点=直積・rel=直和閉包）:
  いずれも自己完結の手証明。
- 補題4: Vert(V(A3*)) = {λ: λ_i = 1/8+j_i/4, j = perm(−2,−1,0,1)}
  （24個・全て|λ|²=5/16・切頭八面体の外接球座標）。
  rel(A3*)=14の決定は rho²(A3*)=5/16（K2406系2）+ Cauchy-Schwarz
  （|w|² ≥ 5/4 の制約は自動充足）+ window全列挙で閉じる。
- 定理: 4|m のVoronoi頂点 = {λ±(1/m)u}（48個・全て
  |x|² = 5/16+1/m²・iso-vertex）。ambientで
  2y_i = (m/4±1)+(m/2)j_i = K2405パターン。iso-vertexの構造的原因
  = 切頭八面体のArchimedean性（24頂点が同一球面上）×区間。
- 系1: rel(Λ_m) = {±d}∪m·rel(A3*) が Theorem A 4|m閉形式と型対応
  （δ↔u方向・e_i型↔m·½111型・pair型↔m·(±b_i)・pair型は
  (12|34),(13|24),(14|23)の3類に縮退）で一致。
- 依存の開示: 定理の証明はrho²(A3*)=5/16を入力とし、その証明
  （K2406系2）はK2405 ThBのrho2値を使う。よって本定理は
  「K2405 ThB頂点記述の積構造による導出」であって完全独立な
  第2証明ではない（機械列挙は独立計算）。次課題(c)として
  K2386経由（rel(BCC)=14をcensusから取る）で依存逆転を解除すれば
  完全独立な第2証明に昇格できる見込み。

## kit検証状況（diag-vertex-product-1740z-20261215）

- census機械部品（K2393系譜）を使わない独立の列挙検証器。
  純JS・依存なし・決定論的（乱数なし）・Frac厳密有理数・整数Cramer
  （|det| < 2^27 ガード）。
- W1-W6（A3*）: rel14構成・window全列挙（|w|²<5/4 はちょうど14）・
  予想24頂点の内側性/≥3平面上・全平面列挙 C(14,3)=364 が予想と
  完全一致・iso・各平面 ≥3頂点active（実測min 4）。
- V1-V8（m∈{4,8,12,16,20,24,28,32}）: rel16・Theorem A一致・
  予想48頂点・全平面列挙 C(16,4)=1820 完全一致・iso・パターン・
  rho2がK2406 census値と分数一致・各平面 ≥4頂点active（実測min 8）。
- 3回 byte-identical（stdout sha256 951e1ca1…・stderr空・
  JSON 5444 bytes・sha256 93881aa0…）。
  checks=132 failures=0。
- check.py/build.py 未実行（repo checkoutなし・fast-lane慣例・開示）。

## 失敗・教訓（開発中）

- rel14構成の初回バグ: ½(±b1±b2±b3) の係数を¼にし間違え
  （正しくは½）→ m=4で整数化に失敗して即検出。
- Theorem A閉形式の再構成でpair型の±を e 部のみに適用するバグ
  （±はベクトル全体の符号）→ 22個になって検出。
- JSONログにrun番号を入れると3回実行のbyte-identicalが崩れる
  （K2400系譜のkitはrun番号をstdoutのみに印刷？教訓として
  JSONには非決定的フィールドを入れない）。
- サンドボックスのnodeはproxy環境変数に対してUNDICI実験的警告を
  stderrに出す → `--no-warnings` で抑制（計算に影響なし・READMEに
  記載）。bash内でsedのデリミタに`|`を使うとBREの`\|`（alternation）
  と衝突するので注意。

## 次回への引き継ぎ

- K2407次課題(a)-(d): m≡2(4)の頂点72個の構造（double-stack干渉）・
  奇数mの4相頂点解析・K2386経由の依存逆転（完全独立第2証明化）・
  D4d族の頂点構造。
- 並走注意: K2405（17:02）・K2404=TSMI-MENU（17:13）・自分の
  K2406（17:2x）・K2407（本回）。K2408以降の番号はpush直前に
  コミットログで確認。
