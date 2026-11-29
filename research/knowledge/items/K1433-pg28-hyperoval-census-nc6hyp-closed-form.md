---
id: K1433
title: "PG(2,8) hyperoval全数census: 32,704個すべて正則 (hyperoval↔conic全単射・単一PGL(3,8)軌道・安定化群504) + NC_6^hyp(8) 閉形式 = N_0·C(9,5)+N_2·C(7,5) = 12,544·126+16,128·21 = 1,919,232 (=出版値・零逸脱) + AG(2,8) 6-cap partition 4,158,336 = 1,279,488+1,919,232+959,616+中間0 の再導出 + q=4対照 (表現多重度6)"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- 主結果1 [EXHAUSTIVE q=8]: PG(2,8)のhyperovalはちょうど32,704個で全て正則 (conic ∪ nucleus)。10-arc DFS censusと2次形式37,449本からのconic+nucleus構成が集合一致 → hyperoval↔conic全単射。
- 主結果2 [EXHAUSTIVE q=8]: 単一PGL(3,8)軌道 (size 32,704・安定化群位数504 = |PGL(2,8)|)。
- 主結果3 [EXHAUSTIVE q=8 + 組成]: NC_6^hyp(8) = N_0·C(9,5) + N_2·C(7,5) = 12,544·126 + 16,128·21 = 1,919,232。nucleus型6点集合 {nucleus+conicアフィン5点} の一意性 (包含多重度全数1・conic型と非交)。
- 補題L1 [PROVEN・標数2・一般q]: conicのnucleusを通る直線はすべて接線 ⟹ N∈ℓ∞ ⟺ ℓ∞が接線 ⟺ |C∩ℓ∞|=1。q=8全32,704 conicとq=4全1,008 conicで機械全数確認。
- [EXHAUSTIVE q=8]: AG(2,8) 6-cap 4,158,336 = conic型 1,279,488 + hyperoval(nucleus)型 1,919,232 + 完全 959,616 (すべてu=0・PG完全) + 中間層0。完全アフィンhyperoval 12,544 = 完全サイズ10 cap。
- [EXHAUSTIVE q=4]: hyperoval 168・conic 1,008・表現多重度6 (各hyperovalが6通りの(conic,nucleus)表現を持つ)・完全アフィンhyperoval 48 = #AG6(4)。項の和=集合数となる一意性はq=8で初めて成立。
- 条件つき一般偶数q式: NC_6^hyp(q) = q^3(q−1)^2/2·C(q+1,5) + q^3(q^2−1)/2·C(q−1,5)。「全hyperoval正則+hyperoval内conic一意+包含一意」の下で導出。q≥16は不正則hyperoval存在のため適用外。
- Addendum [EXHAUSTIVE q=16]: PG(2,16) 全1,048,320 conicでL1 (nucleus∈ℓ∞ ⟺ |C∩ℓ∞|=1) 全数成立・|C∩AG|別個数 522,240/65,280/460,800 がK1429出版q16 N_i値と完全一致。
relations:
- type: closes
  target: K1432
  note: K1432完了log resume (b)「q=8 hyperoval型6-cap 1,919,232の閉形式」を閉鎖。NC_6(8)=2,878,848 = conic型1,279,488 + 本閉形式1,919,232 + 完全959,616 と整合。
- type: depends_on
  target: K1429
  note: char-free N_i (N_0=q^3(q−1)^2/2=12,544・N_1=4,032・N_2=16,128 at q=8) を組成に使用。K1429のq=8中間層ゼロをhyperoval側から再検証。
- type: verifies
  target: K1421
  note: hyperoval型非conic 6-cap 1,919,232・完全サイズ10 cap 12,544 (=完全アフィン正則hyperoval) を独立再導出。
- type: verifies
  target: K1424
  note: 完全6-cap 959,616 がすべて u=0 (PG完全・無限遠追加可能ゼロ) をAG全数DFSで再確認。
- type: depends_on
  target: K1430
  note: #AG6(8)=4,158,336 (Lemma C組成) と本キットのAG DFS全数が一致。
artifacts:
- path: research/experiments/ag2q-pg28-hyperoval-census-nc6hyp-closed-form-20261129/PROOF.md
  role: proof
  note: 補題L1・正則性証明構造・閉形式導出・一意性・q4対照・バグ2件開示
- path: research/experiments/ag2q-pg28-hyperoval-census-nc6hyp-closed-form-20261129/out/hyperovals.txt
  role: data
  note: census原本 32,704行 (各行sorted 10点id)
- path: research/experiments/ag2q-pg28-hyperoval-census-nc6hyp-closed-form-20261129/out/nc6hyp_closed_form.json
  role: data
  note: 主張の構造化データ (q8・q4対照・条件つき一般式)
- path: research/experiments/ag2q-pg28-hyperoval-census-nc6hyp-closed-form-20261129/out/verify_indep.json
  role: data
  note: 独立検証器 (pure Python) V1..V4 全結果
- path: research/experiments/ag2q-pg28-hyperoval-census-nc6hyp-closed-form-20261129/MANIFEST.json
  role: data
  note: 出版19 file sha256ピン・fetch-back byte-exact (hyperovals.txt 936,320B含む)
scope: census・正則性・一意性・AG6 partition は q=8 の有限全数検査 [EXHAUSTIVE]。補題L1 は標数2の全称証明 (全数機械確認は q=4,8,16・偶数q≤16の全素数冪)。一般偶数q閉形式は「全hyperoval正則+一意性」条件つきで q≥16 には主張しない (不正則hyperovalの既知存在)。nucleus型がconicを含まないことの一意性はBézoutによる一般証明+全数機械確認。
evidence: 主実装 C++ (zig 0.13.0) と独立 pure Python 検証器 (別GF表・frozenset直線・AG6 DFS全数23秒) の2実装で全数値一致。2連続fresh runで決定的出力8 file byte-identical。出版20 file fetch-back byte-exact。宣言 (0a40ab98・事前登録1〜10) からの偏差ゼロ。devバグ2件 (normId正規化・fread型) はfail-close検出・PROOF.md §8に開示。 addendum (l1_q16): GF(16) modulus誤用 (0x25→正0x13) をfail-close検出・開示。標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費。
---

# PG(2,8) hyperoval全数census と NC_6^hyp(8) 閉形式

## 主張

1. PG(2,8) の hyperoval はちょうど 32,704 個で、すべて正則 (conic ∪ nucleus)。hyperoval↔conic は全単射。
2. PGL(3,8) 作用で単一軌道。安定化群位数 504 = |PGL(2,8)|。
3. **NC_6^hyp(8) = N_0·C(9,5) + N_2·C(7,5) = 12,544·126 + 16,128·21 = 1,919,232**
   (K1421/K1429 出版値と零逸脱)。ここで N_i は |C∩AG| = 9/8/7 別 conic 数
   (N_0=12,544・N_1=4,032・N_2=16,128・K1429 char-free 公式と一致)。
4. AG(2,8) の 6-cap は 4,158,336 = 1,279,488 (conic型) + 1,919,232 (nucleus型) + 959,616 (完全・u=0) + 0 (中間層)。
5. q=4 では表現多重度6 (各hyperovalが6通りの (conic,nucleus) 表現) で項の和≠集合数。「項の和=集合数」の一意性は q=8 で初めて成立。

## 証明概要

正則性: 10-arc DFS census (32,704) と conic+nucleus 構成 (32,704・すべて10-arc) の集合一致。
閉形式: hyperoval H=C∪{n} のアフィン6点集合は n を含むかで二分され、n を含むもの = {n}∪(C∩AG の5点)
(conic を含まない: 6点が conic C' 上なら |C∩C'|≥5>4 (Bézout) で C'=C・n∈C 矛盾)。
nucleus は L1 より k=9,7 でアフィン、k=8 では ℓ∞ 上 (アフィン6点集合なし)。
一意性: hyperoval 内 conic は一意 (Bézout)。6点集合の hyperoval 包含多重度は全数 1 (機械)。
よって集合の個数は項の和に等しい。

## 限界

- q≥16 の不正則 hyperoval に対する 6-cap 寄与は本 item の範囲外 (条件つき一般式は適用外と明記)。
- 中間層ゼロの一般偶数q化 (不完全非conic 6-cap ⊆ hyperoval) は q=4,8 全数のみ。

## ステータス

K1432 完了log resume (b) を閉鎖。宣言偏差ゼロ。devバグ2件開示。
標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict不消費。
