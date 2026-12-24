# oddq-q71-sectors-1550z-20261224

高速レーン 1550z セッション (2026-12-24)。q=71 抽出 (lite3/fast3
低メモリスタック)、SECTOR-ZEROSUM 定理 (proved)、E3K-S 予想
(4/4 検証)、q=83 抽出試行。

## 内容

1. **lite3/fast3 スタック**: `scripts/gf4_lite3.py` (frob テーブル廃止・
   遅延評価、−203MB) + `scripts/build_geometry_fast3.py` (RREF 線
   dedup + CSR 化)。検証 `scripts/verify_stack3.py` →
   `outputs/verify_stack3.json` (V1 場テーブル・V2 幾何深比較・
   V3 フルパイプライン抽出 JSON 深一致、ALL PASS)。
   実装中に RREF の 2 バグ (非標準ピボット順序・既使用行の再選択) を
   発見・修正 (詳細は notes §1)。
2. **q=71 抽出**: `scripts/extract_q71.py 71` →
   `outputs/cprime_data_q71.json`・`outputs/cprime_core_q71.json`・
   `outputs/extract_q71.log` (310s・peak 698MB)。**dim ker B = 0**・
   det C = 658825² = (5²·19²·73)²・CR3 True。E3K k=0 と
   mod-24 陰性予測 (71 ≡ 23) が両方的中。
3. **q=71 post 解析**: `scripts/analyze_q71_post.py` →
   `outputs/q71_post.json`・`outputs/snf_Mp_q71.json`。
   SNF(C_71) = SNF(M'_71) = [1^31, 95, 95, 6935, 6935]
   (2 実装一致、(a,a,ab,ab) 型・q=59 と同型)。
4. **SECTOR-ZEROSUM 定理 (proved)**: 類円 mod-3 セクター分解
   (保存 S_r・混合 M) に対し Σ_{S_r} tP = Σ_{M} tP = 0 (mod q)。
   証明 = K3099 Lemma MU (ファイバー = 類ペア) + 等比級数
   (notes §3)。数値検証 `scripts/verify_sectors.py` →
   `outputs/sector_analysis.json` (SZ1–SZ3 規約/ファイバー/類和、
   SZ4 全 7 保存素数 q = 5..59 で零和)。
5. **E3K-S 予想 (conjectured 4/4 + proved (3))**: 影例外の正準
   原子分割はセクター純 (各原子 ⊂ S_r または M)、各トリプルは
   1S+2M、s は型を保存。`scripts/analyze_atoms.py` →
   `outputs/atoms_all.json`、SZ5 (q = 11, 17, 41, 59)。
   **(3) s 型保存は proved に昇格**: K3177 NEG-pair
   (s(pair(c)) = pair(c+h)、全奇素数 q) + 3|h により類残差
   (c mod 3, d−c mod 3) が s 不変となる系。SZ6
   (`scripts/verify_s_sector.py` → `outputs/s_sector_check.json`、
   全 7 保存素数 ALL PASS)。(1)(2) は conjectured のまま。
6. **q=83 抽出試行 (OOM・記録)**: `outputs/extract_q83.log`
   (mod-24 最初の陽性予測 83 ≡ 11、E3K は dim ∈ {2,4} を予測)。
   **結果: 線構築フェーズで memcg 1040MB に到達し OOM kill**
   (最終 RSS 観測 958MB・memory.events oom_kill 1)。見積もり
   (配列 380MB + 幾何 ~550MB + transients ~250MB) は正確だった。
   q=83 は stack4 (log/alog 24bit pack・幾何 2 パス化等) が必要。
   予測テスト (dim ∈ {2,4} か) は次回レーンへ持ち越し。

## 実行方法

依存スクリプト (MANIFEST-dependencies.txt) を scripts/ に置いた後:

    python3 scripts/verify_stack3.py       # V1-V3 (ALL PASS)
    python3 scripts/extract_q71.py 71      # q=71 抽出 (~5 min, ~700MB)
    python3 scripts/analyze_q71_post.py    # det F 適否・SNF・ker 構造
    python3 scripts/analyze_atoms.py       # 4 影例外の原子構造
    python3 scripts/verify_sectors.py       # SZ1-SZ5 (SECTOR-ZEROSUM 検証)
    python3 scripts/verify_s_sector.py      # SZ6 (E3K-S (3) s 型保存)

verify_stack3.py・extract_q71.py は抽出データ JSON
(cprime_small/big.json・ext_seq.json・cprime_data_q59.json) を
outputs/ (または data/) に要求する (V3 は旧スタック extract_q59.py
との比較も行う)。analyze_atoms.py は 4 例外の抽出データを、
verify_sectors.py は全保存素数の抽出データと oddq_norm_model.py を
要求する。

## 検証状態

- スタック: V1 (log/alog/frob 全要素一致 q=7,11,13,19)・
  V2 (幾何深比較 q=7,11,13)・V3 (抽出 JSON 深一致 q=11,13,19) ALL PASS。
- q=71: 単一抽出・SNF 2 実装一致・det E = ±2^(h−1) det C 突合せ
  (CR2)・CR3/CR3-K 突合せ。dim ker B = 0 は gf2_kernel による直接計算。
- SECTOR-ZEROSUM: 証明は notes §3 (K3099 MU は既 proved)。
  SZ1/SZ2/SZ3 は証明で使う規約・ファイバー・等比級数ステップの数値
  確認、SZ4 は独立数値検証 (7 素数)。
- E3K-S: (1)(2) は有限検証 4/4 (conjectured のまま、全称主張しない)。
  (3) s 型保存は proved (K3177 NEG-pair + 3|h の系・SZ6 数値確認)。
- q=83: 結果は outputs/extract_q83.log と (成功時) cprime_*_q83.json。

詳細は notes/notes-1550z.md。
