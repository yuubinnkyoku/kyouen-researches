# Log: oddq SNF/w-law/q61 — 0930z 2026-12-24 (fastlane)

## セッション概要

0830z セッション (K3177 NEGバンドル + q=59) の継続。0830z 残課題から
(a'') SNF(M'_q) 直接計算・(b) w-法則の正しい一般形に着手し、
q=61 抽出を追加。K3178 (SNF/CR3-K)・K3179 (UW) を新規出版、
K3162/K3164/K3177 を更新。

## 実行順序

1. repo 最新 main・AGENTS.md・knowledge README・直近コミット走査で
   K3178/K3179 が空きであることを確認 (最終確認は出版直前にも実施)。
2. q=59 データから SNF(M'_q) を直接計算 → [1^26, 2, 2, 17900, 17900]
   を確定し、CR3 ギャップ = e2 = [1,1,2,2] を特定。全 16 素数に拡張
   (snf_table.py・snf2_all.json)。q≤43 は 0400z snf_core.json と
   全件一致で独立検証。
3. w-法則を χ(−1) 因子付きで再定式化 → **UW** を発見。旧 N10 の
   「q≡1 mod 4 失敗」が +1 分岐だと判明 (analyze_wlaw.py の旧実装は
   −1 固定符号だったため q≡1 で全敗表示になっていたのを修正し、
   χ(−1) 因子で 0 失敗を確認)。
4. X レベル (xlaw.py・chars JSON) で −R 平方を確認 (q≤19)。
5. φ-toolkit (CHART-FORM 等 5 補題) を証明し phi_toolkit.py で
   q=3..31 数値検証 ALL PASS。チャート純粋部分の計算では比 = η
   (常に非平方) となり q≡1 で UW と食い違うため、ノルム因子の
   評価が本質と特定。
6. λ レベル帰着 (lambda_probe.py・q≤19): HB から E = λ-ビット+u_P
   を再構成し UW を 0 失敗で再現。連鎖整列・整列時フリップパリティ
   を発見 (joint_table)。
7. q=61 抽出 (extract_q59.py 61・2120s・peak 919MB) をバックグラウンド
   実行しつつ上記 2-6 を進行 (抽出は census 相で GIL 飢餓により
   ログ停止するが CPU 進行は /proc で確認)。
8. q=61 結果: dim ker B=0 (E3K/CR3-K 予測どおり)、det E ≠ 0
   (U1 q≤61)、det F ≠ 0 (U2 q≤61)、SNF [1^29, 4153, 20765]、
   UW 0/961。detF_from_data.py は 0630z キットのものを再利用。
9. 出版: K3178/K3179 新規、K3162 (SNF 表・CR3-K で残課題解消)、
   K3164 (q=61 行追加)、K3177 (N10→UW 鋭化) を更新、キット
   oddq-snf-wlaw-0930z-20261224 (scripts 5・outputs 8・notes・
   MANIFEST 2)・claim・log。
10. [追記] det F の算術構造を精査 (detf_kernel.py): q≡1 mod 4 全 8
   素数で dim ker2 F = 1・核 = 全 1 ベクトル、v2(det F) = 1 (q≡5
   mod 8) / 2 (q≡1 mod 8)、平方自由核は {2,3} のみ (3 は q=37,61)。
   det C kernel との相関はなし (q=13: 3/1, q=37: 1/3, q=61: 5/3)。
   follow-up コミットでキットに scripts/outputs 追記・notes §5・
   README・MANIFEST 更新、K3164 に構造セクション追記。
11. [追記2] §5 の「proof lead」が実は自明に閉じることを発見:
   dl・tang_D ∈ {±1} (パイプライン assert + 全データ検証) ゆえ
   E は ±1 行列・E mod 2 = J。1 ∈ ker2 F を PROVED に昇格 (h−1 偶)。
   E の mod-2 ペア対称性は自明 (0 失敗/5224 だが情報なし) という
   負の結果を記録し、PAR2 を新法則として誤出版するのを回避。
   q≡3 mod 4 では常に 1 ∈ ker2 E で、core 還元がこれを除去する
   という構造も確認。修正コミットで notes §5.1・K3164・script
   docstring を更新。
12. [追記3] E の符号不変量を探索: 行積・列積・Gram の s/ρ 対応。
   q≡3 mod 4 で G[P][sP] = 0・R[j][ρj] = 0 が 9/9、rprod/cprod は
   χ(2) 型。導出の結果、これらは全て UW の系 (proved 含意) であり、
   かつ UW-X (X[j][P] = E[j][P]E[ρj][P] の s-同変性) が UW と
   厳密同値であることを確認。UW 系バンドルとして K3180 を新規出版
   (uw_corollaries.py・uw_corollaries.json・notes §6・README・
   MANIFEST 更新)。検証はリセット後の再構築環境で 17 素数全 0 失敗。

## 技術メモ

- SNF 理論枠組み: M = UDV から M mod 2 = (U mod 2)(D mod 2)(V mod 2)
  で corank(M mod 2) = #偶数不変因子 (初等・全称)。M' は
  det M' = ±det C (Lemma CR) かつ ker2 一致なので SNF(M') が
  C の整数構造の完全な不変量。
- UW の ρ 計算: row_by_tau[s_pair(τ_j)]、s_pair(P) = pairrep(P+h)、
  pairrep(c) = min(c mod (q+1), (d−c) mod (q+1))。
- 抽出ログの [mon] 行は monitor スレッドで、census 相の GIL 飢餓で
  数十分停止する。進行確認は /proc/PID/stat の utime 増加で行う。
- q=61 は 2120s (q=59 の 1359s の 1.56×)。q=71 はテーブル・幾何の
  スケールから peak ~1.05-1.15GB と推定され memcg 1.09GB を超える
  可能性が高い。抽出ドライバの array('i') 平坦化 (~230MB 節約) でも
  不足のため、ストリーミング census かチャンク化が必要。

## 残課題 (次回リード)

- (a) UW 全称証明: 連鎖整列と整列時フリップパリティの幾何証明
  (K3179 §限界)。チャート純粋部分は比 η で q≡1 と食い違うため、
  xsec のノルム因子 N(割線点) と xu の寄与の評価が本質。
- (b) s(ker2 B(E)) = ker2 B(E) の全称化 (K3177 残課題・UW が
  最有力ルート)。- (g) [新規] UW-X の直接証明: 交差行チャート X[j][P] = E[j][P]·
  E[ρj][P] の s-同変性 (K3180)。λ 分解では連鎖整列+整列時フリップ
  パリティ+非整列時 u 補償に対応。UW と同値なので、これの幾何証明
  が (a) の別ルートになる。
- (c) q=71 抽出 (E3K/CR3-K は k=0 を予測): メモリ超過のため
  スタック改良が必要 (notes §4 の 3 案)。
- (d) CR3-K の k=3 テストは次の影例外素数 (q > 61) まで未実施。
- (e) 奇数部 (d,d) 対称性の一般則 (q=13,29,41,53,61 の例外構造)。
- (f) det F kernel 構造の全称化: (i) は**解決済み** (追記コミットで
  PROVED に昇格: dl・tang_D ∈ {±1} ゆえ E mod 2 = J、F は各行
  h−1 個の ±1 エントリで行和偶数。E mod 2 = J により E の mod-2
  主張は全て自明という負の結果も記録)、(ii) SNF(F) の 2-部 = [2]
  (χ(2)=−1) / [4] (χ(2)=+1) 予想と corank(F mod 2) = 1 全称化の
  追加データ (q=73 が両分岐の次データ点・q≥71 メモリルートが必要)、
  (iii) 平方自由核 {2,3} と 3-核の出現条件 (3|h は必要だが q=13 で
  不十分)。
