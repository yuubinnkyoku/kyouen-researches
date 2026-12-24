# oddq-q89-fast5-1730z-20261224

q=89 抽出用 fast5 スタック (1730z fastlane・本セッション)。
**検証済みツールの先行出版** (抽出の成否にかかわらず:
~18:38Z の stack4 OOM と ~18:54Z の sandbox reset (2 回目・
fast5 q=89 抽出実行中 ~896MB で喪失) の教訓適用)。

## 背景

最小 stack4 (K3203: fast3 + GF4 シングルトン + 26-bit pack) は
q=83 では 510s・peak 818MB だったが、q=89 では OOM kill
(anon-rss 1020MB vs memcg 1040MB・~18:38Z)。内訳: GF4 表
~408MB + line_flat ~257MB + point_lines 転置 pl_flat ~257MB +
点構造 ~150MB。1630z フル stack4 の point_lines 遅延化は
ソースを reset で喪失済み。本キットは転置を**完全廃止**する
fast5 スタックで対処する。

## fast5 の本体

**key2li 線復元補題 (proved, elementary)**: line_list に保存
された各点はその線を張る 2 次元 GF(q) 部分空間のスカラー倍
ベクトルであり、fast3 の RREF キー (2x4 行列の行空間ごとに
一意) は線を一意に決定する。よって 2 点 p≠q を通る唯一の線は

    key2li[line_key(coords(p), coords(q))]

で復元できる。これにより point->lines 転置 (q=89 で ~257MB)
は不要になる。**V1b で全線について exhaustively 検証**
(q=7,11,13 の全 400/1464/2380 線で key2li[key(最初の 2 点)]
== li)。

fast5 の変更点 (fast3 に対して):
1. 重複除去構造を set ではなく dict key2li (key -> 線 index)
   として保持 (~95MB・転置の代替)、
2. pcnt/pl_flat/pl_off を構築しない (−260MB)・
   G['point_lines'] = None、
3. sig_line を key2li 経由で計算、
4. point_list/sig_point/point_orbit/sig_line/line_orbit を
   array('i') 化 (−90MB)。

転置消費者は外で再実装:
- oddq_census_key.structure (tlo を key2li 経由・他は
  oddq_census_lowmem の byte-faithful copy)、
- oddq_verify_flat.verify_cmat_flat (line_flat の単一パスで
  cmat == nmat を検証・q=89 で 64.2M エントリ・追加メモリ 0)。

見積もり peak ~900MB < memcg 1040MB。

## 検証 (verify_fast5.py ALL OK・outputs/verify_fast5.log)

- **V1** 幾何深一致 vs fast3 (q=7,11,13): point_list・
  line_list (flat+off)・point_orbit・line_orbit・sig_point・
  sig_line・P・L すべて一致。
- **V1b** 全線 key 復元 (上記・exhaustive)。
- **V1c** census 深一致: oddq_census_key.structure (fast5 幾何)
  vs oddq_census_lowmem.structure (fast3 幾何・転置あり) が
  完全同一の出力 (q=7,11,13・do_B5=True)。
- **V1d** 検証器一致: verify_cmat_flat と元 verify_cmat が
  同じく True (q=7,11,13)。
- **V2** フルパイプライン: fast5 バインディングで
  cprime_data.extract を実行し、出版済み cprime_small.json と
  q=11,13,19 で time 欄を除き深一致。

## 同梱の一般 k ポスト解析ツール (q=89 は k=3 予測のため必須)

- **snf_local2.py**: 整数 SNF の厳密計算 (局所 Smith 消去
  Z/p^E・最小付値 pivot・行掃除は列操作で trailing block を
  更新し列掃除は更新不要)。corank-profile 法 (指数 ≤ 2 限定)
  を任意指数に一般化。自己検証 6/6: M'_59=[2,2,17900,17900]
  (e2=[1,1,2,2])・M'_71=[95,95,6935,6935]・M'_83=[2150066,
  2150066]・C_67=[3262569,3262569]・C_83=[2150066,2150066] +
  合成大指数テスト diag(2,4,8,16,32,64,3,9) のユニモジュラ
  共役 (nonunit [2,4,8,16,96,576])。
- **analyze_q89_post.py**: 全構造検定を 1 パスで (P-A..P-L):
  det/SNF(C)/SNF(M') (snf_of)・CR3-K (k=dim/2・v2 pred k(k+1)・
  gap pred k(k−1)・e2 pred [1,1,..,k,k])・カーネルサポート
  全列挙 (2^dim−1)・**column-equivalence 原子** (ker 基底の列
  タプルで pairs を group)・E3K-S セクター純度・機能トリプル
  {f,g,f+g} (dedupe・per-triple 1S+2M)・s 作用・SZ4・GF(2)
  P1/P2/P3・TAU TS0-TS4 (bulkM/tangM 相関込み)・ATOM-ORBIT
  (M=6 ブロック・atoms/block・s-ブロック公式)・DIVISOR-ORBIT
  全 M スイープ。シェイクアウト完了: **q=83 (k=1) と q=59
  (k=2) で出版済み値を全項目再現** (atoms は atoms_all.json と
  集合として完全一致・q=83: TS0-4 全 pass・g(S)=g(M)=2・
  f(S)=f(M)=1・divisor pass 集合一致。q=59: e2=[1,1,2,2]・
  v2=6=k(k+1)・gap=2・2 トリプル各 1S+2M・atoms/block=[2,2,2]・
  s_block 一致)。

## 予測 (すべて conjectured・抽出がテスト)

- q=89 ≡ 17 mod 24 (mod-24 陽性クラス) → 影例外予測。
- h=45・3k | h → k ∈ {1,3}: k=1 → dim 2・k=3 → dim 6
  (E3K は k=3 を予測: 9 原子×サイズ 5)。
- k=3 なら CR3-K は v2(det C)=12・gap=6・e2=[1,1,2,2,3,3]
  (初の k=3 テスト・snf_local2 が必要)。
- GF(2) P2: |S_r|=15 → f(S)=0 (q=83 の 1 と違い偶数側)。
  dim>0 なら P3 より f(M)=0。
- ATOM-ORBIT k=3 予測: M=6 ブロック (サイズ 15) は各 3 原子
  (3:1 細分)・機能トリプルは 3 本各 1S+2M。
- dim=0 なら mod-24 陽性クラスの反例 (大ニュース)。

## 結果 (q=89 抽出・computed・19:16:44Z 完了)

抽出 601.5s・peak RSS 877MB (memcg 1040MB 内・見積もり
~900MB どおり)。**dim ker B(E_89) = 6** — 6 番目の影例外
{11,17,41,59,83,89}・**初の k=3 データ点**。89 ≡ 17 mod 24
陽性クラスの 2 回連続的中。E3K dim=2k・3k|h 的中。

**反例 (k=3 で falsified)**:
- **CR3-K**: v2(det C)=8 ≠ k(k+1)=12・gap=2 ≠ 6・
  e2=[1,1,1,1,2,2] ≠ [1,1,2,2,3,3] (k=1/2 で成立していた
  式が初テストで破綻)。
- **E3K 原子式**: 15 原子 × 3 (=h/15)・予測 9 × 5 (=h/9)。
  原子数系列 3,6,15 = 3·(1,2,5)。
- **機能トリプル 0 本** (予測 3・k=1:1・k=2:2)。
- **GF(2) P2**: f(S)=1 vs pinned |S_r|−1=14≡0
  (q≥11 で初の反例)。
- **TS1/TS3/SI1b の定数「≡2」**: g(S)=g(M)=0
  (|M|=30≡2 mod 4・f_M≡1 → A_j≡0 mod 4)。「≡2」は
  A_j ≡ |M|−2c (mod 4) の c・|M| 依存で非普遍。

**生存**: dim=2k・v2−dim∈{0,2} (8−6=2)・det E=−2^52·5^3·
71^2·16111^2 = −2^44·det C (CR2/CR4 ✓・**U1 有限証明書 q≤89 全 23 素数完成**:
1850z が 73/79 穴埋め・q=89 が最後のピース)・
det C=2^8·5^3·71^2·16111^2 (**非平方**・平方クラブ不変)・
SNF(C)=SNF(M') nonunit [2,2,2,2,22877620,114388100]
((a,5a) 型・det M'=−det C)・63 サポート全零和 (18×25+24×30+
30×3+36×5)・零和原子分割・セクター純度 (5S+10M・n_M=2n_S)・
s 原子置換 (7 transposition + 1 固定・s-block 公式 ✓)・
SZ4 (|S_r|=15・|M|=30)・SECTOR-IND GF(2) 定式化 ✓・
P1/P3・TS0/TS2/TS4・ATOM-ORBIT (atoms/block=[5,5,5] 均一)・
DIVISOR-ORBIT (pass=真因数集合・converse OK)。

詳細は outputs/q89_post.json・cprime_core_q89.json・
K3206 item・claim/log 更新。

## 実行方法

    cd <kit root>  (依存を scripts/ に配置後)
    python3 scripts/verify_fast5.py          # ~4 min
    setsid nohup bash -c 'cd <workdir> && exec python3 scripts/extract_q89.py 89' \
        > outputs/extract_q89_fast5.log 2>&1 < /dev/null &
    # ~20-25 min・peak ~900MB 予定
    python3 scripts/analyze_q89_post.py 89   # 抽出後

依存は MANIFEST-dependencies.txt 参照 (すべて出版済みキットに
byte-identical copy がある)。
