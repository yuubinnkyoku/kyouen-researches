# oddq-q83-stack4-1730z-20261224

高速レーン 1730z セッション (2026-12-24)。**K3203: q=83 再抽出
(stack4 最小構成) の実測確定**。1630z セッションの q=83 stack4 抽出
(456s・634MB) は ~17:18Z の sandbox reset でアーティファクトを喪失
しており、本セッションは 1630z ノートの再 build 優先順位
「fast3 そのまま + GF4 シングルトン化 + log/alog 26-bit pack」の
最小パッチで再抽出・全構造検定を実施した。詳細は
research/log/log-2026-12-24-oddq-q83-stack4-1730z.md と
notes/notes-1730z.md。

## 結果 (すべて 1630z 記録値と一致・決定論的再現)

- 抽出 510s・peak 818MB (memcg 1040MB 内・lite3/fast3 では OOM)。
- **dim ker2 B(E_83) = 2** (5 番目の影例外・影例外集合
  {11,17,41,59,83})。**mod-24 ヒューリスティックの最初の陽性
  前向き予測 (83 ≡ 11 mod 24) 的中**。
- det E = 2^43·1075033² ≠ 0 (**U1 有限証明書 q ≤ 83**・残穴 73, 79)・
  **det C = 4622783804356 = 2150066² = (2·251·4283)² 完全平方**・
  CR3 等式 **2 = 2** (q=59 の 4≠6 を経ての非自明復帰)。
- **SNF(C_83) = [1^39, 2150066, 2150066]**・
  **SNF(M'_83) = [1^40, 2150066, 2150066]**・det M' = +det C・
  e2 = [1,1] (corank-profile 法・corank mod 2/251/4283 = 2/2/2・厳密)。
  **CR3-K の k=1 予測的中** (v2(det C) = 2 = k(k+1)・gap = 0・
  4 番目の k=1 点)。
- **E3K k=1 的中**: 非零カーネル 3 本すべて零和 (サポート 28 = 2h/3)・
  T = 3 原子 (サイズ 14 = h/3)・原子は単独零和・s 作用は恒等
  [0,1,2] (h = 42 ≡ 0 mod 6)。**E3K-S (1)(2) の 5 例目**
  (型 [M,S,M]・トリプル 1S+2M)。
- **SECTOR-IND 9/9** (SI0/SI1/SI1b とも影例外 5 素数で陽性・
  dim 0 素数 5 個で不在)。
- **TAU-SPLIT 9/9** (g(S) = g(M) = 2・Δ = 0・TS0-TS4)。
- **GF(2) P1/P2/P3 予測的中**: f(S) = 1 (|S_r| = 14 から pinned)・
  f(M) = 1 → 全行 A_j ≡ 2 (mod 4)。
- **DIVISOR-ORBIT (K3204) の抽出データ経由再確認**: pass 集合 =
  真因数集合 {1,2,3,4,6,7,12,14,21,28,42}・converse OK
  (1630z q83_light と二重確認)。
- **ATOM-ORBIT (K3204) の q=83 データ点**: 原子 = M=6 軌道ブロック
  (MO4 atom_equals_block・MO5 s-ブロック公式一致)。
- SZ4 相当: r=1・|S_r| = 14・|M| = 28・両ブロック tP 零和。

## スタック (1630z 最小レシピの実装)

1. **GF4 シングルトン** (gf4_lite4.GF4Singleton): 0400z パイプラインが
   GF4(q) を 2 回構築するのを per-q キャッシュで 1 化 (−380MB・−165s)。
2. **log/alog 26-bit pack** (gf4_lite4.Packed26): 4 エントリ = 13 byte
   (3.25 B/エントリ・n−1 < 2^26 なので q ≤ 97 で有効・−71MB)。
   構築は 2 パス (ウォークは GF4Lite3 同様 array('i') in-place・
   パックは後置) でホットループを保護。log[0] センチネルは packed 0
   (読み込み経路なし・監査済み)。
3. **幾何は fast3 変更なし** (1550z 出版コード)。

検証 verify_stack4.py ALL PASS: V0 Packed26 全単体テスト・
V1 場テーブル全要素一致 (GF4Lite2 実 frob テーブルと・q=7,11,13,19)・
V1s シングルトン同一性・V3 フルパイプライン抽出 JSON 深一致
(出版済み lite3/fast3 スタックと q=11,13,19・time 欄除く)。
V2 (幾何深比較) は fast3 を変更なしで使うため verify_stack3 V2 で代用。

## 内容

- scripts/gf4_lite4.py: Packed26 + GF4Lite4 + GF4Singleton + install_lite4。
- scripts/extract_q83.py: 抽出ドライバ (lite4 + fast3 + lowmem)。
- scripts/verify_stack4.py: V0/V1/V1s/V3 検証。
- scripts/analyze_q83_post.py: det C・SNF(C)/SNF(M') (corank-profile)・
  CR3/CR3-K・ker/原子構造・SZ4 相当・atoms_all 形式出力。
  **1550z analyze_q71_post.py の ker_analysis にあった k=1 ブランチの
  潜在バグ (minsupp フィルタ 3×atom_size は k=2 には正しいが k=1 では
  空・q=71 が dim 0 で未実行だったため出版結果への影響なし) を
  (k+1)×atom_size に修正** (notes 参照)。
- scripts/check_sector_ind_q83.py・check_tau_split_q83.py・
  probe_gf2_functionals_q83.py: 1550z 検証器の q=83 拡張版
  (load_q・QS・例外リストのみの差分)。
- scripts/divisor_orbits_q83_data.py: 抽出データから 1630z
  divisor_orbits.sweep を直接実行。
- outputs/: 上記の全出力 + 入力データの byte-exact コピー
  (cprime_small/big/ext_seq [0400z]・cprime_data_q59 [0830z]・
  cprime_data_q67/q71・sector_analysis [1550z]・atoms_all は 1550z
  原版に "83" エントリを追加した拡張版)。

## 再現

```sh
# 依存スクリプト (MANIFEST-dependencies.txt 参照) を scripts/ に配置し、
# 入力データ JSON を outputs/ に配置してから:
python3 scripts/verify_stack4.py          # V0/V1/V1s/V3 (~4 min)
python3 scripts/extract_q83.py 83        # ~8.5 min・peak ~820MB
python3 scripts/analyze_q83_post.py       # SNF/CR3-K/ker/SZ4
python3 scripts/divisor_orbits_q83_data.py
python3 scripts/check_sector_ind_q83.py   # 9/10 素数
python3 scripts/check_tau_split_q83.py
python3 scripts/probe_gf2_functionals_q83.py
python3 scripts/mod6_orbits.py 83         # 1630z スクリプト・そのまま
```
