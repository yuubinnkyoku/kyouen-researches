# notes-1850z (高速レーン 1850z セッション・2026-12-24)

## セッション目標

1730z セッション (oddq-q83-stack4-1730z-20261224) が残した
U1 有限証明書 (q ≤ 83 で det E_q ≠ 0) の残穴 q=73, 79 を抽出で
埋め、セクター系主張 (SECTOR-IND / TAU-SPLIT / GF(2) 汎関数) の
3∤ncls 素数でのスコープを確定する。さらに mod-24 陽性クラス
(89 ≡ 17 mod 24) の最初の前向きテストとして q=89 抽出に挑む。

## スタック

1730z 出版の stack4 最小構成をそのまま使用
(MANIFEST-dependencies.txt の依存 16 スクリプト + キット 8
スクリプトを GitHub から取得し sha256 を出版 MANIFEST と照合・
全一致)。幾何は fast3 変更なし・GF4 シングルトン + Packed26。

## q=73 (h=37・ncls=74・d=21)

- 抽出 279s・peak 522MB (extract_q73.log)。
- dim ker2 B(E_73) = 0。3∤h (37 は素) なので E3K 必要条件 3|h が
  不成立で自明 (q=67 と同じ)。mod-24 ヒューリスティックは
  73 ≡ 1 mod 24 → 陰性予測・的中。
- det E = 10591619335889828708352 ≠ 0 (U1 穴埋め)。
- det C = 154128346707 = 3·226663²。226663 は素数
  (試行除算 √226663 ≈ 476 まで確認)。非平方 (square-club 不在)。
- SNF(C_73) = SNF(M'_73) = [1^35, 226663, 679989]
  (679989 = 3·226663)。corank mod 3 = 1・mod 226663 = 2。
  **γ:δ = 1:3 は SNF 表で初めての比 3** (既知はすべて γ=δ か
  1:2)。corank mod 3 = 1 (≠2) であることと整合
  (corank-profile 法の非対角ケース)。
- e2 = []・gap = 0・CR3 は 0 = 0 (det C は奇数なので
  v2(det C) = 0 = k(k+1)/2 型の k=0)。
- DIVISOR-ORBIT (K3204): ncls = 74 = 2·37・
  pass = {1,2,37} = 74 の真因数集合・converse OK
  (divisor_orbits_q73.json)。q≡1 mod 6 では初の抽出データ検証。

## q=79 (h=40・ncls=80・d=77)

- 抽出 383s・peak 682MB (extract_q79.log)。
- dim ker2 B(E_79) = 0 (3∤h・79 ≡ 7 mod 24 陰性予測的中)。
- det E = −147981773692252890230423552 ≠ 0 (U1 穴埋め)。
- det C = −269177278264129 = −16406623² = −(257·63839)²。
  **符号を除けば完全平方 → 平方クラブ (K3178) に 79 加入**
  (257・63839 とも素数)。det C の符号は q=79 で初めて陰性。
- SNF(C_79) = SNF(M'_79) = [1^38, 16406623, 16406623]
  (γ=δ)。corank mod 257 = mod 63839 = 2。
- e2 = []・gap = 0・CR3 は 0 = 0。
- DIVISOR-ORBIT: ncls = 80 = 2^4·5・
  pass = {1,2,4,5,8,10,16,20,40} = 真因数集合・converse OK。

## U1 有限証明書の完成

q ≤ 83 全 22 奇素数で det E_q ≠ 0 が確認された
(穴なし)。K3162 の U1 エントリは「q ≤ 83 有限証明書完成」に更新。

## スコープ確定 (境界データ・新情報)

3∤ncls 素数 (67, 73, 79) での検定結果 (v2 検証器):

- **SI0 (GF(2) matvec B·1_M)**: 全 12 素数で dim>0 ⟺ SI0 が
  成立 (SI_iff_dim_all = True)。dim 0 素数では SI0 = False =
  不在と整合し、**SI0 は 3∤ncls でも dim 0 証明書として有効**。
- **SI1b (mod-4 行和 ≡ 2)**: 67/73/79 で False。
  SI1b の正当性は 3|ncls の零和構造に依存すると判明。
- **TAU-SPLIT (TS0/TS1/TS2/tangcorr)**: 67/73/79 で
  typ()-分割版はすべて False。3|ncls 現象。
- **GF(2) 汎関数 G0/G1/G2/G4**: 67/73/79 で False。
  ただし **G1 の pinned f(S) = (|S_r|−1) mod 2 は 67/79 では
  成立し 73 では False** (pinned S も 3|ncls 現象だが
  |S_r| 偶奇の被り方が素数依存)。
- 3|h 素数 (9 セクター素数) では従来どおり ALL PASS
  (sector_ind_check_v2.json・tau_split_check_v2.json・
  gf2_functionals_v2.json)。

ncls = q+1 は普遍 (67/73/79 でも確認)。3|ncls ⟺ 3|h ⟺ q≡5
mod 6。q≡1 mod 6 では h=(q+1)/2 が常に 3∤h (q+1 ≡ 2 mod 6 なので
(q+1)/2 ≡ 1 mod 3)。

## q=89 (mod-24 陽性クラス・E3K k∈{1,3})

- 89 ≡ 17 mod 24 は mod-24 ヒューリスティックの陽性クラス
  (2 番目の前向きテスト・1 番目は 83 ≡ 11 で的中)。
- E3K 予測: k∈{1,3}。k=3 であれば CR3-K v2(det C) = 12・
  gap = 6・e2 = [1,1,2,2,3,3] が最初の k=3 テストになる。
- **結果: OOM (19:18:38Z・field 構築フェーズで oom_kill 1・
  最終 rss 808MB)**。q=83 (818MB) は通ったが q=89 の
  幾何 CSR ((90·7922)/(84·6889) ≈ 1.32 倍) が memcg 1040MB を
  超えた。extract_q89.log にモニタ記録が残る
  (cprime_core_q89.json は不存在・キットに q89 出力は同梱しない)。
- **次回は fast5 スタック** (1730z セッションが 19:06Z に出版した
  oddq-q89-fast5-1730z-20261224・point_lines transpose 除去・
  key2li・array(i) structs・メモリ削減版) を使う。stack4 での
  OOM 記録自体が fast5 のメモリレバーの効果測定のベースライン
  になる (field 構築で 808MB 到達→死亡)。

## analyze_q_post.py の変更点 (1730z analyze_q83_post.py 比)

1. q を argv に取る (ファイル名も q パラメータ化)。
2. ker_analysis の ncls ハードコード (q+1) を抽出データの
   D[ncls] に修正。q≡5 mod 6 では ncls = q+1 なので既存の
   q=59/67/71/83 結果に影響なし (q=73/79 は ncls=74/80)。
3. dim 0 の atoms_all 出力にガード追加 (atoms_all.json の
   該当 q エントリを空の atoms で書き換えないよう
   skip。q=67/71 では元コードのこの分岐は未実行だった)。

## 実行記録

- verify: 抽出前に入力データ sha256 を 1730z 出版 MANIFEST と
  照合 (全一致・byte-exact)。
- 抽出: extract_q83.py 73 (279s)・extract_q83.py 79 (383s)。
- post: analyze_q_post.py 73/79 → q73_post.json・q79_post.json。
- divisor_orbits_q_data.py 73/79 → divisor_orbits_q73/79.json。
- v2 検証器 3 本 → sector_ind_check_v2.json・
  tau_split_check_v2.json・gf2_functionals_v2.json。
