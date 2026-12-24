# log-2026-12-24-oddq-gf2-p2prime-1730z

## 2026-12-24 19:2x-19:5xZ — 1730z fastlane 第 3 ハーフ

### 背景

Commit 1 (abd87066・q=89 抽出キット + K3206) と Commit 2
(166d85e1・5 items の q=89 マージ・fetch-back 5/5 byte-exact) を
出版済み。次の価値ある課題として K3206 レジュームの (b)「P2 反例の
理論化」に着手。

### 経過

1. 出版済み gf2_functionals.json (1550z・8 素数) を取得し f(S) 表を
   整理。q=83/89 の値は q83_post/q89_post と一致を確認。
2. **q=47/53 が GF(2)/TAU 判定から漏れていることを特定** (0630z は
   det C 中心で GF(2) 汎関数は未実施・1550z probe の QS は
   [5,11,17,23,29,41,59,71])。両素数の抽出データは出版済み
   (oddq-deck-tclosed-0630z) なので判定は軽い。
3. 1550z 出版 probe_gf2_functionals.py を取得・load_q と QS の
   2 行のみ拡張 (12 素数) して実行。
4. **q=53 で P2 第 2 反例を発見** (f(S)=1 vs pinned 8≡0・G1=False)。
   q=47 は P2 生存。既存 8 素数は全て出版値を再現。
5. −1 個数の実測値 (cntS/cntM) を全 12 素数で計算したところ
   **f(S)=0 がちょうど h/3 ∈ {3,5,7} (奇素数) の q={17,29,41} で
   起きている**ことを発見 → P2′ 剰 (f(S) = 0 ⟺ h/3 奇素数) が
   12/12 で成立。q=5 の既知の「異常」(h/3=1) も統一される。
6. TS1/TS3 の反例集合も {5,53,89} で同一。**TS3 は q=53 が
   false positive・q=89 が false negative で両側から反例**。
7. summarize_p2prime.py (L1-L5) を書いて検証。ALL PASS・
   2 回実行 byte-identical。
8. 依存の byte-exact 性を検証中に **cprime_shadow_kernel.py の
   fetch で trailing newline が 1 個余分に付く問題** (過去セッション
   の既知 lesson) を再確認・4 データ JSON + カーネルを出版
   MANIFEST-sha256 と照合して修復 (101fde80… 一致)。
9. **own-bug 発見・修復**: Commit 2 (166d85e1) の K3202 title から
   YAML 閉じクォートが欠落していた (前回マージの old/new 文字列で
   閉じクォートを取り落とした)。本コミットの K3202 更新で修復。

### 出版

- キット research/experiments/oddq-gf2-p2prime-1730z-20261224/
  (README・MANIFEST-sha256・MANIFEST-dependencies・scripts 2・
  outputs 2)
- K3207 item (P2′ 則・conjectured)
- K3202 更新 (q=53 第 2 反例・P2′ relation・title クォート修復)
- claim + 本 log

### 技術 lessons

- **出版済み抽出データの検定カバレッジを横断確認する価値が高い**:
  0630z の q=47/53 は det C には使われたが GF(2)/TAU には通されて
  おらず、「既に持っているデータからの新反例 + 新法則」が 30 分で
  得られた。抽出コストゼロ。
- f(S) のような軽い汎関数は素数追加のたびに全素数で再判定すべき
  (今回の q=53 反例は q=89 出版の副産物としてのみ発見可能だった
  わけではなく、0630z 時点でも計算可能だった)。
- get_file_contents → heredoc 保存は trailing newline +1 の罠が
  3 度目 (sha256 照合で毎回検出・修復手順は確立済み)。

### 次回レジューム

1. **q=149 (h=75・h/3=25) が P2′ の判別実験** (旧 P2 は 0・P2′ は
   1 を予測)。q=101/107 は両予測一致。いずれも 26-bit pack 拡張が
   前提 (q ≥ 97)。
2. P2′ の機構解明: E 行列 sec テーブルの閉形式化 (0400z 模型)。
   f(S) は S-tau 行の M 列上の −1 個数の偶奇で、h/3 の素数性が
   これを決める構造の解明。
3. K3206 レジュームの (a) q=89 原子明示形
   ({i,23−i,60+i} + {24+j,54+j,59−j}) の理論化・原子数系列
   3·(1,2,5) の一般式は未着手 (本ハーフでは P2′ を優先)。
4. K番号は K3208 以降 (push 直前に commit 走査で再確認)。

### Addendum 1 (19:5xZ — Commit 4)

K3207 の「出版済みデータの検定カバレッジ」視点を K3204
(DIVISOR-ORBIT) に適用したところ、抽出データ検証 (1630z light
q=3..43 + 1850z 追補 59,67,71,73,79,83 + K3206 post の 89) に
q=47/53 が未実施だったことを発見。1630z 出版スクリプトの
do0_sanity + sweep を 0630z 出版データに直接適用 (再抽出なし)。
両方 pass = 真因数集合・converse OK で **抽出データ検証は抽出済み
全素数で完結**。キットに Addendum 1 セクション + ドライバ + 出力
3 JSON・K3204 に追補 2 を追加して出版 (Commit 4)。

技術メモ: divisor_orbits.py はモジュール import 時に 0400z コア
(oddq_norm_model 等) を要求するが、sweep 自体はペアデータのみ
使用。ドライバで再抽出を回避した (出版データ byte-exact の方が
検証として強い)。

### Addendum 2 (Commit 5): CRT k-structure 補題 (K3209)

前回レジュームの「k=4 は q=107」を検算したところ二重の誤りを
発見 (12 ∤ 54・k=4 は q ≡ 23 mod 24 を強制)。これを機に E3K
(6k | q+1) と mod-24 ヒューリスティックの CRT 交差を系統化:
補題 A (k ≡ 0 mod 4 は両クラスで不可能 → dim=8 は mod-24 の下で
不存在)・B (q≡17 は k 奇数)・C (q≡11 は k 奇数または k≡2 mod 4)。
既知 6 例外 6/6 整合。標的精緻化: q=107 (許容 k={1,2,3,6,9,18}・
k=6/9 の最初の候補)・q=179 (k=5 の最初の候補)・q=113/137 (k=19/23)。
q=149 は mod-24 陰性で、K3207 の P2′ 判別実験予測 (f(S)=1) と
dim 経由でも整合。

検証: crt_k_structure.py (自己完結・純算術・データ依存なし) で
ALL CHECKS PASS・決定的。キット Addendum 2 + K3209 item + claim/log
追記で出版 (Commit 5)。K3209 は push 直前の commit 走査で空き確認
済み (search_code 0 件)。head 8474fc1e (n11 1940z・log 1 ファイル
のみ・無関係) の上に push。

技術lesson: なし (単一の自己完結スクリプト・外部データ不使用で
heredoc trap も fetch 修復も不要だった)。

### Addendum 3 (Commit 6): 1550z probe family の q=47/53 適用

Commit 3/4 と同じ「出版済みデータの検定カバレッジ」視点を
1550z キットに拡大したところ、check_sector_ind.py と
check_tau_split.py が q=47/53 に未実施だったことを発見
(1550z は {5,…,71}+67・1850z v2 は {5,…,83}・q=89 は K3206)。
3 checker (SI・TS・SZ6) を load_q 拡張ドライバで q=47/53 に適用。

結果: (1) SECTOR-IND は両素数で dim-0 証明書どおり (SI0=False)
で、**dim>0⟺SI0 が抽出済み 3|h 全 12 素数で判定済みに**。
(2) TAU-SPLIT は q=47 が全検定 True・**q=53 が TS1/TS3 False
(g(S)=0・g(M)=2) で Commit 3 の GF(2) 反例が整数レベルでも
確認** (TS0/TS2/TS4/tangcorr は両素数 True・P2′ 分類どおり)。
(3) SZ6 は両素数 PASS。ドライバは出版 checker の 8/9 素数ループ
も再実行して出版 ALL_PASS 値を完全再現。

技術lesson: (a) get_file_contents は content が [{text: notice},
{resource: {text: 本文}}] 形式で返る — 本文は resource.text・
notice 内の SHA は git blob sha1 なので fetch-back 検証に使える
(0235z lesson の再用・今回の byte-exact 検証は全てこの SHA 照合)。
(b) btoa は非 ASCII で落ちるので TextEncoder→binary string 変換
が必要 (fetch→base64 保存ルート)。 (c) 出版 checker の module
import は module-level QS ループも走るので「再現 cross-check」
がタダで付いてくる。
