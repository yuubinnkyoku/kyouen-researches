# notes-1730z (oddq-q83-stack4)

## 1. セッションの位置づけ

1630z セッション (前半) はフル stack4 (gf4_lite4 + build_geometry_fast4)
で q=83 抽出に成功 (456s・634MB) したが ~17:18Z の sandbox reset で
scripts・outputs・item 草稿をすべて喪失。1630z 継続セッションは
DIVISOR-ORBIT-ZEROSUM (K3204) と q=83 の軽量再検証 (q83_light:
d・tP・DO スイープ・M=6 ブロック) を出版し、**幾何依存部分
(dim/SNF/E3K カーネル構造・SECTOR-IND/TAU-SPLIT) は K3203 として
次回 (本セッション) に回した**。本セッションは 1630z ノートの
再 build 優先順位に従い「fast3 そのまま + GF4 シングルトン化 +
log/alog 26-bit pack」の**最小パッチ**で q=83 を再抽出した。

## 2. Packed26 の実装詳細

- 4 エントリ = 13 byte。エントリ i (i = 4k+r) はバイトオフセット
  13k + 3r・ワード内シフト 2r。5 byte 読みで 26+6 ≤ 40 bit をカバー。
  バッファは ceil(26·size/8) + 8 の slack (最終エントリの 5 byte 読み
  がバッファ末尾を超えないため)。
- 構築は 2 パス: (1) ジェネレータウォークは GF4Lite3 と同一の
  array('i') in-place 方式 (ホットループをパック読み書きで汚さない)・
  (2) alog は 4 エントリ一括パック (順序)・log は順走査パック
  (log[xx] ≥ 0 の位置のみ書き込み・ランダム書き込み)。
  構築中 peak = 両 array + 片方の packed (q=83 で 534MB 実測
  518MB)・定常 308MB。
- log[0] センチネル: packed は 0 初期化のため log[0] は 0 (元は −1)。
  1630z 監査を再実施: mul/inv は a==0 ガード・LazyFrob は a==0 ガード・
  oddq_census_q19._patch_pow は a==0 ガード・log0/alog0 ヘルパは
  パイプラインから未使用。log[0] を読む経路は存在しない。

## 3. GF4 シングルトン

0400z パイプラインは GF4(q) を 2 回構築する (cprime_data.extract の
F0 と oddq_norm_model.build の F)。GF4Singleton は per-q キャッシュで
同一インスタンスを返す (−380MB・ウォーク 1 回分 −165s)。
apply_patch (oddq_census_q19) はクラスに _pow を patch するため
シングルトンでも正しく動作する (構築中の _generator は
'log' not in self.__dict__ で _pow_slow にフォールバック)。

## 4. 実測 (q=83)

- 抽出 509.7s・peak 818MB (ウォーク+パック ~4.5 min・点構築+線構築
  ~5.5 min・census 残り)。1630z フル stack4 (456s・634MB) より
  遅いが低い実装リスクで目標を達成。フル stack4 の追加削減
  (point_lines 遅延化・key2line) は q=89 で必要になる見込み。
- 全数値が 1630z Knowledge 記録と一致 (dim 2・detE 2^43·1075033²・
  detC 2150066²・SNF・原子・s 恒等・[M,S,M])。決定論的パイプラインの
  cross-reset node-exact 再現を q=83 でも実証。

## 5. analyze_q71_post.py ker_analysis の潜在バグ (erratum・出版結果への影響なし)

1550z 出版の analyze_q71_post.py の ker_analysis は
`minsupp = [S for S in ker_sets if len(S) == 3*atom_size]`
で最小サポートを抽出するが、これは **k=2 (q=59 構造・サイズ 3×5=15)
には正しく、k=1 には誤り** (k=1 の最小サポートは 2×atom_size = 2h/3・
3×atom_size = h は T 全体でカーネルベクトルにならない)。
q=71 は dim 0 でこのブランチが走らなかったため、**出版済みの
いずれの結果も汚染されていない**。本キットの analyze_q83_post.py は
`(k+1)*atom_size` に修正した (k=1 → 2h/3 = 28・k=2 → h/2 = 15。
q=11 で minsupp 3 本・原子 = 補集合 [2,8],[1,7],[0,6] が 1550z
atoms_all.json と一致することで修正を検証)。

## 6. 検定結果の詳細

- SECTOR-IND: 例外 {11,17,41,59,83} すべて SI0/SI1/SI1b/SI2 True・
  dim 0 素数 {5,23,29,67,71} すべて False。
- TAU-SPLIT: q=83 gS=2 gM=2 Δ=0・TS0-TS4 全 True・接線相関 True。
- GF(2): q=83 f(S)=1 f(M)=1・G0-G5 全 True。P2 pinned 予測
  (|S_r|=14 → 1) と P3 (dim>0 → f(M)=f(S)) の両方が的中。
- DIVISOR-ORBIT: pass = {1,2,3,4,6,7,12,14,21,28,42} = 真因数集合・
  converse OK (1630z q83_light と一致)。
- ATOM-ORBIT: 原子 = M=6 ブロック (atom_equals_block_k1=True)・
  ブロックは 1630z 記録の B1/B2/B3 と完全一致・MO5 s-ブロック公式
  一致 (恒等)。

## 7. 次の一手

- **q=89** (89 ≡ 17 mod 24・陽性クラス・E3K は k ∈ {1,3} を許容):
  k=3 なら CR3-K は v2(det C) = 12・gap = 6・e2 = [1,1,2,2,3,3] を
  予測 (初の k=3 テスト)。最小 stack4 での見積もり peak は
  q=83 の 818MB × (幾何 CSR が (90·7922)/(84·6889) ≈ 1.32 倍・
  場テーブル 408MB) ≈ 1.0-1.1GB で memcg 1040MB に対し危険域。
  OOM したら 1630z フル stack4 の point_lines 遅延化
  (build_geometry_fast4) を実装する。
- U1 残穴 q=73, 79 は 3∤h で dim 0 が E3K 必要条件から確定済み
  (conjectured) だが det E ≠ 0 の有限証明書には抽出が必要
  (q=73 は q=83 より軽い・~6 分)。
