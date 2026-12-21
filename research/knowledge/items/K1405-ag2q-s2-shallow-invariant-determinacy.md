---
id: K1405
title: "AG(2,q) s=2 の Grundy 決定性の深さの厳密化 — セカントヒストグラムは (k,M) の関数（depth-0 不変量は無効）・子の profile 多重集合（純 depth-2）で q=5,7,9,11 完全決定"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- secant histogram is a function of (k, M) in AG(2,q) s=2 cones
- child-profile multiset determinacy for AG(2,q) s=2
- depth-0 line invariants cannot refine Grundy determinacy
- children's profile multiset alone determines G for AG(2,q) s=2 (q=5,7,9,11)
relations:
- type: related
  target: K1404
  note: 'refined Grundy 決定性 (profile+childM=key C で q=11 完全決定)。本項目はその次課題を2方向で決着: (1) セカントヒストグラムは (k,M) の関数で決定性を一切追加しない (2) 位置自身の profile を使わない純 depth-2 子profile多重集合キーで q=11 の B-key 障害90位置を含む全位置が決定'
- type: related
  target: K1388
  note: M(S) 決定性 (q=9 は profile で分離)。本項目は q=9 の唯一の混合クラス 75 位置がセカント同質であることも示す
- type: related
  target: K1389
  note: AG(2,11) 完全スペクトル。基準値 (混合 38,092 錐内位置) と一致
- type: related
  target: K1298
  note: 一様パリティ則。単一Mクラスの G は (t-k) mod 2 で本実験の全キー計算と整合
- type: related
  target: K1353
  note: 錐＋枠二重数え上げ法 (手法基盤)
- type: related
  target: K1402
  note: AG(2,8) s=2 (偶素体冪)。G(S)=|S| mod 2 が全数確定済みで本項目の議論の外 (k のみで決定)
artifacts:
- path: research/experiments/ag2q-shallow-invariant-determinacy-20261128/out/shallow_q11.json
  role: data
  note: q=11 の全キー分類 (kM/E/F/G/H/I/J) と混合クラス witness・mechanism
- path: research/experiments/ag2q-shallow-invariant-determinacy-20261128/out/node_q11.json
  role: certificate
  note: 独立 node BigInt 実装 (BFS DP) の q=11 検証出力
- path: research/experiments/ag2q-shallow-invariant-determinacy-20261128/out/obstacle_q11.json
  role: data
  note: 5|8.9.10.12 クラス (360 位置) の子profile・子G メカニズム表
- path: research/experiments/ag2q-shallow-invariant-determinacy-20261128/out/shallow_q5.json
  role: data
  note: q=5 の全キー分類
- path: research/experiments/ag2q-shallow-invariant-determinacy-20261128/out/shallow_q7.json
  role: data
  note: q=7 の全キー分類
- path: research/experiments/ag2q-shallow-invariant-determinacy-20261128/out/shallow_q9.json
  role: data
  note: q=9 の全キー分類 (75 位置混合クラスの childG 2値剛構造を含む)
- path: research/experiments/ag2q-shallow-invariant-determinacy-20261128/out/calibration.log
  role: certificate
  note: verify_cross.py V1..V7 fail-closed 検証 PASS (cross-engine + 出版 K1404 kit 較正)
scope: AG(2,q) (q=5,7,9,11) の s=2 キャップゲーム錐 (三角形 F={0,1,q}) の全位置における「G(S) がどの幾何不変量キーの関数になるか」の深さの厳密化。有限全計算による主張で一般 q への外挿ではない。
evidence: '2独立実装 (python int mask 再帰メモDP / node BigInt mask worklist BFS DP・GF演算も独立) が全キー・混合詳細・mechanism多重集合まで4盤すべて同一出力。較正: cone_size 476,720・maximal_counts・submask_work 34,688,256・max_g 3 は出版 K1388/K1404 kit と一致し、key H は K1404 key A (387クラス・7混合・1,680位置・per-class g-counts と (k,M,profile) triple 全同一)、key G は K1404 key B (318クラス・混合 {1:30,2:60} 90位置) と partition 完全一致。publish-then-execute (宣言 c7bc4e5a・事前登録値と fresh 再実行完全一致)。'
---

# 浅い不変量と決定性の深さ (q=5,7,9,11, 有限全計算)

## 主張

キー (classes / mixed_classes / mixed_positions)。sechist(S)[j] = S をちょうど j 点で刺すアフィン直線の本数、childX(S) = {X(S+p) : p 合法手} の多重集合 (整列正準化・AGL不変):

| q | kM | E=+sechist | F=(k,sechist) | G=+childM | H=+profile | I=(k,M,childProfile) | J=+両方 |
|---:|---|---|---|---|---|---|---|
| 5 | 6/0/0 | 6/0/0 | 4/2/46 | 7/0/0 | 7/0/0 | **7/0/0** | 7/0/0 |
| 7 | 12/0/0 | 12/0/0 | 6/3/940 | 15/0/0 | 15/0/0 | **15/0/0** | 15/0/0 |
| 9 | 29/1/75 | 29/1/75 | 8/5/21259 | 46/0/0 | 46/0/0 | **46/0/0** | 46/0/0 |
| 11 | 45/7/38092 | 45/7/38092 | 10/7/476573 | 318/1/90 | 387/7/1680 | **424/0/0** | 424/0/0 |

1. **補題 (depth-0 無効)**: セカントヒストグラムは (k(S), M(S)) の関数である
   (E のクラス数は kM と同一 6/12/29/45、混合位置も同一 0/0/75/38,092)。
   よって S 自身のどんな depth-0 直線不変量も Grundy 決定性を追加できない。
   q=9 の 75 位置・q=11 の 38,092 位置の (k,M) 混合クラスはセカント同質。
2. **純 depth-2 子profileキー (新規)**: (k, M(S), 子の profile 多重集合) は
   4 盤すべてで混合クラス 0。q=11 の B-key 障害 (5|8.9.10.12 の 90 位置,
   G∈{1,2}) は位置自身の profile なしで決定される一方、自身の profile
   (key H) は 1,680 位置を残す: q=11 では子の profile の方が自身の profile
   より決定的に強い。
3. **メカニズム**: 全 (k,M) 混合クラスの子G多重集合を g-群別に完全収録
   (出版データ)。どの混合クラスでも子の G は {0,1,2,3} のみ。
   q=9 の 75 位置クラスは剛構造 (G=1 群は childG 多重集合が 1 種
   {0×8, 2×12}、G=3 群は 1 種 {0×2, 1×1, 2×17})。
   q=11 の 5|8.9.10.12 (360 位置): G=1 ⟺ 子に G=1 がいない
   (子G hist {0:1470, 3:2100})、G=2 ⟺ 子に G=1 がいる
   ({0:3600, 1:1140, 3:5940})。子 profile は 147 種中 124 種が g-群分離。

## Addendum (同日): 子profileキーの最小性

宣言 `DECLARATION-addendum.md` (commit c8e16022・HEAD pin c0fc95d8・publish-then-execute・fresh再実行が事前登録値と完全一致・py==node 全キー同一)。

| q | K1=(k,子prof多重集合) | K2=(M,同) | **K3=子prof多重集合のみ** | **K4=(k,M,子prof集合)** | K5=J対照 |
|---:|---|---|---|---|---|
| 5 | 7/0/0 | 7/0/0 | **6/0/0** | **6/0/0** | 7/0/0 |
| 7 | 15/0/0 | 15/0/0 | **13/0/0** | **13/0/0** | 15/0/0 |
| 9 | 46/0/0 | 46/0/0 | **42/0/0** | **40/0/0** | 46/0/0 |
| 11 | 424/0/0 | 424/0/0 | **419/0/0** | **382/0/0** | 424/0/0 |

**子の profile の多重集合のみ (k も M(S) も不要) で G が全4盤混合 0 で決定**
(q=11: 476,720位置を419クラスに分離)。さらに**多重数を落とした集合でも**
混合 0 (382クラス)。

## 注意

- 有限盤の完全計算による主張であり一般 q への外挿ではない
  (q=13 は錐 DP が 169 点 > u128 で別実装が必要・q=8 は K1402 により
  G=|S| mod 2 全数確定済みで本議論の外)。
- 多重集合の正準化は整列による (K1404 が不採用とした点ラベル順の人工キー
  は使っていない)。
- 標準 11×11 盤の verdict は消費しない (全時点 UNKNOWN)。
