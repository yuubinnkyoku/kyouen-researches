---
id: K1383
title: AG(2,3) (=Hesse配置 9₄12₃) の PG(2,q) 埋め込み: 一般q計数公式の全称証明 (総数 = m·|PGL(3,q)|/432・存在 ⟺ q ≢ 2 mod 3)
kind: proposition
status: proved
topics: [steiner-triple-system, ag23-embedding, hesse-configuration, finite-geometry, general-q]
aliases: [AG(2,3) embeddings in projective planes, Hesse configuration realizability, STS(9) projective embedding]
relations:
- type: extends
  target: K1382
  note: K1382 型III (280軌道 = AG(2,3) 埋め込み) の一般q問題 (K1382 レジューム) への
    有限掃引と予想。q=4 の 280 は K1382 軌道と較正一致。
- type: related
  target: K1380
  note: q=7 の埋め込み総数 26,068 が K1380 の PG(2,7) 三角形数と偶然一致
    (q=4, 9 では不一致なので偶然として記録)。
artifacts:
- path: research/experiments/ag23-hesse-embedding-q-sweep-20261128/README.md
  role: document
- path: research/experiments/ag23-hesse-embedding-q-sweep-20261128/out/verification.json
  role: data
- path: research/experiments/ag23-hesse-embedding-q-sweep-20261128/scripts/ag23_embedding_search.js
  role: solver
- path: research/experiments/ag23-hesse-independent-verification-20261128/README.md
  role: document
- path: research/experiments/ag23-hesse-independent-verification-20261128/out/verification.json
  role: data
- path: research/experiments/ag23-hesse-independent-verification-20261128/scripts/ag23_independent_verification.js
  role: solver
- path: research/experiments/hesse-embedding-q-mod3-theorem-20261128/README.md
  role: document
- path: research/experiments/hesse-embedding-q-mod3-theorem-20261128/out/verification_theorem.json
  role: data
- path: research/experiments/hesse-embedding-q-mod3-theorem-20261128/out/sweep_results.json
  role: data
- path: research/experiments/hesse-embedding-q-mod3-theorem-20261128/scripts/verify_theorem.py
  role: solver
- path: research/experiments/hesse-embedding-q-mod3-theorem-20261128/scripts/sweep.py
  role: solver
scope: 一般q (q = p^k ≥ 3) の計数公式・一様性・退化解ゼロ・char 3 分類まで全称証明
  (2026-11-28・Hesse埋め込み定理)。q ≤ 32 の15素体冪は掃引で直接検証。
  存在条件は文献定理 (L-B&W 2019) とも独立な自己完結証明。
evidence: 3段階の独立した機械検証: (1) 元掃引 (宣言 99c706f3・fresh Node)、
  (2) 独立検証レーン (方法A 部分集合列挙 + 方法B 独立コード路)、
  (3) Hesse埋め込み定理 (宣言 a6e8dc77・publish-then-execute・fresh Python/JS):
  E1/E2/E3 の ℤ 上因数分解の記号恒等式 (V1a/V1b)・72行列式の norm-1 単元分解 (V3/V4)
  による退化解ゼロの全称証明・15 field 掃引 (V6 は q≤169 の式照合)・JS 独立実装。
---

# AG(2,3) (Hesse配置) の PG(2,q) 埋め込み

## 定義

S ⊆ PG(2,q) が AG(2,3) 埋め込みであるとは、9点からなり、12本の PG(2,q) 直線が S 内に
ちょうど3点をもち、それら12 triple が S の点対をちょうど1回覆う (STS(9)) こと。
全直線が S を {0,1,3} 点で刺す (非退化・K1382 型IIIの性質)。

## 定理 (Hesse埋め込み定理・2026-11-28・全称証明)

**PG(2,q) (q = p^k ≥ 3) への AG(2,3) 埋め込みの総数は m(q)·|PGL(3,q)|/432。**
m(q) = 2 (q ≡ 1 mod 3), 1 (q ≡ 0 mod 3), 0 (q ≡ 2 mod 3)。

さらに:
1. **一様性**: 錨 (A,B,D)=(e1,e2,e3) 固定のもと、c ∈ line(A,B)∖{A,B} と
   g ∈ line(A,D)∖{A,D} の任意の組 (γ,δ) に対し、有効な第4点はちょうど m(q) 個。
   退化解 (3条件成立だが非退化検査に落ちる解) は全 q で恒等的に 0 (全称証明)。
2. **char 3 分類**: q = 3^k では、埋め込み9点+12直線に ℓ∞ 上の相異なる共点
   X_0..X_3 (4並行クラスの共点) を足した13点13直線はちょうど PG(2,3) 部分平面で、
   **全埋め込み = 全 PG(2,3) 部分平面のアフィン部分**。総数 = 13·#subplanes
   (q=9: 13×7,560 = 98,280 ✓、q=27: 13×50,218,623 = 652,842,099 ✓)。
3. **存在条件 ⟺ q ≢ 2 mod 3** は従 (文献 L-B&W 2019 による定理化と独立)。

証明の骨格 (詳細は実験キット README): 錨付きパラメータ化
a=(1,0,0), b=(0,1,0), d=(0,0,1), c=(1,γ,0), g=(1,0,δ), e=(1+t,γ,tδ),
f,h,i は決定的交点、の残る3条件の行列式が ℤ 上で
**E1 = γδ²(t²+t+1), E2 = −γδ(t²+t+1), E3 = γδ(t²+t+1)** に因数分解され、
t²+t+1=0 上で残る72個のtriple行列式がすべて γ^iδ^j×(norm-1 単元 {±1,±t,±(1+t)})
となり任意標性で非零、36対の cross 条件も同様。char ≠ 3 では t²+t+1=0 が根をもつ ⟺
3 | (q−1)、char 3 では t=1 が一意、q ≡ 2 mod 3 では根なし (非存在)。
計数は AGL(2,3) の sharply transitive 性 (432 = 9·8·6) で仕上げる。

## 有限掃引 (q ≤ 32・15素体冪)

| q | 総数 | m | 備考 |
|---|---|---|---|
| 3 | 13 | 1 | 全埋め込み = 13直線の補集合 |
| 4 | 280 | 2 | K1382 型III軌道と較正一致 |
| 5 | 0 | 0 | 非存在 (定理どおり) |
| 7 | 26,068 | 2 | |
| 8 | 0 | 0 | 非存在 |
| 9 | 98,280 | 1 | 13×#subplanes(7,560) |
| 11 | 0 | 0 | 非存在 |
| 13 | 3,752,476 | 2 | |
| 16 | 19,801,600 | 2 | 新規 (定理キット) |
| 17 | 0 | 0 | 非存在 |
| 19 | 78,398,370 | 2 | 新規 |
| 23 | 0 | 0 | 非存在 |
| 25 | 705,250,000 | 2 | 新規 |
| 27 | 652,842,099 | 1 | 13×#subplanes(50,218,623) |
| 32 | 0 | 0 | 非存在 |

全 field で一様性 (各 (γ,δ) がちょうど m 個)・退化解 0・total = m·|PGL|/432 を確認。
V6 は q ≤ 169 の素体冪 (49,64,81,121,169) まで式照合。

## 文献照合 (2026-11-28・長期レーン)

- Lampa-Baczyńska & Wójcik, "On the dual Hesse arrangement", AAG 3 (Łódź 2019)
  169–177, DOI 10.18778/8142-814-9.12: Thm 1 (標数0: Fermat 型・1の原始3乗根必須)、
  Thm 2 (正標数: 標数3必須)。相関移行と合わせると存在 ⟺ q ≢ 2 mod 3。
- Bruen–Hirschfeld–Wehlau (arXiv:1107.4387, Thm 3.5): q ≡ 1 mod 3 の K9 変曲点構成
  (存在方向の古典的根拠)。
- 詳細は research/log/2026-11-28-ag23-hesse-litcheck-and-independent-verification.md
  と research/experiments/ag23-hesse-independent-verification-20261128/。

## 推移の経緯

1. 元掃引 (宣言 99c706f3): q ≤ 13 の8素体冪で有限全数・計数公式の観察。
2. 独立検証 (長期レーン): 方法A/B で全値再現 + 文献照合で存在条件を定理化。
3. **Hesse埋め込み定理 (本項目・宣言 a6e8dc77)**: E1/E2/E3 因数分解により
   計数公式・一様性・退化解ゼロを全称証明、char 3 分類を追加、q ≤ 32 で検証。
   宣言の事前登録表の q=19/25 の anchored 列 (578/1,176) は転記ミスで、
   fresh 値 (648/1,152 = m·(q−1)²) が定理の恒等式と整合 (total は全15 field 完全一致)。
   差異の記録は research/log/2026-11-28-hesse-embedding-theorem.md。

## 限界

- q=2 は自明に不可能 (PG(2,2) は7点 < 9)。
- 証明は要素的 (多項式恒等式 + 有限体の1の原始3乗根の存在判定) で、Lean 形式化候補。
- 標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・
  全closure class は全時点 UNKNOWN・verdict 不消費。