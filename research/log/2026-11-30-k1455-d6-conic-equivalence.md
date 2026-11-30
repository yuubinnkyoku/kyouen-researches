# 2026-11-30 K1455: D6 退化 ⟺ conic 6-subset の全称同値 (補題N4 pencil nucleus 単射性)

高速レーン。着手時 HEAD `2519e1ceb6af093e3d8621f2a95e4b42853bdb3` (K1454 改番削除)。
着手前に search_code で `id: K1455`・`id: K1456` の不在を確認 (K番号衝突の K1454 lesson を踏襲)。

## 動機

K1454 系D6 は「conic 上の 6-subset ⟹ D6 退化 (6 pentagon 共有点一致)」を全称証明し、
逆方向 (退化 ⟹ conic 上) を EXHAUSTIVE q≤16 の観察として残した。今回これを閉じた。

## 発見と証明 (PROVEN・全称 q=2^h)

**補題N4 (4-arc pencil の nucleus 単射性)**: 4-arc を通る二次形式の全体は
P⁵ 内の射影直線 P¹ (q+1 成員)。3 つの line-pair 成員の nucleus は相異なる 3 対角点
(積 l·m の polar kernel は交点 l∩m・対角点の相異なる性は K1454 補題D′)。
nucleus n の形式全体 {d=f=0} (n=(0,1,0) 正規形) は P³。pencil の相異なる 2 成員が
同一 nucleus をもてば P¹ ⊆ P³ となり全成員・特に 3 line-pair の nucleus が n に一致
して対角点一致と矛盾。ゆえに nucleus 写像は単射で、**同一 nucleus の conic は
4-arc を通って高々 1 つ**。

**定理D6c**: 6-arc S で (i) conic 上 ⟺ (ii) 6 pentagon 点一致 ⟺ (iii) ある 2 点が一致。
(iii)⟹(i) が核心: n_i = n_j なら C(S∖p_i), C(S∖p_j) は共通 4 点 S∖{p_i,p_j} を通って
nucleus が等しいので補題N4 系より同一 conic、6 点すべてが載る。

**系1**: D6 退化数 = conic 6-arc 数 (全称)。H 内では C(q+1,6) が q 非依存で成立
(K1454 の計数一致が全称に昇格)。
**系2**: 非 conic 6-arc の 6 pentagon 点は相異なる。
**系3**: δ の塔の 6 点段は「conic 検出」への退化として意味論が確定。

## 検証

- probe_d6_equivalence.py 21 checks PASS (P0 GF・P1 hyperoval・P2 補題N4 pencil 単射
  (q=8..64・line-pair nucleus=対角点)・P3 conic 6-subset 180 件・P4 一般 6-arc
  1,450 標本で「2 点一致 ⟺ conic 上」を陽性例込み (72/9/4) で確認・
  P5 H 内 6-subset 全列挙 q=8 (210)・q=16 (18,564): 退化数 84/12,376=C(q+1,6)・
  退化点=N・非退化は 6 点相異なる・全共線 0 件・P7 PG(2,4) 6-arc 完全全列挙
  168 hyperoval 全件 6 点相異なる)。
- verify_d6_equivalence.py 14 checks ALL_OK (独立実装: log 表なし carry-less GF +
  Fermat 逆元・別既約多項式 (h=3: x³+x²+1, h=4: x⁴+x³+x+1, h=5: x⁵+x³+1, h=6: x⁶+x⁵+1)・
  conic は line-pair pencil 構成・nucleus は 3 方程式掃き出し・δ は別ペア順・別 LCG)。
- 両スクリプト 2 走 byte 同一: probe out sha256 `f5257adbb7c267da36206de8daea884f485d96b2eef64cdd695754143ab03194`
  / verify out sha256 `6462b75e145174d0a141efe7c968e683bfb21fad15385d526ab6a54b5179a146`
  (stdout も 2 走同一)。

## 開発バグ (PROOF.md §6 開示)

1. pentagon 点の非正規化による誤 FAIL (norm_pt で解決)。
2. verify の Fermat 逆元を実装誤り (clmul(a,q-2)=積で冪でない → powm)。
3. verify の h=5/6 候補多項式が可約で非可逆元上の位数計算が無限ループ (cap 追加・
   多項式差し替え。K1454 lesson 1 と同種)。
4. stdout バッファリングによる誤った hang 診断 (-u で解決)。
5. CAND_POLY に h=2 漏れ (KeyError → 追加)。

## 出版

experiment dir `research/experiments/ag2q-d6-conic-equivalence-20261130/`
(kit 4 + out 2) + K1455 item + K1454 item 更新 (系D6 alias/scope/relation) + 本 log。
1 commit。

## 残務 (次の候補)

- (a) 系H の C(S)∩H 交点計数・N5/N6 接続 (K1454 レジューム (a))。
- (b) LS/monomial hyperoval (K1453) 内 5-subset の pentagon (conic 非内接型)。
- (c) 非退化 6 点の非共線 (0 件観察) の全称証明。
- (d) K1445 item 側 relation 整理 (K1454 レジューム (c))。
- 次の K 番号: **K1456** (着手時に search_code で `id: K1456` の実在を必ず確認)。

標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
