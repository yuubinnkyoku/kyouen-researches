# oddq-q89-verify-1915z-20261224

q=89 出版結果 (K3206・1730z fastlane) の**独立検証**と
q=73/79 (K3205・1850z fastlane) の**クロススタック二重確定**
(1915z fastlane・本セッション)。

本セッションは q=89 の再抽出も q=73/79 の初抽出も行っていない。
並走セッションが両方の抽出を出版済みだったため、単一抽出に
基づく出版主張の**独立再導出** (検証) と、異スタックによる
**独立再抽出** (二重確定) に切り替えた。出版データ・相手キット
ファイルには一切触れていない (非接触・collusion 回避)。

## 成果 1: q=89 全主張の独立検証 (42/42 PASS)

K3206 の数値は全て単一の 1730z fast5 抽出
(cprime_data_q89.json) に基づく。本キットはその**データ JSON
のみ**から、抽出・解析スタックを一切 import しない新規実装で
全主張を再導出した (`scripts/verify_q89_independent.py`・
`outputs/verify_q89.json`):

- E 再構成 (データ仕様 rows/pairs/sec/tang_D から)
- GF(2) カーネル次元 (新規ビットマスク Gauss 消去)
- 出版 ker_supports_P 基底の membership + rank 検査
- core C (補題 CR 正規化) + Fraction Gauss による厳密行列式
  (出版は Bareiss)
- 古典的反復 gcd による整数 SNF (出版は snf_local2 = 局所
  Smith 消去 Z/p^E) — **SNF はクロス手法一致**
- column-class 原子・セクター純度・s 作用・SZ4・GF(2) P1/P2/P3・
  TAU TS0/TS2/TS4・ATOM-ORBIT (mod-6 ブロック)・DIVISOR-ORBIT
  全 M スイープ・det E・CR2 比・機能トリプル

新規実装 (カーネル・det・SNF) はまず出版値 q = 11, 13, 17, 19,
59, 67, 71, 73, 79, 83 (dim ker B・det C・SNF nonunit) で
**10/10 検証**してから q=89 に適用した。

**全 42 検査 PASS** (outputs/verify_q89.json の checks):
dim ker B(E_89) = 6・det C = 2^8·5^3·71^2·16111^2 (非平方)・
det M' = −det C・SNF(C) = SNF(M') nonunit
[2,2,2,2,22877620,114388100] (a,5a 型)・e2 = [1,1,1,1,2,2]・
v2(det C) = 8・CR3-K の k=3 予測は 3 種すべて反証
(v2 8≠12・gap 2≠6・e2 [1,1,1,1,2,2]≠[1,1,2,2,3,3])・
15 原子 × 3 (出版 atoms_all と集合一致・E3K 原子式 9×5 は
反例)・セクター純度 5S+10M・s 作用サイクル型一致 (7 transposition
+ 1 固定・原子 {4,19,64})・63 サポート全零和 + サイズ
ヒストグラム一致・SZ4・GF(2) P1/P3 + **P2 反例確定**
(f(S)=1 vs pinned 0・q≥11 で初)・SI0 (1_M ∈ ker2)・
TS0/TS2/TS4 + g(S)=g(M)=0・ATOM-ORBIT [5,5,5] + s-block 公式・
DIVISOR pass = 真因数集合 + 出版一致・det E = −2^52·5^3·71^2·16111^2
(→ **U1 有限証明書 q≤89 全 23 素数完成**)・CR2 比
(det E = −2^44·det C)・機能トリプル 0 本。

## 成果 2: q=73/79 クロススタック二重確定

K3205 の出版抽出は stack4 最小構成 (fast3 幾何 + GF4
シングルトン + 26-bit pack)。本セッションは**異幾何実装**の
fast5 スタック (point_lines 転置完全廃止・key2li 線復元) で
q=73/79 を独立再抽出し、`scripts/compare_q7379.py`
(`outputs/compare_q7379.json`) で比較した:

- **cprime_data JSON が time 欄を除き深一致**
  (q=73: 37 pairs・1332 sec エントリ・q=79: 40 pairs・1560 sec
  エントリ・全フィールド)。抽出時間は独立
  (q=73: 278.7s vs 出版 279.2s・q=79: 371.0s vs 出版 382.9s・
  peak 418/540MB) で別ランンであることを確認。
- post 値全一致: det C・SNF(C)/SNF(M') nonunit・e2・v2・CR3・
  DIVISOR pass 集合 (出版 divisor_orbits JSON と直接一致)。
- **SNF クロス手法**: 本セッションは snf_local2 (局所 Smith
  Z/p^E)、出版は corank-profile 法で同一値。
  q=73: det C = 3·226663²・SNF = [1^35, 226663, 679989]。
  q=79: det C = −16406623² = −(257·63839)²・
  SNF = [1^38, 16406623, 16406623]。両方 dim ker B = 0。

**erratum (本キット内で発見・出版結果への影響なし)**:
キット組立時、pub1850_cprime_data_q73/79.json として誤って
本セッション自身の抽出ファイルを配置していた (sha256 が
出版キット MANIFEST と不一致で発覚)。真の出版ファイル
(1850z キット outputs/ と byte-exact・sha256 照合済み) に
差し替えて比較を再実行し、深一致・全 post 値一致を確認した。
誤配置版での比較は mine-vs-mine の無効比較であり、
outputs/compare_q7379.json は差し替え後の正規版で上書き済み。

## 成果 3: q=89 幾何自体の再検証 (fast5 再抽出・深一致)

上記 2 つで「出版データ → 主張」の再導出は完了したが、
「幾何 → 出版データ」の再実行が残っていたため、同一の
検証済み fast5 スタック (出版キットの byte-exact 依存) で
q=89 抽出を再実行した (`scripts/compare_q89_reextract.py`・
`outputs/compare_q89_reextract.json`):

- **再抽出データが出版 cprime_data_q89.json と time 欄を除き
  深一致** (45 pairs・1980 sec エントリ・全フィールド)。
- core 値一致: dim ker B = 6・det E = −2^52·5^3·71^2·16111^2・
  det C = 2^8·5^3·71^2·16111^2・CR3 = False。
- 抽出時間は独立 (585.7s・peak 877MB vs 出版 601.4s・877MB)
  で別ランであることを確認。

これで q=89 の全チェーン (幾何 → データ → 主張) が独立確認
された。ただし幾何の再実行は同一実装 (fast5) による
replication であり、q=73/79 のような異実装クロスチェックは
「出版 stack4 vs 本セッション fast5」に対してのみ成立。

## 実行方法

```sh
python3 scripts/verify_q89_independent.py   # -> outputs/verify_q89.json
python3 scripts/compare_q7379.py            # -> outputs/compare_q7379.json
python3 scripts/compare_q89_reextract.py     # -> outputs/compare_q89_reextract.json
```

依存データ (出版キット由来・MANIFEST-dependencies.txt で
sha256 管理): cprime_small・q59/67/71/83 データ
(q83-stack4-1730z キットと共通)・q89 一式 (q89-fast5-1730z
キット)・pub1850_* (u1-holes-1850z キット)。

## 検証の性質

上記はすべて決定論的有限計算 (computed)。検証は「出版データ
+ その仕様からの再導出」であり、q=89 の幾何自体は同一
fast5 実装による再抽出 (成果 3) で、異実装による幾何の独立
再実行は q=73/79 (fast5 vs 出版 stack4) のみ。E3K・CR3-K・
SECTOR-IND・TAU-SPLIT・ATOM-ORBIT の生存/反例ラベルは K3206
のままで、本キットはその確認のみ。
