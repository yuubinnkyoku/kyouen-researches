---
id: K2155
title: "(2,2) 容量曲線の完全確定 m=1..8 = 3,5,6,8,9,10,11,12（全レベル完走・8証人両述語検証・出版済み capsearch_ab.js による計算）: m_tight(2,2)=2 だが m=3 で予算不足1が再発（D(2)=0→D(3)=1・プロファイル (2,2,2,1) が予算タイトなのに幾何学的に実現不能）——予算不足額の m 非増少性の (2,2) 反例・m≥4 は再びタイト（N_budget=m+4=m+3ab/2−2・ab偶の閉形式と一致）・m=8 は飽和12=3ab で m_sat(2,2)=8=ceil((3ab+3)/2) を再確認"
kind: computation
status: computed
topics: [circle-4, collinear-4, 3d-box, capacity, pair-sum-budget, budget-tightness, complete-enumeration, explicit-witness, stabilization-length]
aliases: [22 box curve, m_tight 2 2, non-monotone budget deficiency, budget-tight profile unrealizable, 8th box curve]
relations:
- type: extends
  target: K2150
  note: K2150 定理Aの予算枠組みを (2,2) に適用: m≥4 のタイト帯で N_budget=m+4 が ab=4（偶）の閉形式 m+3ab/2−2 と一致し、容量がちょうど予算上限に張り付くことを8番目の箱で確認。m=3 のみ予算タイトプロファイル (2,2,2,1)（ΣC(k,2)=3=2m−3）が幾何的に実現不能で容量6<7=N_budget
- type: related
  target: K2151
  note: m_tight データポイントの追加: (2,3)=5,(3,3)=8,(2,4)=6,(2,5)=8,(3,4)=8,(2,6)=9 に (2,2)=2 を加え8箱に。ただし (2,2) は m=2 でタイト後 m=3 で不足1が再発し、K2151 本文の「予算不足額は各箱で m について非増加」という観察の一般化への反例となる（K2151 アメンドで本文を訂正）
- type: related
  target: K1928
  note: (2,2,8)=12 の飽和証人を再現・両述語検証（較正点）。m_sat(2,2)=8=ceil((3·4+3)/2) は K2150 系A1 と整合し、飽和閾値の予想 ceil((3ab+3)/2) が8箱目でも厳密成立
artifacts:
- path: research/experiments/2d-capacity-maximality-20261212/output/curve_2_2/
  role: data
  note: (2,2) m=1..8 の8レコード（出版済み capsearch_ab.js capacity モードの出力・witness・k・nodes・budgetTight/saturated フラグ）+ verify_2_2.log（verify_ab.js 両述語・8/8 ok）
- path: research/experiments/2d-capacity-maximality-20261212/README.md
  role: doc
  note: (2,2) 曲線表・N_budget との対比・証拠区分・再現手順
scope: >-
  曲線4点ゲーム（q=4）の3D箱 B(2,2,m)（4列・最小箱）の容量曲線
  capacity(2,2,m) の m=1..8 完全確定（m_sat(2,2)=8 なので全レンジ）。
  計算には K2151 キットの出版済み探索器 capsearch_ab.js
  （プロファイル全列挙・K2150/K1744/K1743/K1936 較正済み）をそのまま使用。
  8番目の箱の曲線確定と、予算不足の非単調性の発見が主結果。
  11×11 空盤・verdicts には影響しない。
---

## 主結果（計算機完全列挙）

**capacity(2,2,m) = 3, 5, 6, 8, 9, 10, 11, 12 (m=1..8)。** 全レベル完走
（timeoutなし・ギャップなし）。8証人は Ptolemy BigInt / 有理数外心の
両述語で違反0（`output/curve_2_2/verify_2_2.log`・8/8 ok）。

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| N_budget | 4 | 5 | 7 | 8 | 9 | 10 | 11 | 12 |
| capacity | 3 | 5 | 6 | 8 | 9 | 10 | 11 | 12 |
| 不足 D | 1 | 0 | **1** | 0 | 0 | 0 | 0 | 0 |

N_budget は K2150 定理A（ΣC(k_i,2) ≤ 2m−3・k_i≤3）からの上限
（capsearch_ab.js の nBudget: B=max(0,2m−3)、B<C なら C+B、B≥C なら
floor((B+3C)/2)、B≥3C なら 3C）。

## 発見1: m_tight(2,2)=2 と予算不足の非単調性

m=2 で既に予算タイト（capacity 5 = N_budget 5）だが、**m=3 は不足1**
（capacity 6 < 7 = N_budget）で、m≥4 で再びタイト。

- m=3 の予算タイトプロファイル (2,2,2,1)（ΣC(k_i,2)=3=2m−3・N=7）は
  幾何学的に**実現不能**（UNSAT 完走）。実現する最大は (2,2,1,1) 型の N=6。
- **D(2)=0 → D(3)=1 は「予算不足額は m について非増加」（K2151 が4箱で
  観察し本文に記載）の一般化の反例**。非増加性は (2,3),(2,4),(2,5),(3,3),
  (3,4),(2,6) の観察のまま、(2,2) では成立しない。
- m_tight のデータは (2,2)=2〔ただし非単調〕,(2,3)=5,(3,3)=8,(2,4)=6,
  (2,5)=8,(3,4)=8,(2,6)=9 の8箱に。m_tight(a,b) の単純な一般則は
  依然未解決（(2,2) の非単調性がさらに複雑化）。

## 発見2: タイト帯の閉形式検証

m≥4 で capacity = N_budget = m+4。ab=4（偶）に対する閉形式
N_budget = m + 3ab/2 − 2 = m+4 と一致（ab 偶・B<3C 帯の一般式。
ab 奇の (3,3) では m+(3ab−3)/2=m+12 で K2150 と一致）。

## 発見3: 飽和の再確認

m=8: capacity 12 = 3ab で飽和。m_sat(2,2)=8 = ceil((3·4+3)/2) は
K2150 系A1 の予算閾値と厳密一致（8箱目・K1928 の (2,2,8)=12 の再現）。

## 証拠の区分

- 精確値: 計算機完全列挙（出版済み capsearch_ab.js・全レベル timeout なし完走）。
- 下限: 8証人・両述語検証（違反0）。
- 上限: N_budget は K2150 定理A（紙証明）の適用、それ未満のレベルは完全列挙 UNSAT。
- 較正: capsearch_ab.js は K2150 の (3,3) 曲線・K1744 の (2,3) 曲線・
  K1743 の点値・K1936 の組数と既に較正済み（K2151）。
  m=1 の値 3 は K2153 の独立2D実装と一致。

## 未解決・次課題

1. m=3 の予算タイトプロファイル (2,2,2,1) が実現不能な幾何学的理由の
   特徴付け（2+2組・2+1+1組のどの衝突が致命的か）→ 一般 (a,b) の
   予算タイト非実現プロファイルの分類に接続。
2. m_tight(a,b) の一般則（8箱のデータ・(2,2) の非単調性を含む形で）。
3. 予算不足の非単調性が (2,2) 固有か、他の小箱（例: (2,3) の m=1..4・
   K1744 は m≥5 のみ）にも現れるか。
