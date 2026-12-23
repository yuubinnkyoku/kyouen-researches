# 頂点クラスタ窓理論: s*∈(1/4,1) の5-coset位置格子・辞書ピン止め・厳密勝者形式 — 0920z 2026-12-23

高速レーン 0920z セッション。s*∈(1/4,1) の頂点クラスタ窓の全構造を
位置格子ベースで独立導出し、465レイ+既刊37レコードで厳密検証した。
K item: K3045（push直前に空番再確認）。

**重要（並走との関係）**: 本セッションの理論導出と並走して、0952zセッションが
同じ構造をfold値ベースで独立導出し、09:59Z に K3044
（sstar-hi-range-winner-map、commit 38eb4ac5）として出版した。
両導出は族単位で厳密に一致する（本キット notes §8 に対応表:
F_n=VFAM(4n+2)・E_n=D@(4n+2)・G_n/J_n=R1+(4n+2)・H_n/H'_n=VFAM(4n+4)・
I_n=D@(4n+4)・Em(n=6)=D@(4n+2)、8交点定数も完全一致）。
K3044に対する本キットの追加価値は
(a) 5-coset位置格子の定式化と辞書実現キャップによるピン止め補題、
(b) 勝者判定の一階漸近ではなく厳密閉形式での465レイ検証
    （K3044は81レコード・leading order 76/81）、
(c) t≤2500の交点ブラケット（c_1, c_2+O(φ)シフト, c_3, 境界1/3）、
(d) K3044キットの交点bracket設計29レイ（hi-rays）の厳密閉形式による
    相互検証 28/28 PASS と c_1..c_7 全交点ブラケット
    （K3044のleading不一致5件は厳密判定では0件、c_4/c_6のシフト観測を
    定量確認）。

## 主結果

1. **[PROVED] 5-coset位置格子**: 辞書rungの折り返し位置
   p(r)=dist(r,ρℤ) は全て Λ=ℤ+{0,±s*,±2s*} に乗る（バンド非依存）。
   頂点は位置0、対角候補c_m族はΛ外（K3039領域）。
   s*レジームごとのgap列を決定（notes §2 の表）。
2. **[PROVED] 片側窓マスター公式**:
   W = 2N^k sin(σφ)·max(|cos 2cφ|, |sin 2cφ|)（σ=スパン、c=中心）。
   和積公式のみ、単調性不要。全候補点が半径N^kの円上にあることによる。
3. **[PROVED] 辞書ピン止め**: cosetごとの実現キャップ
   （coset-2s*: m∈[−1,2n]、coset-1−s*: m≤20−n、coset-s*: m≤n+20、
   coset-0: low rung ≤min(20,ρ/2)）が同一窓タイプの勝者を最大移動wに
   ピン止めし、各族を単一移動に確定させる。
4. **[PROVED] 族恒等式**: F/E/G/J/H/H'/I/Em の8族について
   rung集合・閉形式・存在条件（E/F/G/J/H/H'/Em: n≤6、I: n≤5、
   Emフォールバックはn=6限定）を決定。全てW5位置ベースと積公式の
   相互検証済み（P0: 525チェック、max rel dev 1.4e-13）。
   D_n（K3039）はs*>1/4で楔状に破られる（coset-2s*点がD_n弧に侵入）。
5. **[PROVED] NOFAIL系**: s*∈(1/4,1)・band n∈[0,6]・クリーンドメインで
   verdict=NOFAIL が厳密に成立（E_n/H_n/H'_n/I_n/Emフォールバックの
   いずれかが常に存在し W<minTT）。K3044 §10 と独立な証明。
6. **[PROVED-1] 勝者写像**:
   diag|F|E|diag|G|J|diag|H|H'|diag|I、交点定数は K3044 の8定数と
   完全一致（c_1=1−√2/2, c_2=√2/4, c_3=(4−√2)/6, c_4=(2+√2)/6,
   c_5=1−√2/4, c_6=√2/2, c_7=1−√2/8）。
7. **[COMPUTED] 検証**: 465新規レイ（tscan A/B/C、band 0-2、t∈[30,2500]）
   +既刊37レコード。勝者判定は全レコードで厳密閉形式により一致
   （fam勝利: rung同一性+閉形式、diag勝利: tp包絡同点）。
   ブラケット: diag|F∈(0.29216,0.29541)∋c_1、F|E∈(0.33195,0.33537)∋1/3、
   E|diag∈(0.35360,0.35372)∋c_2+O(φ)シフト（K3044の観測 c_2+5e-5@t=1012
   と整合）、diag|G∈(0.42932,0.43255)∋c_3。
   band−1ミラー8件は範囲外（σ<1/4、K3042 Part F・K3044 §8/§10で被覆）。
8. **[COMPUTED] 0952z hi-rays の相互検証（パート2）**: K3044キットの
   交点bracket設計29レイ（hi-rays-slim.jsonl）を本キットの厳密閉形式で
   再検証し 28/28 PASS（1件はs*<1/4で範囲外正しく判定）。
   K3044の勝者写像[LEADING]の5件不一致（c_2,c_4,c_5,c_6近傍）は
   厳密判定では0件に解消。新規ブラケット:
   diag|F∈(0.29173,0.29434)∋c_1（tscan Bより狭い）、
   diag|G∈(0.42889,0.43142)∋c_3、G|J∈(0.49962,0.50008)∋1/2、
   H|H'∈(0.66474,0.66681)∋2/3、diag|I∈(0.82267,0.82453)∋c_7、
   band 1でも diag|F∋c_1・diag|I∋c_7。c_4・c_6のブラケット端は
   K3044の観測シフト（c_4+7e-5@t=27→J勝ちレイがs*=0.56911、
   c_5−1.8e-4@t=125→H勝ちレイがs*=0.64627、
   c_6+1.6e-4@t=668→H'勝ちレイがs*=0.70727）と正確に一致し、
   O(φ)シフト観測を独立に定量確認。

## 構成

- notes/vertex-cluster-windows-proof.md: 英語証明ノート（§1-10。
  5-coset格子・マスター公式・ピン止め・族恒等式・クリーンドメイン・
  NOFAIL・勝者写像・K3044対応表・検証・限界）。
- scripts/vertex_windows_verify.py: 検証ドライバ P0-P5。
- scripts/hi_rays_xcheck.py: 0952z hi-rays 29レイの相互検証ドライバ
  （パート2。hi-rays-slim.jsonl は K3044 キット既刊、引数で指定）。
- scripts/ray_sweep_gen.py, tscan_rays.py: 0421z出版版の実コピー
  （tscan_rays.py は ray_sweep_gen.py を相対参照）。
- scripts/slim_jsonl.py: slim化スクリプト（0421z慣行）。
- outputs/vertex-windows-verification.txt: 検証出力（P0-P5）。
- outputs/hi-rays-xcheck.txt: 0952z hi-rays相互検証出力（28/28 PASS・
  c_1..c_7全交点ブラケット・band 1ブラケット）。
- outputs/tscan-*-slim.jsonl: 新規467レイ（slim形式7ファイル）。
  内訳: tscan-a-broad 270（s*∈(1/4,1/2), band 0-2, t∈[30,400]）、
  tscan-b1/b2/b3/b3-ediag/b4 106（交点ブラケット設計、band 0、
  t∈[401,2500]）、tscan-c-high 111（s*∈(1/2,1), band 0, t∈[30,250]）。
- outputs/MANIFEST-sha256.txt: 収録ファイルのsha256。
- 依存データ（0421z/0520z既刊slim 6ファイル）は再出版しない。

## 再現手順

```
python3 scripts/vertex_windows_verify.py <0421z-kit-data-dir> <slim-dir> out.txt
# <0421z-kit-data-dir>: 既刊slim 6ファイル（sweep-16x5, sweep-38x12,
#   sweep-710x226, tscan-901-1400, tscan-big-hits, tscan-rays）のあるディレクトリ
# <slim-dir>: outputs/（tscan slim 7ファイル）
```

## エピステミック注記

- 格子・マスター公式・ピン止め・族恒等式・NOFAIL系は明示的
  クリーンドメイン（t≥18 かつ ρ/4−3>2n+2.5、n=0:t≥18, n=2:t≥25,
  n=6:t≥45）で[PROVED]。勝者写像は一階（O(φ)補正あり）で[PROVED-1]。
  465レイ検証・ブラケットは[COMPUTED]。
- 勝者判定自体は各レコードで閉形式により厳密（leading map による
  近似ではない）ため、検証の一致は有限φでの厳密一致。
- K3039/K3041/K3042/K3043/K3044の[PROVED]群・[COMPUTED]結果は
  不変・不消費。b_n=√2/8全称は引き続き[CONJECTURE]（本キットは触れず）。
- 11×11接続: per-ray O(1)窓予測（ZS・ピン止め族窓・min-μ対角の3窓）は
  変更なし。11×11空盤UNKNOWN不変・verdicts不消費・
  adoption-pending scratch不変。
