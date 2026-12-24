---
id: K3203
title: "q=83 抽出 (stack4 最小構成: fast3 変更なし + GF4 シングルトン + log/alog 26-bit pack): dim ker B(E_83) = 2・5 番目の影例外 {11,17,41,59,83}・mod-24 ヒューリスティックの最初の陽性前向き予測 (83 ≡ 11 mod 24) 的中・det C_83 = 2150066² = (2·251·4283)² 完全平方・CR3 等式 2=2 非自明復帰・SNF(C_83) = [1^39, 2150066, 2150066]・SNF(M'_83) = [1^40, 2150066, 2150066]・e2 = [1,1] (CR3-K 4 番目の k=1 点)・E3K k=1 的中 (原子サイズ 14 = h/3・[M,S,M]・s 恒等)・SECTOR-IND/TAU-SPLIT/GF(2) P1-P3 は 9/9 (computed)"
kind: proposition
status: computed
topics: oddq, cprime, shadow, linear-algebra, determinant, smith-normal-form, memory-optimization, sector
aliases: [q83 extraction, stack4, shadow exception 5th, mod-24 positive hit]
relations:
  - type: related
    target: K3162
    note: "det C 表に q=83 行を追加 (2150066²・完全平方・dim ker B = 2 で CR3 等式 2=2 が q=59 の 4≠6 を経て非自明に復帰)。平方クラブ {3,5,7,11,17,19,23,31,37,43,47,59,67,71} に 83 加入・非平方 {13,29,41,53,61} のまま。U1 有限証明書は q ≤ 83 の全 20 抽出素数で成立 (残穴 q=73,79)"
  - type: related
    target: K3163
    note: "E3K 予想の q=83 データ点: dim ker B = 2 = 2k で k=1 的中・3 原子サイズ 14 = h/3・零和・T 分割・s 作用は恒等 [0,1,2] (h=42 ≡ 0 mod 6)。影例外は {11,17,41,59} から {11,17,41,59,83} へ。mod-24 ヒューリスティックの最初の陽性前向き予測 (83 ≡ 11 mod 24) が的中"
  - type: related
    target: K3178
    note: "SNF(M'_q) 表に q=83 行を追加: [1^40, 2150066, 2150066] (corank-profile 法・厳密)。e2 = [1,1] で CR3-K の k=1 予測 (v2(det C) = k(k+1) = 2・gap = 0) 的中・4 番目の k=1 点 (q=11,17,41,83)"
  - type: related
    target: K3198
    note: "q=83 は lite3/fast3 では OOM (1550z 実測・memcg 1040MB)。本項目の stack4 最小構成 (GF4 シングルトン −380MB + 26-bit pack −71MB・fast3 幾何は変更なし) で解消。1630z セッションのフル stack4 (456s・634MB) のアーティファクト喪失を受けた再抽出・再現"
  - type: related
    target: K3199
    note: "E3K-S (1) セクター純度・(2) トリプル 1S+2M の q=83 データ点 (5 例目・atom_sector_types = [M,S,M])。SZ4 相当の M=3 セクターデータ (|S_r| = 14・|M| = 28・両零和) も q=83 で確認"
  - type: related
    target: K3201
    note: "SECTOR-IND の q=83 陽性テスト的中 (SI0/SI1/SI1b とも成立・9/9)。影例外集合が {11,17,41,59,83} に拡大しても 1_M ∈ ker2 B ⟺ 影例外は不変"
  - type: related
    target: K3202
    note: "TAU-SPLIT・GF(2) P1/P2/P3 の q=83 予測的中: g(S) = g(M) = 2・Δ = 0・f(M) = f(S) = 1 (|S_r| = 14 → f(S) = 1 の pinned 予測どおり・P3 で dim > 0)。9/9"
  - type: related
    target: K3204
    note: "q=83 の divisor-orbit 部分 (DO2/DO3・M=6 ブロック = 原子) は 1630z 継続セッションの軽量再検証 (q83_light) で確定済み。本抽出は幾何依存部分 (dim/SNF/E3K カーネル構造・SECTOR-IND/TAU-SPLIT) を確定させ、抽出データ経由の DO 全 M スイープも再実施"
artifacts:
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/gf4_lite4.py
    role: verifier
    note: "GF4Lite4: log/alog を 26-bit pack (4 エントリ = 13 byte・3.25B/エントリ・q ≤ 97 で有効・−71MB) + per-q シングルトン (0400z パイプラインが GF4(q) を 2 回構築するのを 1 化・−380MB/−165s)。構築は 2 パス (ウォークは array('i) のまま・パックは後置) でホットループを保護"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/extract_q83.py
    role: verifier
    note: "q=83 抽出ドライバ (lite4 + fast3 変更なし + lowmem structure をインストールし 0400z パイプラインを変更なし実行・RSS モニタ付き)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/verify_stack4.py
    role: verifier
    note: "スタック等価検証: V0 Packed26 全単体テスト・V1 場テーブル (log/alog/mul/inv/frob/pow・GF4Lite2 実テーブルと全要素一致 q=7,11,13,19 + シングルトン同一性)・V3 フルパイプライン抽出 JSON 深一致 (lite3/fast3 スタックと q=11,13,19・time 欄除く) ALL PASS。V2 は fast3 幾何が変更なしのため verify_stack3 V2 で代用"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/analyze_q83_post.py
    role: verifier
    note: "q=83 post 解析: det C・SNF(C_83)/SNF(M'_83) の corank-profile 法 (厳密・analyze_q67_post と同法)・CR3/CR3-K・ker/原子構造 (1550z analyze_q71_post.ker_analysis と同一ロジック)・SZ4 相当 M=3 セクターデータ・atoms_all 形式の出力"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/check_sector_ind_q83.py
    role: verifier
    note: "1550z check_sector_ind.py に q=83 を追加 (load_q・QS・例外リストのみの差分)。SI0/SI1/SI1b/SI2 を 9 素数で実施"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/check_tau_split_q83.py
    role: verifier
    note: "1550z check_tau_split.py に q=83 を追加 (同上の差分のみ)。TS0-TS4 を 9 素数で実施"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/probe_gf2_functionals_q83.py
    role: verifier
    note: "1550z probe_gf2_functionals.py に q=83 を追加 (load_q・QS のみの差分)。G0-G5 + q=83 予測 (f(S)=1・f(M)=1) の判定"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/divisor_orbits_q83_data.py
    role: verifier
    note: "抽出データ (cprime_data_q83.json) から divisor_orbits.sweep を直接実行 (幾何再構築不要・1630z q83_light との二重確認)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/cprime_data_q83.json
    role: data
    note: "q=83 抽出データ (h=42, 42 asym rows, 1722 sec entries)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/cprime_core_q83.json
    role: data
    note: "q=83 コア解析: dim ker B = 2, det E = 2^43·1075033², det C = 2150066², CR3 = True (2=2)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/q83_post.json
    role: data
    note: "SNF(C_83)/SNF(M'_83) (corank-profile)・CR3-K・ker/原子構造・SZ4 相当データ"
date: 2026-12-24
---

# q=83 抽出 (stack4 最小構成)

## 数値結果 (computed、単一抽出 + corank-profile SNF + 9 素数検定)

- **dim ker2 B(E_83) = 2** (gf2_kernel 直接計算)。**5 番目の影例外**:
  影例外集合は q ≤ 83 で {11, 17, 41, 59, **83**}。
  **mod-24 ヒューリスティックの最初の陽性前向き予測的中**
  (83 ≡ 11 mod 24・これまでの的中 q=71 は陰性のみ)。
- h = 42・d = 59・ncls = 84。3 | h は E3K 必要条件 (K3163) を満たし
  E3K は k ∈ {1, 2} を許容・**k = 1 が的中** (dim = 2k)。
- det E = 2^43 · 1075033² ≠ 0 (**U1 有限証明書 q ≤ 83**・
  抽出済み全 20 奇素数で成立・残穴 q = 73, 79)。
- **det C = 4622783804356 = 2150066² = (2·251·4283)² (完全平方)**。
  det E = ±2^(h−1) det C (CR2) 厳密成立 (h−1 = 41)。
- **CR3 等式 dim ker B = v2(det C): 2 = 2 (成立)**。
  q=59 の 4 ≠ 6 を経ての 2 例目の非自明データ点
  (q=61, 67, 71 の 0 = 0 は自明復帰)。
- **SNF(C_83) = [1^39, 2150066, 2150066]**・
  **SNF(M'_83) = [1^40, 2150066, 2150066]**・det M' = +det C
  (Lemma CR)・e2 = [1, 1]。
  corank-profile 法 (det の素因数指数が各素数 ≤ 2 のとき整除鎖列挙 +
  corank mod 2/251/4283 = 2/2/2 で一意決定・SNF 理論による厳密決定・
  analyze_q67_post.py と同法)。
- **CR3-K (K3178) の k=1 予測的中** (4 番目の k=1 点: q=11,17,41,83):
  v2(det C) = 2 = k(k+1)・gap = 0 = k(k−1)。
- **E3K (K3163) の k=1 的中**: カーネルの非零ベクトル 15 本すべて
  零和サポート・T は 3 原子 (サイズ h/3 = 14) に分裂し 1 triple をなす・
  原子は単独零和・s 作用は恒等 [0,1,2] (h = 42 ≡ 0 mod 6 で
  s-ブロック公式 (K3204) の恒等ケース)。
- **E3K-S (K3199) (1)(2) の 5 例目**: 原子セクター型 [M, S, M]・
  トリプル 1S+2M 成立。SZ4 相当: |S_r| = 14 = h/3・|M| = 28 = 2h/3・
  両ブロック tP 零和。
- **SECTOR-IND (K3201) 9/9**: 1_M ∈ ker2 B (SI0/SI1/SI1b)・
  影例外 5 素数すべてで陽性・dim 0 素数では不在。
- **TAU-SPLIT (K3202) 9/9**: g(S) = g(M) = 2・Δ = 0 (影例外)・
  **GF(2) P2/P3 予測的中**: f(S) = 1 (|S_r| = 14 から pinned)・
  f(M) = 1 → 全行 A_j ≡ 2 (mod 4)。
- **DIVISOR-ORBIT (K3204) の抽出データ経由再確認**: 全 M ∈ 1..84 を
  スイープし pass 集合 = 真因数集合 {1,2,3,4,6,7,12,14,21,28,42}
  (converse OK・1630z q83_light と二重確認)。
- **ATOM-ORBIT (K3204) の q=83 データ点**: 原子 = M=6 軌道ブロック
  (k=1・MO4 atom_equals_block)・s-ブロック公式と一致 (MO5)。

## スタック (工学・1630z 最小レシピの実装)

1630z フル stack4 (456s・634MB) のアーティファクトは sandbox reset で
喪失。本セッションは 1630z ノートの再 build 優先順位に従った
**最小パッチ**で再抽出した:

1. **GF4 シングルトン** (gf4_lite4.GF4Singleton): 0400z パイプラインは
   GF4(q) を 2 回構築 (cprime_data.extract の F0 と build の F)。
   per-q キャッシュで同一インスタンス返却 (−380MB・−165s)。
2. **log/alog 26-bit pack** (gf4_lite4.Packed26): 4 エントリ = 13 byte
   (3.25 B/エントリ・n−1 < 2^26 なので q ≤ 97 で有効・−71MB)。
   構築は 2 パス: ジェネレータウォークは GF4Lite3 と同一の
   array('i') in-place 方式・パック (alog は 4 エントリ一括・log は
   順走査) を後置してホットループを保護。log[0] センチネルは
   packed 0 (元 −1) だが読み込み経路なし (監査済み・mul/inv/
   LazyFrob/_patch_pow すべて a == 0 をガード)。
3. **幾何は fast3 変更なし** (1550z 出版コードをそのまま使用)。

検証 (verify_stack4.py ALL PASS): V0 Packed26 全単体テスト (全サイズ
0..37+・ランダム値の読み書き・上書き)・V1 場テーブル全要素一致
(GF4Lite2 実 frob テーブルと・q=7,11,13,19)・V1s シングルトン同一性・
V3 フルパイプライン抽出 JSON 深一致 (出版済み lite3/fast3 スタックと
q=11,13,19・time 欄除く・data/core 両方)。

## 意義

- mod-24 ヒューリスティック (影例外は ≡ 11 or 17 mod 24・K3163) が
  **初めて事前陽性予測を的中**させた。q=83 は E3K・CR3-K・SECTOR-IND・
  TAU-SPLIT・GF(2) P1-P3 の全予測を 1 回の抽出で同時に検定し、
  すべて的中 (5 予想 + U1 の同時確定)。
- 影例外 5 素数の構造は k ∈ {1,1,1,2,1} で、k=2 は q=59 のみ。
  次の陽性クラスの候補は q=89 (89 ≡ 17 mod 24・k ∈ {1,3}・
  k=3 なら CR3-K は v2(det C) = 12・gap = 6 を予測)。
- U1 (det E_q ≠ 0 の全称証明) に向けての有限証明書は
  q ≤ 83 の全 20 抽出素数へ拡大 (残穴 q = 73, 79・どちらも
  3 ∤ h で dim 0 が E3K 必要条件から自明)。

## 限界・今後

- 1630z 記録値 (dim 2・det C = 2150066²・SNF・原子) と本抽出の再現は
  決定論的パイプラインの node-exact 再現であるが、SNF は
  corank-profile 法 (SNF 理論 + 整除鎖 + 厳密 corank) による決定で
  snf_int 直接計算ではない (q=67 で同法が確立済み・手法は厳密)。
- 影例外の全体則 (E3K・SECTOR-IND・TAU-SPLIT・CR3-K・ATOM-ORBIT) は
  いずれも conjectured のままデータ点が 1 つ増えた形。
  次のテストは q=89 (stack4 適用範囲内・log/alog がさらに重い)。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費 (本項目は oddq 界隈)。
