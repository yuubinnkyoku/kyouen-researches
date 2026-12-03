---
id: K1407
title: "AG(2,q) s=2 子profile決定性の q=13 境界 — K3(子profile多重集合のみ)は q=13 で初めて崩壊・(k,M)+子profileは q=13 でも完全決定・キャップ位置の sechist は k 単独の関数"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- child-profile multiset determinacy collapses at q=13 (K3)
- K3 collapse mechanism = first k-collision among degenerate all-children-identical-profile configurations
- (k,M) plus child-profile multiset or set fully determines G at q=13
- secant histogram is a function of k alone for cap positions in AG(2,q)
- division-recurrence computation of position profiles (exact, brute-verified)
relations:
- type: related
  target: K1405
  note: 本項目は K1405 の次課題「q=13 での K1405 補題と K3/K4 決定性の成否」を決着。K1405 の「子profile多重集合のみで決定 (q=5,7,9,11)」は q=13 で反例あり。(k,M) を併用した I/K4 の決定性は q=13 でも成立。
- type: related
  target: K1404
  note: refined key (k,M,profile) の枠組み。本項目の profile は同一定義 (Sを含む錐内極大のサイズ別個数)。
- type: related
  target: K1389
  note: AG(2,11) 完全スペクトル・q13 スペクトラム kit と較正 (cone_size・signature_g 完全一致)。
- type: related
  target: K1298
  note: K3 混合クラスの G は単一Mパリティ則 G=(t−k) mod 2 で完全説明される。
- type: related
  target: K1353
  note: 錐＋枠二重数え上げ法 (手法基盤)。
artifacts:
- path: research/experiments/ag2q13-childprofile-determinacy-20261128/out/cq13.json
  role: data
  note: q=13 の全12キー分類・K3混合クラスの (k,M) 別内訳・profileベクトル一覧・witness
- path: research/experiments/ag2q13-childprofile-determinacy-20261128/out/cq11.json
  role: certificate
  note: q=11 の較正出力 (出版 shallow/node 12キーと完全一致)
- path: research/experiments/ag2q13-childprofile-determinacy-20261128/scripts/cone_keys13.c
  role: source
  note: 169bit mask 錐DP・割り算漸化式profile・in-place サブマスク全列挙減算検証
- path: research/experiments/ag2q13-childprofile-determinacy-20261128/DECLARATION.md
  role: certificate
  note: 事前登録宣言 (publish-then-execute・fresh再実行と完全一致)
- path: research/experiments/ag2q13-childprofile-determinacy-20261128/out/deg13.json
  role: data
  note: 'アドオン: 縮退「全子同一profile」掃引 q=5..13 (q<=11 は k 衝突 0・q13 はちょうど2群が初衝突)'
scope: AG(2,q) (q=5,7,9,11,13) の s=2 キャップゲーム錐 (F={0,1,q}) 全位置における浅い不変量キー族の決定性の q=13 検査。有限全計算による主張で一般 q への外挿ではない。
evidence: 単一実装C (zig cc 0.13.0 pin) が q=5,7,9,11 で出版 K1405 kit (py/node) の12キー全項目と完全一致較正。q=13 は cone_size 10,845,290・signature_g 93クラス・positions_by_k_g・mixed_signatures 33 が出版 q13 スペクトラム kit node2 出力と完全一致。profile は割り算漸化式 (Σ_p profile(S+p)[t] = (t−k)·profile(S)[t]) で計算し、出版サブマスク全列挙法 (139,215,232 lookups) の in-place 減算で全位置 0 違反・非整除 0 (fail-closed)。sechist 閉形式 (hist[2]=C(k,2), hist[1]=k(q+1)−2C(k,2)) は q≤11 全位置で直線掃引と一致。publish-then-execute (宣言 d9e51f97・事前登録値と fresh 2連続実行が byte-identical)。
---

# 子profile決定性の q=13 境界 (有限全計算)

## 主張

クラス数/混合クラス数/混合位置数 (規約・キー名は K1405 と同一):

| key | q=5 | q=7 | q=9 | q=11 | q=13 |
|---|---|---|---|---|---|
| kM | 6/0/0 | 12/0/0 | 29/1/75 | 45/7/38092 | 93/33/1589600 |
| E=+sechist | 6/0/0 | 12/0/0 | 29/1/75 | 45/7/38092 | 93/33/1589600 |
| F=(k,sechist) | 4/2/46 | 6/3/940 | 8/5/21259 | 10/7/476573 | 12/9/10845078 |
| G=+childM | 7/0/0 | 15/0/0 | 46/0/0 | 318/1/90 | 1599/94/115020 |
| H=+profile | 7/0/0 | 15/0/0 | 46/0/0 | 387/7/1680 | 2539/264/886852 |
| I=(k,M,childProf多重集合) | 7/0/0 | 15/0/0 | 46/0/0 | 424/0/0 | **5134/0/0** |
| J / K5 | 7/0/0 | 15/0/0 | 46/0/0 | 424/0/0 | 5134/0/0 |
| K1=(k,childProf多重集合) | 7/0/0 | 15/0/0 | 46/0/0 | 424/0/0 | **5134/0/0** |
| K2=(M,childProf多重集合) | 7/0/0 | 15/0/0 | 46/0/0 | 424/0/0 | 5132/2/904344 |
| **K3=childProf多重集合のみ** | 6/0/0 | 13/0/0 | 42/0/0 | 419/0/0 | **5126/2/904344** |
| **K4=(k,M,childProf集合)** | 6/0/0 | 13/0/0 | 40/0/0 | 382/0/0 | **4908/0/0** |

1. **K3 崩壊 (q=13 新規・有限反例)**: 子profile多重集合のみでの決定性は
   q=13 で初めて失われる。混合 2 クラス・計 904,344 位置
   (`6,6` = 780,360 位置・`6,6,6,6` = 124k 位置)。
2. **(k,M)+子profile は q=13 でも完全**: I・J・K1・K5 は混合 0。
   K4 は多重数を落としても (k,M) があれば混合 0。
   決定性の担い手は q≤11 では「子profileのみ」だったが、q=13 では
   「(k,M)+子profile」に交代する。
3. **K3 混合の機構 (完全説明)**: 両クラスとも子の profile が全て同一
   ({10:1} = 唯一の極大10への拡大) の縮退ケースで、
   (k=8, M={10}) の G=0 群 (219,576 位置) と (k=9, M={10}) の G=1 群
   (684,768 位置) が同じ子profile多重集合を持ち衝突する。
   G は単一Mパリティ則 (K1298) G=(10−k) mod 2 で完全説明され、
   子profileは k をエンコードしない。K1=(k,·) が混合 0・K2=(M,·) が
   混合 2 のままなのもこのとおり (M={10} は両群共通)。
   この2クラスは kM パーティションでは純粋 (8|10 は G=0 のみ・
   9|10 は G=1 のみ) であり、崩壊は kM 純粋クラス間の衝突として現れる。
4. **K1405 補題の強化形 (q=5..11 機械検証)**: 錐位置はキャップなので
   全アフィン直線は S を高々 2 点で刺し、hist[2]=C(k,2)・
   hist[1]=k(q+1)−2·C(k,2)。よって sechist は **k 単独の関数**
   (K1405 の「(k,M) の関数」の強化)。q≤11 全位置で直線掃引と一致。
   q=13 では E=kM と同一パーティション (93/33/1,589,600)。
5. **profile の割り算漸化式 (手法)**: Σ_{p∈add(S)} profile(S+p)[t] =
   (t−k)·profile(S)[t]。極大 M⊇S の点はすべて S で加可能なので各 M が
   子走査でちょうど (t−k) 回数えられる。q13 錐 10,845,290 位置を
   出版サブマスク全列挙法 (139,215,232 lookups) の in-place 減算で
   全数検証し 0 違反・非整除 0 (fail-closed)。以後の大錐キー計算に再利用可。

## 注意

- 有限錐計算の主張であり一般 q への外挿ではない (q=17 は錐過大で別手法)。
- 子profile/M の正準化は整数ID (ベクトル/ビットマスクとの全単射・
  整列はID順)。文字列辞書順との差は partition 不変で、q≤11 の
  出版12キーと全項目一致で検証済み。
- 標準 11×11 盤の verdict は消費しない (全時点 UNKNOWN)。

## Addendum (同日): 縮退配置掃引による機構の完成

「全ての子が同一 profile をもつ」縮退配置を q=5,7,9,11,13 で掃引
(宣言 `DECLARATION-addendum.md`・`out/deg{q}.json`・`scripts/verify_addendum.py`):

- 縮退配置は q=5 から存在する (2/2/9/15 群・7/240/4,471/107,457 位置) が、
  **q≤11 では各 (profile,nc) 群が単一 k (k 衝突 0)** — K3 が純粋だった理由。
- **q=13 で初めて k 衝突**: 31 群・1,829,283 位置のうちちょうど 2 群
  (ともに子 profile {10:1}) が (k=8,G=0) と (k=9,G=1) の衝突を持ち、
  計 904,344 位置が本体の K3 混合 2 クラスの全体と正確一致。
- よって **K3 崩壊 = 縮退配置内の初めての k 衝突** という完全な機構。
  子profileは k をエンコードせず、単一Mパリティ (K1298) が G を与える。
