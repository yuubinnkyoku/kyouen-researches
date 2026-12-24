# Claim: q=89 出版結果の独立検証 (42/42) + q=73/79 クロススタック二重確定 — K3208 — 1915z 2026-12-24

Status: CLOSED（K3208 として出版。キット:
research/experiments/oddq-q89-verify-1915z-20261224/、
log: research/log/log-2026-12-24-oddq-q89-verify-1915z.md）

高速レーン 1915z セッション。セッション開始時 (~19:14Z)、
q=73/79 (U1 残穴) が未着手だったため fast5 での抽出を
開始したが、実行中に並走 2 セッションが相次いで出版:
1850z が K3205 (q=73/79・stack4・19:24:36Z)、1730z が
K3206 (q=89・fast5・19:27:24Z)。両計画タスクが取られた
ため、本セッションの独自価値を (1) 実行中だった抽出の
**異スタック二重確定**への転用 (q=73/79) と (2) **単一
抽出に基づく q=89 大反例結果の独立検証**に切り替えた。
出版データ・相手キット・相手 item には一切非接触
(collusion 回避)。

**成果 1: q=89 全主張の独立検証 (computed・42/42 PASS)**

K3206 の数値は全て単一の 1730z fast5 抽出
(cprime_data_q89.json) に基づくため、そのデータ JSON のみ
から**抽出・解析スタックを一切 import しない新規実装**
(verify_q89_independent.py) で全主張を再導出した:

- 新規実装: E 再構成 (rows/pairs/sec/tang_D 仕様)・
  ビットマスク GF(2) Gauss カーネル・Fraction Gauss 行列式
  (出版は Bareiss)・古典反復 gcd SNF (出版は snf_local2)。
- 実装検証 10/10: 出版値 q=11,13,17,19,59,67,71,73,79,83
  (dim ker B・det C・SNF nonunit) を全て再現してから
  q=89 に適用。
- **42 検査全 PASS**: dim ker B(E_89) = 6・
  det C = 2^8·5^3·71^2·16111^2 (非平方)・det M' = −det C・
  SNF nonunit [2,2,2,2,22877620,114388100] (a,5a 型・
  **SNF は 3 手法 (古典反復 gcd・snf_local2・corank-profile)
  クロス一致**)・e2 = [1,1,1,1,2,2]・CR3-K k=3 反証 3 種
  (v2 8≠12・gap 2≠6・e2 ≠ [1,1,2,2,3,3])・15 原子 × 3
  (出版 atoms_all と集合一致・E3K 原子式 9×5 は反証)・
  セクター純度 5S+10M・s 作用 7 transposition + 1 固定
  (原子 {4,19,64})・63 サポート全零和 + サイズ
  ヒストグラム一致・SZ4・GF(2) P1/P3 + **P2 初反例確定**
  (f(S)=1 vs pinned 0)・SI0・TS0/TS2/TS4 + g(S)=g(M)=0・
  ATOM-ORBIT [5,5,5] + s-block 公式・DIVISOR pass =
  真因数集合 + 出版一致・det E = −2^52·5^3·71^2·16111^2
  (**U1 有限証明書 q≤89 全 23 素数完成**の最終ピースを
  独立実装で確定)・CR2 比 det E = −2^44·det C・
  機能トリプル 0 本。

**成果 2: q=73/79 クロススタック二重確定 (computed)**

出版 (K3205) は stack4 最小構成、本セッションは**異幾何
実装** fast5 (point_lines 転置完全廃止・key2li 線復元) で
q=73 (278.7s・peak 418MB)・q=79 (371.0s・peak 540MB) を
再抽出 (両方 dim ker B = 0):

- **cprime_data JSON が time 欄を除き深一致** (q=73: 37
  pairs・1332 sec エントリ・q=79: 40 pairs・1560 sec
  エントリ・全フィールド)。抽出時間は出版と独立
  (279.2s/382.9s) で別ランであることを確認。
- post 値全一致: det C = 3·226663² (q=73)・
  −16406623² = −(257·63839)² (q=79)・SNF
  [1^35, 226663, 679989] / [1^38, 16406623, 16406623]・
  e2 = []・v2・CR3・DIVISOR pass 集合 (出版
  divisor_orbits JSON と直接一致)。
- **SNF クロス手法一致**: 本セッション snf_local2 (局所
  Smith Z/p^E) vs 出版 corank-profile 法。

**erratum (本キット内で発見・出版結果への影響なし)**:
キット組立時、pub1850_cprime_data_q73/79.json として誤って
本セッション自身の抽出ファイルを配置していた (出版キット
MANIFEST との sha256 不一致で発覚: 111c3f95/018837ca vs
正 ce99ec35/a3becaae)。真の出版ファイル (1850z キット
outputs/ と byte-exact) に差し替えて比較を再実行し、深一致
+ post 全値一致を確認した。誤配置版での比較は mine-vs-mine
の無効比較であり、compare_q7379.json は正規版で上書き済み。
**教訓: 「比較した」の証拠は入力 sha256 を出版キット
MANIFEST と突合してから**。

**追補 (同一セッション・出版後)**: q=89 幾何自体の再検証を
実施。出版キット依存の byte-exact fast5 スタックで
extract_q89.py 89 を再実行 (585.7s・peak 877MB) →
**cprime_data が出版と time 欄除き深一致** (45 pairs・1980
sec エントリ)・core 値 (dim=6・detE・detC・CR3) 一致。
(compare_q89_reextract.py・compare_q89_reextract.json 追加)
これで q=89 の全チェーン (幾何 → データ → 主張) が独立
確認された。幾何の異実装クロスチェックは q=73/79 のみ。

検証: 上記はすべて決定論的有限計算 (computed)。生存/反例
ラベルの帰属は K3206 のまま。
