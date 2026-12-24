# oddq-u1-holes-1850z-20261224

高速レーン 1850z セッション (2026-12-24)。**K3205: q=73/79 抽出で
U1 有限証明書 (q ≤ 83 全 22 素数で det E_q ≠ 0) を完成**し、
3∤ncls 素数でのセクター系主張のスコープを確定した。
詳細は research/claims/2026-12-24-1850z-oddq-u1-holes.md と
notes/notes-1850z.md。

## 結果

- **q=73** (h=37・ncls=74・d=21): 抽出 279s・peak 522MB。
  dim ker B = 0 (3∤h・73 ≡ 1 mod 24 陰性的中)。
  det E = 10591619335889828708352 ≠ 0。
  **det C = 3·226663² (226663 素数・非平方)**。
  **SNF(C_73) = SNF(M'_73) = [1^35, 226663, 679989]**
  (γ:δ = 1:3 は SNF 表で初の比 3・corank mod 3 = 1)。
  e2 = []・CR3 0 = 0。
- **q=79** (h=40・ncls=80・d=77): 抽出 383s・peak 682MB。
  dim ker B = 0 (3∤h・79 ≡ 7 mod 24 陰性的中)。
  det E = −147981773692252890230423552 ≠ 0。
  **det C = −16406623² = −(257·63839)² (符号除き完全平方・
  平方クラブに 79 加入)**。
  **SNF(C_79) = SNF(M'_79) = [1^38, 16406623, 16406623]** (γ=δ)。
  e2 = []・CR3 0 = 0。
- **U1 有限証明書完成**: q ≤ 83 全 22 奇素数で det E ≠ 0
  (残穴なし)。
- **DIVISOR-ORBIT (K3204・全称証明済み) の抽出データ検証**:
  q=73 pass = {1,2,37}・q=79 pass = {1,2,4,5,8,10,16,20,40}・
  ともに真因数集合と一致・converse OK。q≡1 mod 6 では初の検証。
- **スコープ確定**: TAU-SPLIT・GF(2) 汎関数・SI1b は
  3∤ncls 素数 (67/73/79) で False → 3|ncls (⟺ q≡5 mod 6)
  現象。SI0 は全 12 素数で dim と整合 (SI_iff_dim_all = True)
  で 3∤ncls でも dim 0 証明書として有効。
- **q=89** (mod-24 陽性クラス・E3K k∈{1,3}): stack4 での抽出は
  **OOM** (19:18:38Z・field 構築で oom_kill 1・最終 rss 808MB・
  memcg 1040MB)。q=83 (818MB) は通ったが q=89 の幾何は 1.32 倍。
  次回は 1730z 出版の fast5 スタック
  (oddq-q89-fast5-1730z-20261224) を使う。extract_q89.log を
  OOM 記録として同梱。

## スタック

1730z 出版の stack4 最小構成を sha256 byte-exact で再構築して
そのまま使用 (gf4_lite4.py・extract_q83.py は 1730z キットと
byte-exact 同一・依存 16 スクリプトは MANIFEST-dependencies.txt)。
幾何は fast3 変更なし。

## 内容

- scripts/extract_q83.py・gf4_lite4.py: 1730z 出版と同一
  (引数で q を取る)。
- scripts/analyze_q_post.py: analyze_q83_post.py の q パラメータ化
  (ncls ハードコードを D[ncls] に修正・dim 0 の atoms_all
  出力ガード追加。q≡5 mod 6 の既存結果には影響なし)。
- scripts/divisor_orbits_q_data.py: divisor_orbits_q83_data.py の
  q パラメータ化版。
- scripts/check_sector_ind_v2.py・check_tau_split_v2.py・
  probe_gf2_functionals_v2.py: 1550z 検証器の拡張版
  (QS に 67/73/79 追加・SI_iff_dim_all 追加・3∤ncls 境界
  セクション・欠損データ skip)。
- outputs/: q=73/79 の抽出・post・divisor_orbits・atoms・log、
  v2 検定 3 本、入力データ JSON の byte-exact コピー
  (cprime_small/big/ext_seq・cprime_data_q59/67/71/83)。

## 再現

```sh
# 依存スクリプト (MANIFEST-dependencies.txt 参照) を scripts/ に、
# 入力データ JSON を outputs/ に配置してから:
python3 scripts/extract_q83.py 73        # ~4.7 min・peak ~522MB
python3 scripts/extract_q83.py 79        # ~6.4 min・peak ~682MB
python3 scripts/analyze_q_post.py 73
python3 scripts/analyze_q_post.py 79
python3 scripts/divisor_orbits_q_data.py 73
python3 scripts/divisor_orbits_q_data.py 79
python3 scripts/check_sector_ind_v2.py   # 12 素数
python3 scripts/check_tau_split_v2.py
python3 scripts/probe_gf2_functionals_v2.py
# q=89 は stack4 では OOM (extract_q89.log 参照)。fast5 スタック
# (oddq-q89-fast5-1730z-20261224) を使うこと。
```
