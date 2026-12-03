---
id: K1455
title: "6-arc の D6 退化と conic の全称同値 (char 2): 補題N4 (4-arc を通る conic pencil の nucleus 写像は単射・同一 nucleus の conic は高々1つ) により、6-arc の 6 つの pentagon 共有点が「ある2つ一致」するのは 6 点が conic 上にあるとき且つそのときに限る。D6 退化数 = conic 6-arc 数 が q に依らず成立 [PROVEN・全称 q=2^h]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 補題N4: 4-arc を通る二次形式の全体は P⁵ 内の射影直線 (pencil, q+1 成員) で、3 つの line-pair 成員の nucleus は相異なる 3 対角点 (l·m の polar kernel は交点 l∩m)。nucleus が固定点 n の形式全体は線形部分空間 P³ (n=(0,1,0) 正規形で d=f=0) なので、pencil の 2 成員が同一 nucleus をもてば P¹ ⊆ P³ となり全成員・特に 3 line-pair の nucleus が n に一致して対角点一致 (K1454 補題D′ に矛盾)。ゆえに nucleus 写像 P¹→PG(2,q) は単射で、同一 nucleus の非退化 conic が 4-arc を通るのは高々 1 つ。"
- "[PROVEN・全称] 定理D6c: 6-arc S = {p₁..p₆} について (i) S ⊂ ある conic ⟺ (ii) 6 つの部分 pentagon の共有点 n_i がすべて一致 (D6 退化) ⟺ (iii) ある i≠j で n_i = n_j。(iii)⟹(i): C(S∖p_i) と C(S∖p_j) は共通 4 点を通り nucleus が等しいので補題N4 により同一 conic、それは 6 点すべてを含む。"
- "[PROVEN・全称] 系1: D6 退化 6-subset の個数 = conic 上の 6-arc の個数。正則 hyperoval H 内では conic 6-subset が C₀ の 6-subset のみ (K1454 conic 分類) なので退化数は C(q+1,6) が q に依らず成立 (K1454 の q≤16 全列挙一致が全称に昇格)。"
- "[PROVEN・全称] 系2: conic 上にない 6-arc の 6 つの pentagon 共有点は相異なる (どの 2 点も一致しない)。δ の塔の 6 点段は「conic 検出」への退化として確定する (4点→直線、5点→点、6点→conic 退化のみ)。"
relations:
- type: extends
  target: K1454
  note: 系D6 の残務だった逆方向 (D6 退化 ⟹ conic 上) を全称証明して同値を完成。nucleus の一意性議論は K1454 補題D′ (3 対角点の相異なる性) を core で使用。
- type: depends_on
  target: K1454
  note: 5-arc の一意 conic (補題N1)、pentagon 共有点 = conic nucleus (定理P)、H 内 conic 分類に依拠。いずれも全称証明済み。
- type: related
  target: K1453
  note: '単項式超楕円 M_d の 5-subset (conic 非内接型) は定理D6c の「conic 外」側に落ち、6-subset の退化条件は M_d 内では同値のまま適用可能 (残務: M_d 内 6-subset の D6 退化の記述)。'
artifacts:
- path: research/experiments/ag2q-d6-conic-equivalence-20261130/PROOF.md
  role: proof
  note: 補題N4・定理D6c・系1/2/3 の完全証明と開発バグ6件の開示
- path: research/experiments/ag2q-d6-conic-equivalence-20261130/probe_d6_equivalence.py
  role: verification
  note: 主実装。21 checks PASS (補題N4 pencil 単射 q=8..64、conic/非conic 6-arc 標本、H 内 6-subset 全列挙 q=8/16、PG(2,4) 6-arc 完全全列挙 168 hyperoval)。2走 byte 同一 out sha256 f5257adb…
- path: research/experiments/ag2q-d6-conic-equivalence-20261130/verify_d6_equivalence.py
  role: verification
  note: 独立実装 (carry-less GF + Fermat 逆元・別既約多項式・line-pair pencil conic・別 nucleus 掃き出し・別 LCG)。14 checks ALL_OK。2走 byte 同一 out sha256 6462b75e…
- path: research/experiments/ag2q-d6-conic-equivalence-20261130/out/probe_d6_equivalence.json
  role: output
  note: probe 実行ログ
- path: research/experiments/ag2q-d6-conic-equivalence-20261130/out/verify_d6_equivalence.json
  role: output
  note: verify 実行ログ
- path: research/log/2026-11-30-k1455-d6-conic-equivalence.md
  role: completion
  note: 経緯・検証・開発バグ・残務
scope: PG(2,q) 標数2・任意 q=2^h の全称命題 (q=2 は 6-arc 不存在で空虚的、q=4 は完全全列挙+全称証明)。標数奇数は対象外 (対角点非共線)。「非退化 6 点の全共線は起こらない」は EXHAUSTIVE q≤16 の観察のままで全称主張しない (系2 の相異なる性とは別命題)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1455: D6 退化と conic の全称同値

## 主張

PG(2,q)、q=2^h、標数2。6-arc S の 6 つの部分 pentagon の対角線共有点
n_i (K1454 定理P により S∖p_i の conic の nucleus) について、

- (i) S が conic 上にある、
- (ii) n_1 = … = n_6 (D6 退化)、
- (iii) ある i≠j で n_i = n_j、

はすべて同値。核心は補題N4: 4-arc を通る conic pencil の nucleus 写像は単射
(2 成員が同一 nucleus をもてば、pencil 全体が nucleus-n 形式空間 P³ に入り、
line-pair 3 成員の nucleus (= 3 対角点) がすべて n に一致して
K1454 補題D′ に矛盾)。

## 帰結

- D6 退化数 = conic 6-arc 数 (全称)。正則 hyperoval H 内では C(q+1,6) が
  q に依らず成立し、K1454 系D6 の「q≤16 全列挙一致」が全称証明に昇格。
- 非 conic 6-arc の 6 pentagon 点は相異なる (K1454 の「非退化は非共線」観察に
  「そもそも 2 点も一致しない」強化版が加わる)。
- δ の塔は 6 点段で「conic 検出」への退化として意味論が確定
  (4点→直線、5点→点、6点→conic 退化のみ、それ以上は進まない)。

## 検証

- probe 21/21・独立 verifier 14/14 (carry-less GF・Fermat 逆元・別既約多項式・
  line-pair pencil conic・別 nucleus 掃き出し・別 LCG)。両 2 走 byte 同一。
- P4 は一般 6-arc 標本 1,450 件で「2 点一致 ⟺ conic 上」を陽性例込み
  (on-conic 72/9/4 件) で確認、P5 は H 内 6-subset 全列挙 (q=8: 210・
  q=16: 18,564) で退化数 84/12,376 = C(q+1,6) を再現、P7 は PG(2,4) の
  6-arc (hyperoval 168 個) を完全全列挙。
- 開発バグ 6 件 (pentagon 点の非正規化・Fermat 逆元の実装誤り・可約多項式で
  の無限ループ等) は PROOF.md §6 に開示。

## 限界・残務

- 「非退化 6 点の全共線は起こらない」は EXHAUSTIVE q≤16 の観察 (全称主張せず)。
- LS/monomial hyperoval 内 6-subset への適用は未着手。
- 標数奇数は対象外。
