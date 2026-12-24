---
id: K3208
title: "q=89 出版結果の独立検証 (42/42 PASS・新規実装で全主張再導出) + q=73/79 クロススタック二重確定 (fast5 vs 出版 stack4・データ深一致・SNF クロス手法一致): K3206 の全反例 (CR3-K k=3・E3K 原子式・GF(2) P2) と数値 (dim ker B(E_89)=6・det C=2^8·5^3·71^2·16111^2・SNF nonunit [2,2,2,2,22877620,114388100]・15原子×3・U1 q≤89 完成) は単一抽出に基づくため、出版データ JSON から仕様経由の完全新規実装 (E再構成・ビットマスクGF(2)カーネル・Fraction行列式・古典反復gcd SNF) で実装検証10/10 (q=11..83出版値) を経て再導出し全42検査PASS。q=73/79 は異幾何実装 (fast5・転置廃止) で再抽出し出版データとtime欄除き深一致 (1332/1560 secエントリ含む)・post値全一致・DIVISOR pass集合一致 (computed)"
kind: proposition
status: computed
topics: oddq, cprime, verification, independent-implementation, cross-stack, smith-normal-form, determinant, shadow
aliases: [q89 independent verification, q7379 double confirmation, cross-method SNF agreement, 42/42 checks]
renumber_note: "当初 K3207 として起草したが、出版直前の commit 走査で並走 1730z fastlane が K3207 (oddq-gf2-p2prime-law・19:38:51Z) を使用済みと判明したため K3208 に再採番 (AGENTS.md 規約・相手ファイル不触・内容の重複なし: 1730z は q47/q53 の GF(2)/TAU 判定と P2' 経験則、本項目は q=89 出版結果の独立検証と q=73/79 二重確定)"
relations:
  - type: related
    target: K3206
    note: "本項目は K3206 (1730z・q=89 fast5 抽出) の全数値・全反例判定の独立検証。検証は出版 cprime_data_q89.json から仕様 (rows/pairs/sec/tang_D) 経由で E を再構成し、抽出・解析スタックを一切 import しない新規実装で再導出。dim ker B = 6 (新規ビットマスク Gauss)・det C = 2^8·5^3·71^2·16111^2 (Fraction Gauss・出版は Bareiss)・SNF nonunit [2,2,2,2,22877620,114388100] (古典反復 gcd・出版は snf_local2) が全て一致し **SNF は 3 手法 (古典・snf_local2・corank-profile) クロス一致**。CR3-K 反証 3 種 (v2 8≠12・gap 2≠6・e2 [1,1,1,1,2,2]≠[1,1,2,2,3,3])・E3K 原子式反証 (15原子×3 vs 予測 9×5・出版 atoms_all と集合一致)・GF(2) P2 初反例 (f(S)=1 vs pinned 0)・機能トリプル 0・TAU TS0/TS2/TS4 + g(S)=g(M)=0・ATOM-ORBIT [5,5,5]+s-block・DIVISOR pass=真因数集合・det E=−2^52·5^3·71^2·16111^2 (U1 q≤89 完成)・CR2 比 −2^44 を含む全 42 検査 PASS。出版ファイルは不編集 (非接触)"
  - type: related
    target: K3205
    note: "本項目は K3205 (1850z・q=73/79 stack4 抽出) のクロススタック二重確定。本セッション (1915z) は異幾何実装の fast5 (point_lines 転置完全廃止・key2li 線復元) で q=73 (278.7s・peak 418MB)・q=79 (371.0s・peak 540MB) を再抽出し、出版 cprime_data JSON と time 欄を除き深一致 (q=73: 37 pairs・1332 sec エントリ・q=79: 40 pairs・1560 sec エントリ・全フィールド)。抽出時間は出版と独立 (279.2s/382.9s) で別ランであることを確認。post 値 (det C = 3·226663² / −16406623²・SNF [1^35,226663,679989] / [1^38,16406623,16406623]・e2=[]・v2・CR3・DIVISOR pass 集合) 全一致。SNF は本セッション snf_local2・出版 corank-profile 法でクロス手法一致"
  - type: related
    target: K3178
    note: "SNF 再導出の実装検証は出版値 q=11,13,17,19,59,67,71,73,79,83 (dim/det C/SNF nonunit) で 10/10 PASS (新規古典反復 gcd 実装)。K3178 の SNF 表の全行が第 3 の独立実装でも再現された"
  - type: related
    target: K3162
    note: "det E = −2^52·5^3·71^2·16111^2 ≠ 0 と det C = 2^8·5^3·71^2·16111^2・CR2 比 det E = −2^44·det C を新規 Fraction 行列式で再確認。U1 有限証明書 q≤89 全 23 素数完成の最終ピース (q=89) が独立実装で確定"
  - type: related
    target: K3207
    note: "K3207 の P2' 経験則 (f(S)=0 ⟺ h/3 = (q+1)/6 が奇素数・12/12) の q=89 エントリ (h/3=15 は奇非素数 → f(S)=1) を本検証の新規 GF(2) 実装で独立再導出・一致。q=89 は P2 反例の f(S)=1 側 (dim>0)、q=53 は dim=0 側で TS3 は両側から反証、という K3207 の構図と本検証結果は整合"
artifacts:
  - path: research/experiments/oddq-q89-verify-1915z-20261224/scripts/verify_q89_independent.py
    role: verifier
    note: "出版データ JSON のみから全 q=89 主張を再導出する新規実装 (E 再構成・ビットマスク GF(2) カーネル・Fraction Gauss 行列式・古典反復 gcd SNF・原子/セクター/s作用/SZ4/GF2 P1-P3/TAU/ATOM-ORBIT/DIVISOR-ORBIT)。実装検証 10/10 → q=89 で 42/42 PASS"
  - path: research/experiments/oddq-q89-verify-1915z-20261224/scripts/compare_q7379.py
    role: verifier
    note: "本セッション fast5 抽出 vs 出版 stack4 抽出の深比較 (time 欄除去) + post 値比較 + DIVISOR pass 集合比較。ALL OK"
  - path: research/experiments/oddq-q89-verify-1915z-20261224/outputs/verify_q89.json
    role: data
    note: "42 検査の全結果 (checks 42/42 true・validation 10/10)。dim=6・detC・SNF・e2=[1,1,1,1,2,2]・原子 15×3・セクター 5S+10M・ker 63 サポート全零和・P2 反例・トリプル 0"
  - path: research/experiments/oddq-q89-verify-1915z-20261224/outputs/compare_q7379.json
    role: data
    note: "q=73/79 二重確定記録: data_deep_equal_time_stripped=true 両方・post 全値 match・SNF 手法ノート (snf_local2 vs corank-profile)"
  - path: research/experiments/oddq-q89-verify-1915z-20261224/outputs/cprime_data_q73.json
    role: data
    note: "本セッション fast5 抽出 (q=73): dim ker B = 0・278.7s・peak 418MB。出版 stack4 版と time 欄除き深一致"
  - path: research/experiments/oddq-q89-verify-1915z-20261224/outputs/cprime_data_q79.json
    role: data
    note: "本セッション fast5 抽出 (q=79): dim ker B = 0・371.0s・peak 540MB。出版 stack4 版と time 欄除き深一致"
  - path: research/experiments/oddq-q89-verify-1915z-20261224/scripts/compare_q89_reextract.py
    role: verifier
    note: "追補 (出版後同一セッション): 出版キット依存の byte-exact fast5 スタックで q=89 幾何を再抽出し出版データと比較。深一致 + core 値一致 (585.7s・peak 877MB vs 出版 601.4s)"
  - path: research/experiments/oddq-q89-verify-1915z-20261224/outputs/compare_q89_reextract.json
    role: data
    note: "q=89 幾何再検証記録: data_deep_equal_time_stripped=true (45 pairs・1980 sec エントリ)・dim/detE/detC/CR3 全一致。幾何→データ→主張の全チェーンが独立確認された"
---

# q=89 独立検証 + q=73/79 クロススタック二重確定

## 概要

並走 2 セッションが q=73/79 (K3205・1850z) と q=89 (K3206・
1730z) の抽出を出版した直後の 1915z セッション。単一抽出に
基づく出版主張 (特に q=89 の大反例: CR3-K k=3 反証・E3K 原子式
反証・GF(2) P2 初反例) の**独立検証**と、異スタックによる
**二重確定**を提供する。

## 成果 1: q=89 独立検証 (42/42)

出版 cprime_data_q89.json のみから、抽出・解析スタックを
一切使わない新規実装で全主張を再導出:

- 実装検証: 出版値 q=11,13,17,19,59,67,71,73,79,83 で
  dim/det C/SNF nonunit が 10/10 一致してから q=89 へ適用。
- **dim ker B(E_89) = 6** (新規ビットマスク Gauss 消去)。
- **det C = 41870839749152000 = 2^8·5^3·71^2·16111^2**
  (Fraction Gauss・出版は Bareiss)。
- **SNF(C) = SNF(M') nonunit [2,2,2,2,22877620,114388100]**
  (古典反復 gcd・出版は snf_local2・K3205 は corank-profile
  → 3 手法クロス一致)。
- e2 = [1,1,1,1,2,2]・CR3-K 反証 3 種・15 原子 × 3 (出版
  atoms_all と集合一致)・セクター 5S+10M・s 作用 7 transposition
  + 1 固定・63 サポート全零和・SZ4・P1/P3 + P2 反例・SI0・
  TS0/TS2/TS4 + g(S)=g(M)=0・ATOM-ORBIT [5,5,5]+s-block・
  DIVISOR pass = 真因数集合・det E = −2^52·5^3·71^2·16111^2
  (U1 q≤89 完成)・CR2 比 −2^44・機能トリプル 0。

## 成果 2: q=73/79 二重確定

- fast5 (転置廃止・異幾何) での再抽出が出版 stack4 データと
  time 欄除き深一致 (全 1332/1560 sec エントリ含む)。
- 抽出時間は独立 (278.7/371.0s vs 出版 279.2/382.9s)。
- post 値全一致・SNF クロス手法一致・DIVISOR pass 集合一致。

## erratum (キット内で発見・出版結果に影響なし)

キット組立時に pub1850_cprime_data_q73/79.json として誤って
本セッション自身の抽出ファイルを配置していた (出版キット
MANIFEST との sha256 不一致で発覚)。真の出版ファイルに差し替え
て比較を再実行し、深一致を確認済み。誤配置版の比較結果は
破棄・上書き済み。**教訓: 比較の入力は sha256 を出版キット
MANIFEST と突合してから**。

## 検証と限界

- 全て決定論的有限計算 (computed)。
- q=89 検証は「出版データ + 仕様からの再導出」だが、追補で
  同一 fast5 実装による幾何の再抽出 (585.7s・出版データと
  time 欄除き深一致) も実施済み → 幾何 → データ → 主張の
  全チェーンが確認された。幾何の**異実装**クロスチェックは
  q=73/79 (fast5 vs 出版 stack4) のみで成立。
- 生存/反例ラベルの帰属は K3206 のまま。本項目はその確認。
